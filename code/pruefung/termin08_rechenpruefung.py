#!/usr/bin/env python3
"""Rechenprüfung zu Termin 8 (Speicherelemente, Flip-Flops I).

Aufruf aus dem Repository-Stamm (nur Python-Standardbibliothek):

    python3 code/pruefung/termin08_rechenpruefung.py             # prüfen
    python3 code/pruefung/termin08_rechenpruefung.py --wavedrom  # Soll-Diagramme ausgeben

Prüft alle Zeitablaufdiagramme, Tabellen, Zahlenwerte und Quizantworten aus Folien,
Übungsblatt 8 und Quiz zu Termin 8. Die WaveDrom-Diagramme werden aus den Eingangsverläufen
berechnet und mit den Blöcken in den Quelldateien verglichen (Reihenfolge der Blöcke in
der Datei). Die Testfälle für Digital im Übungsblatt werden aus dem Text gelesen und mit
denselben Modellen geprüft; die Ausführung in Digital übernimmt
code/pruefung/termin08_digital_tests.py.

Modelle (Kursfestlegungen):
- Ideales Modell: Gatterlaufzeiten vernachlässigt, ein Ausgang ändert sich im Diagramm
  gleichzeitig mit dem auslösenden Eingang. RS-Latch mit Q+ = S ODER (NICHT R UND Q);
  bei der kritischen Eingangskombination sind beide Ausgänge 0 (NOR) bzw. 1 (NAND);
  wird sie verlassen, indem beide Eingänge gleichzeitig inaktiv werden, ist der Zustand
  unbestimmt (x), bis wieder gesetzt oder zurückgesetzt wird.
- Getaktetes RS-Latch und D-Latch: zustandsgesteuert, aktiv bei C = 1.
- D-Flip-Flop: übernimmt bei der steigenden Flanke von C den Wert, den D unmittelbar vor
  der Flanke hat; dargestellt wird Q unmittelbar nach der Flanke. In den Beispielen
  ändert sich D nie gleichzeitig mit einer Flanke von C (wird geprüft).
- Stufenmodell (wie Termin 6): jedes Gatter hat die Gatterlaufzeit t_G; der Ausgang zum
  Zeitpunkt t + t_G ergibt sich aus den Eingängen zum Zeitpunkt t.
Die idealen Modelle der getakteten Schaltungen werden zusätzlich gegen eine Simulation
der Gatterschaltungen im Stufenmodell geprüft (je Zeitschritt des Diagramms 6 t_G).
Bei einer Abweichung endet das Skript mit Rückgabewert 1.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

FEHLER: list[str] = []
WURZEL = Path(__file__).resolve().parents[2]
FOLIEN = WURZEL / "vorlesungen" / "08_speicherelemente.qmd"
BLATT = WURZEL / "labs" / "lab_08_speicherelemente.qmd"
QUIZ = WURZEL / "quizacademy" / "termin_08.csv"
X = "x"


def check(name: str, ist, soll) -> None:
    if ist != soll:
        FEHLER.append(f"{name}: ist {ist!r}, soll {soll!r}")


def neg(v):
    return X if v == X else 1 - v


# ---------------------------------------------------------------------------
# Ideale Modelle
# ---------------------------------------------------------------------------
def rs_ideal(S, R, q0, nand=False):
    """S, R aktiv-high als Folge von Intervallen; liefert (Q, Q quer) je Intervall."""
    q, krit, Q, QN = q0, False, [], []
    for s, r in zip(S, R):
        if s and r:
            krit = True
            v = 1 if nand else 0
            Q.append(v)
            QN.append(v)
            continue
        if s:
            q = 1
        elif r:
            q = 0
        elif krit:
            q = X                      # beide gleichzeitig inaktiv geworden
        krit = False
        Q.append(q)
        QN.append(neg(q))
    return Q, QN


def getaktet_rs(C, S, R, q0):
    return rs_ideal([c & s for c, s in zip(C, S)], [c & r for c, r in zip(C, R)], q0)


def d_latch(C, D, q0):
    q, out = q0, []
    for c, d in zip(C, D):
        if c:
            q = d
        out.append(q)
    return out


def d_ff(C, D, q0, name, pruefen=True):
    """pruefen=False, wenn D der Ausgang eines Flip-Flops am selben Takt ist: Er ändert sich erst
    nach der Flanke (Verzögerung des Flip-Flops), übernommen wird also der alte Wert."""
    q, out = q0, []
    for i, (c, d) in enumerate(zip(C, D)):
        if i and C[i - 1] == 0 and c == 1:
            if pruefen:
                check(f"{name}: D ändert sich nicht an der Flanke bei {i}", D[i - 1], d)
            q = D[i - 1]
        out.append(q)
    return out


def flanken(C):
    return [i for i in range(1, len(C)) if C[i] != C[i - 1]]


def keine_wechsel_an_flanken(name, C, *signale):
    for sig in signale:
        for i in flanken(C):
            check(f"{name}: kein Eingangswechsel an der Taktflanke {i}", sig[i], sig[i - 1])


# ---------------------------------------------------------------------------
# Stufenmodell der Gatterschaltungen
# ---------------------------------------------------------------------------
def nor(*v):
    return int(not any(v))


def stufen(gatter, eingaenge, start):
    """gatter: {Name: Funktion(werte) -> 0/1}; eingaenge: Liste von Dicts je Schritt.

    Liefert je Schritt die Werte aller Gatterausgänge (vor der Auswertung dieses Schritts)."""
    w = dict(start)
    verlauf = []
    for e in eingaenge:
        w.update(e)
        verlauf.append(dict(w))
        w.update({g: f(w) for g, f in gatter.items()})
    return verlauf


NOR_LATCH = {"Q": lambda w: nor(w["R"], w["QN"]), "QN": lambda w: nor(w["Q"], w["S"])}
GETAKTET = {"r": lambda w: w["C"] & w["R"], "s": lambda w: w["C"] & w["S"],
            "Q": lambda w: nor(w["r"], w["QN"]), "QN": lambda w: nor(w["Q"], w["s"])}
D_LATCH = {"r": lambda w: w["C"] & (1 - w["D"]), "s": lambda w: w["C"] & w["D"],
           "Q": lambda w: nor(w["r"], w["QN"]), "QN": lambda w: nor(w["Q"], w["s"])}


def gatter_gegen_ideal(name, gatter, signale: dict, q_ideal, qn_ideal, start, k=6):
    """Jeder Zeitschritt des Diagramms dauert k t_G; verglichen wird am Ende des Schritts."""
    n = len(next(iter(signale.values())))
    folge = [{s: v[i] for s, v in signale.items()} for i in range(n) for _ in range(k)]
    v = stufen(gatter, folge, start)
    for i in range(n):
        if q_ideal[i] == X:
            continue
        ende = v[(i + 1) * k - 1]
        check(f"{name}: Gatterschaltung Schritt {i}", (ende["Q"], ende["QN"]), (q_ideal[i], qn_ideal[i]))


# ---------------------------------------------------------------------------
# WaveDrom
# ---------------------------------------------------------------------------
def welle(werte) -> str:
    out, vorher = [], None
    for v in werte:
        out.append("." if v == vorher else str(v))
        vorher = v
    return "".join(out)


def ueber(s):
    return ["tspan", {"text-decoration": "overline"}, s]


def spur(name, werte):
    return {"name": name, "wave": welle(werte)}


def daten(name, texte):
    return {"name": name, "wave": "=" * len(texte), "data": list(texte)}


def intervalle(n):
    return daten("Intervall", [str(i) for i in range(1, n + 1)])


def diagramm(signal, head=None, foot=None, hscale=1, edge=None, period=None):
    """period = 0.5: jedes Zeichen der Welle belegt einen halben Zeitschritt (kompaktere Darstellung)."""
    if period is not None:
        signal = [{"name": l["name"], "period": period, **{k: v for k, v in l.items() if k != "name"}}
                  for l in signal]
    d = {"signal": signal}
    if edge:
        d["edge"] = edge
    if head is not None:
        d["head"] = head
    if foot is not None:
        d["foot"] = foot
    d["config"] = {"hscale": hscale}
    return d


def als_block(d) -> str:
    zeilen = []
    for s in d["signal"]:
        zeilen.append("  " + json.dumps(s, ensure_ascii=False))
    rest = ", ".join(f"{json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in d.items() if k != "signal")
    return '{"signal": [\n' + ",\n".join(zeilen) + "\n],\n " + rest + "}"


def bits(s: str):
    return [int(c) for c in s.replace(" ", "")]


def dehnen(werte):
    """Je Taktphase drei Werte (a, b, c) auf vier Zeichen (a, b, b, c) strecken: Mit period = 0.5 fallen
    die Phasengrenzen dann auf ganze Zeitschritte der Achse. Wechsel bleiben in derselben Reihenfolge
    und fallen weiterhin nicht auf eine Taktflanke."""
    out = []
    for i in range(0, len(werte), 3):
        a, b, c = werte[i:i + 3]
        out += [a, b, b, c]
    return out


def tb(s: str):
    return dehnen(bits(s))


TAKT = tb("000111 000111 000111 000111")
STUFEN_HEAD = {"tick": -1}
STUFEN_FOOT = {"text": "Zeit in Gatterlaufzeiten"}
TAKT_HEAD = {"tick": 0, "every": 2}
HALB = 0.5

# ===========================================================================
# Folien
# ===========================================================================
SOLL_FOLIEN = []

# 1. Setzen im Stufenmodell (NOR-Latch, Q = 0, R = 0); Spalte k = Zeitpunkt k - 1
S1 = bits("0 1111 000")
v = stufen(NOR_LATCH, [{"S": s, "R": 0} for s in S1], {"Q": 0, "QN": 1})
q1, qn1 = [x["Q"] for x in v], [x["QN"] for x in v]
check("Setzen: Q quer fällt nach 1 t_G, Q steigt nach 2 t_G", (qn1.index(0) - 1, q1.index(1) - 1), (1, 2))
check("Setzen: kurzzeitig beide Ausgänge 0", (q1[2], qn1[2]), (0, 0))
SOLL_FOLIEN.append(diagramm([spur("S", S1), spur(ueber("Q"), qn1), spur("Q", q1)], STUFEN_HEAD, STUFEN_FOOT))

# Gleichungen des Folgezustands (Folien „Rückführung aufgeschnitten“ und „Funktionstabelle des NAND-Latches“)
for S_, R_, Q_ in [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]:
    knf = int((not R_) and (S_ or Q_))
    dnf = int(S_ or ((not R_) and Q_))
    check(f"KNF als NOR-NOR bei {S_}{R_}{Q_}", int(not (R_ or not (S_ or Q_))), knf)
    check(f"DNF als NAND-NAND bei {S_}{R_}{Q_}", int(not ((not S_) and not ((not R_) and Q_))), dnf)
    if not (S_ and R_):
        check(f"KNF = DNF außerhalb der kritischen Zeile bei {S_}{R_}{Q_}", knf, dnf)
        soll = 1 if S_ else (0 if R_ else Q_)
        check(f"Funktionstabelle bei {S_}{R_}{Q_}", knf, soll)
    else:
        check(f"Kritische Zeile: KNF 0, DNF 1 bei Q = {Q_}", (knf, dnf), (0, 1))

# Mindestdauer des Setzimpulses (Kurzcheck): 1 t_G führt zum Schwingen, 2 t_G setzen sicher
for dauer, soll in ((1, "schwingt"), (2, "gesetzt")):
    v = stufen(NOR_LATCH, [{"S": int(1 <= k <= dauer), "R": 0} for k in range(12)], {"Q": 0, "QN": 1})
    ende = [(x["Q"], x["QN"]) for x in v[-4:]]
    ist = "gesetzt" if all(e == (1, 0) for e in ende) else ("schwingt" if len(set(ende)) == 2 else "?")
    check(f"Setzimpuls {dauer} t_G", ist, soll)

# 2. RS-Latch (NOR) im idealen Modell, Anfangszustand Q = 0
S2, R2 = bits("0101000010"), bits("0000010100")
q2, qn2 = rs_ideal(S2, R2, 0)
check("RS-Beispiel Q", q2, bits("0111100011"))
SOLL_FOLIEN.append(diagramm([spur("S", S2), spur("R", R2), spur("Q", q2), spur(ueber("Q"), qn2),
                             intervalle(len(S2))]))

# 3. Kritische Kombination im Stufenmodell: S = R = 1, dann gleichzeitig 0
S3 = bits("0 111 000000")
v = stufen(NOR_LATCH, [{"S": s, "R": s} for s in S3], {"Q": 1, "QN": 0})
q3, qn3 = [x["Q"] for x in v], [x["QN"] for x in v]
check("Kritisch: beide 0 während S = R = 1", (q3[3], qn3[3]), (0, 0))
check("Kritisch: danach schwingen beide gemeinsam", list(zip(q3[4:], qn3[4:])),
      [(0, 0), (1, 1), (0, 0), (1, 1), (0, 0), (1, 1)])
# reale Schaltung: ab dem gleichzeitigen Verlassen (Zeitpunkt 3, wirksam ab 4) unbestimmt
q3_real = q3[:5] + [X] * (len(q3) - 5)
SOLL_FOLIEN.append(diagramm([spur("S", S3), spur("R", S3), spur("Q", q3), spur(ueber("Q"), qn3),
                             spur("Q real", q3_real)], STUFEN_HEAD, STUFEN_FOOT))

# 4. Takt mit Periodendauer
SOLL_FOLIEN.append(diagramm([{"name": "C", "wave": "0.1.0.1.0.1.0.", "node": "..A...B"}],
                            edge=["A<->B T"]))
f = Fraction(100_000_000)
T = 1 / f
check("Takt: T bei 100 MHz in ns", T * 10**9, 10)
check("Takt: High-Phase bei 50 % in ns", T * Fraction(1, 2) * 10**9, 5)
check("Takt: 3 GHz in ps", round(float(Fraction(1, 3 * 10**9) * 10**12), 1), 333.3)

# 5. Getaktetes RS-Latch
S5 = tb("011 100 000 000 010 010 000 000")
R5 = tb("000 000 010 010 010 000 000 011")
keine_wechsel_an_flanken("Getaktet Folie", TAKT, S5, R5)
q5, qn5 = getaktet_rs(TAKT, S5, R5, 0)
check("Getaktet Folie Q", q5, tb("000 111 111 100 000 011 111 100"))
gatter_gegen_ideal("Getaktet Folie", GETAKTET, {"C": TAKT, "S": S5, "R": R5}, q5, qn5,
                   {"r": 0, "s": 0, "Q": 0, "QN": 1})
SOLL_FOLIEN.append(diagramm([spur("C", TAKT), spur("S", S5), spur("R", R5), spur("Q", q5)], TAKT_HEAD, period=HALB))

# 6. D-Latch
D6 = tb("011 101 100 000 010 011 101 101")
keine_wechsel_an_flanken("D-Latch Folie", TAKT, D6)
q6 = d_latch(TAKT, D6, 0)
check("D-Latch Folie Q", q6, tb("000 101 111 000 000 011 111 101"))
gatter_gegen_ideal("D-Latch Folie", D_LATCH, {"C": TAKT, "D": D6}, q6, [1 - q for q in q6], {"r": 0, "s": 0, "Q": 0, "QN": 1})
SOLL_FOLIEN.append(diagramm([spur("C", TAKT), spur("D", D6), spur("Q", q6)], TAKT_HEAD, period=HALB))

# 7. Kette aus zwei D-Latches
D7 = tb("011111 100000 011111 100000")
keine_wechsel_an_flanken("Kette", TAKT, D7)
k1 = d_latch(TAKT, D7, 0)
k2 = d_latch(TAKT, k1, 0)
check("Kette Latches: Q2 = Q1", k2, k1)
SOLL_FOLIEN.append(diagramm([spur("C", TAKT), spur("D", D7), spur("Q1", k1), spur("Q2", k2)], TAKT_HEAD, period=HALB))

# 8. Latch und Flip-Flop im Vergleich (Signale wie Folie 6)
f6 = d_ff(TAKT, D6, 0, "Vergleich")
check("Vergleich Flip-Flop Q", f6, tb("000 111 111 000 000 000 000 111"))
check("Vergleich: Wechsel von Q je Phase C = 1 (Latch)",
      [sum(q6[i] != q6[i - 1] for i in range(p, p + 4)) for p in (4, 12, 20, 28)], [3, 1, 1, 2])
SOLL_FOLIEN.append(diagramm([spur("C", TAKT), spur("D", D6), spur("Q Latch", q6), spur("Q Flip-Flop", f6)],
                            TAKT_HEAD, period=HALB))

# 9. Kette aus zwei D-Flip-Flops
g1 = d_ff(TAKT, D7, 0, "Kette FF1")
g2 = d_ff(TAKT, g1, 0, "Kette FF2", pruefen=False)
check("Kette FF: Q1", g1, tb("000111 111000 000111 111000"))
check("Kette FF: Q2 um eine Periode verschoben", g2, tb("000000 000111 111000 000111"))
SOLL_FOLIEN.append(diagramm([spur("C", TAKT), spur("D", D7), spur("Q1", g1), spur("Q2", g2)], TAKT_HEAD, period=HALB))

# 10. Kontaktprellen
B10 = bits("0011111111100000")
X10 = bits("0010101111101000")
steigend = [i for i in range(1, len(X10)) if X10[i - 1] == 0 and X10[i] == 1]
check("Prellen: steigende Flanken bei einem Tastendruck", len(steigend), 4)
SOLL_FOLIEN.append(diagramm([spur("Betätigung", B10), spur("Kontakt", X10)], period=HALB))

# 11. Entprellen mit Wechseltaster (NOR-Latch, S an a, R an b)
S11 = bits("00001010111100000000")
R11 = bits("11000000000000101011")
check("Entprellung: nie S = R = 1", any(s and r for s, r in zip(S11, R11)), False)
q11, _ = rs_ideal(S11, R11, 0)
check("Entprellung Q", q11, bits("00001111111111000000"))
check("Entprellung: genau ein Wechsel je Richtung",
      sum(q11[i] != q11[i - 1] for i in range(1, len(q11))), 2)
SOLL_FOLIEN.append(diagramm([spur("S (Kontakt a)", S11), spur("R (Kontakt b)", R11), spur("Q", q11)], period=HALB))

# Kurzchecks und Einstiegsfrage
q_k1, qn_k1 = rs_ideal(bits("10100"), bits("00110"), 0)
check("Kurzcheck 1: Folge 10, 00, 11, 01, 00", list(zip(q_k1, qn_k1)), [(1, 0), (1, 0), (0, 0), (0, 1), (0, 1)])
# Lampe: bei EIN = AUS = 0 kommen beide Ausgangswerte vor
ql, _ = rs_ideal(bits("1000"), bits("0010"), 0)
check("Einstiegsfrage: bei 00 einmal 1, einmal 0", (ql[1], ql[3]), (1, 0))

# ===========================================================================
# Übungsblatt 8
# ===========================================================================
SOLL_BLATT = []

# Aufgabe 1: NAND-RS-Latch, Eingänge low-aktiv, Anfangszustand Q = 0
SN1, RN1 = bits("101110001101"), bits("111011011001")
q_a1, qn_a1 = rs_ideal([1 - s for s in SN1], [1 - r for r in RN1], 0, nand=True)
check("A1 Q", q_a1, [0, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, X])
check("A1 Q quer", qn_a1, [1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, X])
check("A1 b) speichern", [i + 1 for i, (s, r) in enumerate(zip(SN1, RN1)) if s and r], [1, 3, 5, 9, 12])
check("A1 b) kritisch", [i + 1 for i, (s, r) in enumerate(zip(SN1, RN1)) if not s and not r], [7, 11])
q_a1d, _ = rs_ideal([1 - s for s in SN1[:11]] + [0, 0], [1 - r for r in RN1[:11]] + [1, 0], 0, nand=True)
check("A1 d) Intervall 12 mit S quer R quer = 10, danach 11", q_a1d[-2:], [0, 0])
SOLL_BLATT.append(diagramm([spur(ueber("S"), SN1), spur(ueber("R"), RN1), intervalle(12)]))
SOLL_BLATT.append(diagramm([spur(ueber("S"), SN1), spur(ueber("R"), RN1), spur("Q", q_a1), spur(ueber("Q"), qn_a1),
                            intervalle(12)]))

# Aufgabe 2 a): getaktetes RS-Latch
S2a = tb("011 110 000 000 011 111 100 000")
R2a = tb("000 000 010 011 110 011 100 010")
keine_wechsel_an_flanken("A2 a", TAKT, S2a, R2a)
q2a, qn2a = getaktet_rs(TAKT, S2a, R2a, 0)
check("A2 a Q", q2a, dehnen(bits("000 111 111 100 000") + [1, 0, 0, X, X, X, X, 0, 0]))
check("A2 a Q quer", qn2a, dehnen(bits("111 000 000 011 111") + [0, 0, 0, X, X, X, X, 1, 1]))
gatter_gegen_ideal("A2 a", GETAKTET, {"C": TAKT, "S": S2a, "R": R2a}, q2a, qn2a, {"r": 0, "s": 0, "Q": 0, "QN": 1})
# Im Stufenmodell schwingt das Latch, nachdem C bei S = R = 1 auf 0 gefallen ist
v = stufen(GETAKTET, [{"C": TAKT[i], "S": S2a[i], "R": R2a[i]} for i in range(32) for _ in range(6)],
           {"r": 0, "s": 0, "Q": 0, "QN": 1})
check("A2 a: Schwingen nach der fallenden Flanke (Zeichen 24, Achse 12)",
      len({(x["Q"], x["QN"]) for x in v[24 * 6 + 3:26 * 6]}), 2)
SOLL_BLATT.append(diagramm([spur("C", TAKT), spur("S", S2a), spur("R", R2a)], TAKT_HEAD, period=HALB))

# Aufgabe 2 b) und c): D-Latch und D-Flip-Flop
D2b = tb("011 100 010 011 100 000 011 110")
keine_wechsel_an_flanken("A2 b", TAKT, D2b)
q2b = d_latch(TAKT, D2b, 0)
check("A2 b Q", q2b, tb("000 100 000 011 111 000 000 110"))
gatter_gegen_ideal("A2 b", D_LATCH, {"C": TAKT, "D": D2b}, q2b, [1 - q for q in q2b], {"r": 0, "s": 0, "Q": 0, "QN": 1})
check("A2 b gespeichert an den fallenden Flanken", [q2b[i - 1] for i in (8, 16, 24)] + [q2b[31]], [0, 1, 0, 0])
f2b = d_ff(TAKT, D2b, 0, "A2 c")
check("A2 c Werte nach den steigenden Flanken", [f2b[i] for i in (4, 12, 20, 28)], [1, 0, 0, 1])
latch_gehalten = [q2b[i - 1] for i in (8, 16, 24)] + [q2b[31]]
check("A2 c Perioden mit verschiedenem Wert (Flip-Flop gegen Latch)",
      [k + 1 for k, (a, b) in enumerate(zip([f2b[i] for i in (4, 12, 20, 28)], latch_gehalten)) if a != b], [1, 2, 4])
SOLL_BLATT.append(diagramm([spur("C", TAKT), spur("D", D2b)], TAKT_HEAD, period=HALB))
SOLL_BLATT.append(diagramm([spur("C", TAKT), spur("S", S2a), spur("R", R2a), spur("Q", q2a), spur(ueber("Q"), qn2a)],
                           TAKT_HEAD, period=HALB))
SOLL_BLATT.append(diagramm([spur("C", TAKT), spur("D", D2b), spur("Q Latch", q2b), spur("Q Flip-Flop", f2b)],
                           TAKT_HEAD, period=HALB))

# Aufgabe 3: Entprellen mit NAND-Latch, Mittelkontakt an Masse, Pull-up-Widerstände
KONTAKT = ["b", "b", "–", "a", "–", "a", "–", "a", "a", "a", "–", "b", "–", "b", "–", "b"]
SN3 = [0 if k == "a" else 1 for k in KONTAKT]
RN3 = [0 if k == "b" else 1 for k in KONTAKT]
check("A3 nie beide 0", any(not s and not r for s, r in zip(SN3, RN3)), False)
q3a, _ = rs_ideal([1 - s for s in SN3], [1 - r for r in RN3], 0, nand=True)
check("A3 S quer", SN3, bits("1110101000111111"))
check("A3 R quer", RN3, bits("0011111111101010"))
check("A3 Q", q3a, bits("0001111111100000"))
check("A3 fallende Flanken von S quer", sum(SN3[i - 1] == 1 and SN3[i] == 0 for i in range(1, 16)), 3)
check("A3 Wechsel von Q", sum(q3a[i] != q3a[i - 1] for i in range(1, 16)), 2)
SOLL_BLATT.append(diagramm([daten("Kontakt", KONTAKT), intervalle(16)]))
SOLL_BLATT.append(diagramm([daten("Kontakt", KONTAKT), spur(ueber("S"), SN3), spur(ueber("R"), RN3), spur("Q", q3a),
                            intervalle(16)]))

# Aufgabe 4: Lampensteuerung mit Vorrang
EIN, AUS = bits("0101110010"), bits("0000111010")
S4 = [e & (1 - a) for e, a in zip(EIN, AUS)]
q4, qn4 = rs_ideal(S4, AUS, 0)
check("A4 S", S4, bits("0101000000"))
check("A4 Q (AUS hat Vorrang)", q4, bits("0111000000"))
check("A4 nie S = R = 1", any(s and r for s, r in zip(S4, AUS)), False)
q4o, qn4o = rs_ideal(EIN, AUS, 0)
check("A4 ohne Vorrang Q", q4o, [0, 1, 1, 1, 0, 0, 0, 0, 0, X])
check("A4 ohne Vorrang Q quer", qn4o, [1, 0, 0, 0, 0, 0, 1, 1, 0, X])
check("A4 c) Intervalle mit Unterschied", [i + 1 for i in range(10) if (q4[i], qn4[i]) != (q4o[i], qn4o[i])], [5, 6, 9, 10])
SOLL_BLATT.append(diagramm([spur("EIN", EIN), spur("AUS", AUS), intervalle(10)]))
SOLL_BLATT.append(diagramm([spur("EIN", EIN), spur("AUS", AUS), spur("S", S4), spur("R", AUS), spur("Q", q4),
                            spur("Q ohne Vorrang", q4o), intervalle(10)]))

# Aufgabe 5: Schaltung mit Rückführung, Q+ = a ODER (b UND Q)
tab5 = {(a, b, q): int(a or (b and q)) for a in (0, 1) for b in (0, 1) for q in (0, 1)}
check("A5 Wertetabelle", [tab5[k] for k in sorted(tab5)], [0, 0, 0, 1, 1, 1, 1, 1])
check("A5 speichern genau bei a = 0, b = 1", [k[:2] for k in tab5 if tab5[k] == k[2] and
                                            tab5[(k[0], k[1], 1 - k[2])] == 1 - k[2]], [(0, 1), (0, 1)])
A5 = {"U": lambda w: w["b"] & w["Q"], "Q": lambda w: int(w["a"] or w["U"])}
v = stufen(A5, [{"a": 1, "b": 0}] * 4 + [{"a": 0, "b": 1}] * 6, {"U": 0, "Q": 0})
check("A5 c) gleichzeitiger Wechsel 10 -> 01: Q schwingt", [x["Q"] for x in v[4:]], [1, 0, 1, 0, 1, 0])
v = stufen(A5, [{"a": 1, "b": 0}] * 4 + [{"a": 1, "b": 1}] + [{"a": 0, "b": 1}] * 6, {"U": 0, "Q": 0})
check("A5 c) b eine Gatterlaufzeit früher: Q bleibt 1", [x["Q"] for x in v[4:]], [1] * 7)

# Aufgabe 6: Testfälle für Digital aus dem Übungsblatt
blatt = BLATT.read_text(encoding="utf-8") if BLATT.exists() else ""
tests = re.findall(r"```text\n(.*?)\n```", blatt, re.S)


def zeilen(t):
    z = [l.split() for l in t.strip().splitlines() if l.strip() and not l.startswith("#")]
    return z[0], [[int(c) for c in r] for r in z[1:]]


if len(tests) >= 2:
    kopf, rows = zeilen(tests[0])
    check("A6 a) Kopf", kopf, ["S", "R", "Q", "~Q"])
    q, qn = rs_ideal([r[0] for r in rows[1:]], [r[1] for r in rows[1:]], 0)
    check("A6 a) erste Zeile setzt zurück", rows[0][:4], [0, 1, 0, 1])
    check("A6 a) Testfall", [r[2:] for r in rows[1:]], [[a, b] for a, b in zip(q, qn)])
    kopf, rows = zeilen(tests[1])
    check("A6 b) Kopf", kopf, ["C", "D", "Q"])
    check("A6 b) erste Zeile legt den Zustand fest", rows[0][0], 1)
    check("A6 b) Testfall", [r[2] for r in rows], d_latch([r[0] for r in rows], [r[1] for r in rows], 0))
else:
    FEHLER.append("A6: zwei Testfälle im Übungsblatt erwartet")

# ===========================================================================
# Vergleich mit den WaveDrom-Blöcken in den Quelldateien
# ===========================================================================


def bloecke(pfad: Path):
    if not pfad.exists():
        return []
    return [json.loads(m) for m in re.findall(r"```\{\.wavedrom[^}]*\}\n(.*?)\n```", pfad.read_text(encoding="utf-8"),
                                              re.S)]


if "--wavedrom" in sys.argv:
    for titel, soll in (("Folien", SOLL_FOLIEN), ("Übungsblatt", SOLL_BLATT)):
        for i, d in enumerate(soll, 1):
            print(f"--- {titel} {i}\n{als_block(d)}")
    sys.exit(0)

for pfad, soll in ((FOLIEN, SOLL_FOLIEN), (BLATT, SOLL_BLATT)):
    ist = bloecke(pfad)
    check(f"{pfad.name}: Anzahl WaveDrom-Blöcke", len(ist), len(soll))
    for i, (a, b) in enumerate(zip(ist, soll), 1):
        check(f"{pfad.name}: WaveDrom-Block {i}", a, b)

# ===========================================================================
# Quiz
# ===========================================================================
if QUIZ.exists():
    quiz = list(csv.reader(QUIZ.open(encoding="utf-8"), delimiter=";"))[1:]
    richtig = [r[2 + 2 * [r[k] for k in (3, 5, 7, 9)].index("correct")] for r in quiz]
    q, qn = rs_ideal(bits("0110"), bits("1100"), 1)
    check("Quiz 1: Q = 1, Folge 01, 11, 10, 00", q[-1], 1)
    check("Quiz 1 Antwort", richtig[0], "Q = 1")
    erg = {f"{sn}{rn}": rs_ideal([1 - sn], [1 - rn], 0, nand=True) for sn in (0, 1) for rn in (0, 1)}
    check("Quiz 2: NAND, Belegungen ¬S ¬R", {k: (v[0][0], v[1][0]) for k, v in erg.items()},
          {"00": (1, 1), "01": (1, 0), "10": (0, 1), "11": (0, 1)})
    check("Quiz 2 Antwort", richtig[1], "01")
    for q0 in (0, 1):
        q = d_latch([1, 1, 0, 0], [1, 0, 0, 1], q0)
        check(f"Quiz 3: D-Latch speichert den letzten Wert der Phase (q0 = {q0})", q[-1], 0)
    check("Quiz 3 Antwort", richtig[2], "0")
    check("Quiz 4: Latch-Kette Q2 = D, FF-Kette Q2 alt", (k2[4], g2[4]), (1, 0))
    check("Quiz 4 Antwort", richtig[3], "an Q1 und Q2")
    q, _ = rs_ideal(bits("0010101111"), bits("1100000000"), 0)
    check("Quiz 5: dreimal Prellen an a, Q ändert sich einmal", sum(q[i] != q[i - 1] for i in range(1, len(q))), 1)
    check("Quiz 5 Antwort", richtig[4], "einmal")
    q, qn = getaktet_rs([0, 0, 0], [0, 1, 0], [0, 1, 0], 1)
    check("Quiz 6: getaktetes Latch speichert bei C = 0", (q, qn), ([1, 1, 1], [0, 0, 0]))
    check("Quiz 6 Antwort", richtig[5], "Nichts, Q bleibt 1.")
else:
    FEHLER.append("Quiz-Datei fehlt")

if FEHLER:
    print("\n".join(FEHLER))
    sys.exit(1)
print("Termin 8: alle Rechenprüfungen bestanden.")
