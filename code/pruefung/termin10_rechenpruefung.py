#!/usr/bin/env python3
"""Rechenprüfung zu Termin 10 (Register und Zähler).

Aufruf aus dem Repository-Stamm (nur Python-Standardbibliothek):

    python3 code/pruefung/termin10_rechenpruefung.py             # prüfen
    python3 code/pruefung/termin10_rechenpruefung.py --wavedrom  # Soll-Diagramme ausgeben

Prüft alle Zeitablaufdiagramme, Tabellen, Ansteuergleichungen, Zahlenwerte und
Quizantworten aus Folien, Übungsblatt 10 und Quiz zu Termin 10. Die WaveDrom-Diagramme
werden aus den Eingangsverläufen berechnet und mit den Blöcken in den Quelldateien
verglichen (Reihenfolge der Blöcke in der Datei). Die Ansteuergleichungen werden gegen
die Zustandstabellen und mit einer vollständigen Suche auf Minimalität geprüft. Die
Testfälle für Digital im Übungsblatt werden aus dem Text gelesen und mit denselben
Modellen geprüft; die Ausführung in Digital übernimmt code/pruefung/termin10_digital_tests.py.

Modelle (Kursfestlegungen wie Termin 9):
- Alle Flip-Flops übernehmen an der steigenden Flanke ihres Takteingangs; die Eingänge
  werden unmittelbar vor der Flanke ausgewertet, dargestellt wird Q unmittelbar danach.
- Schieberegister mit vier D-Flip-Flops Q1 bis Q4 und Steuereingang L: L = 1 lädt
  parallel P1 bis P4, L = 0 schiebt (Q1 <- s, Qk <- Qk-1); serieller Ausgang ist Q4.
  Ohne L (SIPO) wird immer geschoben.
- Asynchronzähler aus T-Flip-Flops mit T = 1: Stufe 0 am Takt C, Stufe k am Ausgang
  Q quer (Vorwärtszähler) bzw. Q (Rückwärtszähler) der Stufe k-1.
- Stufenmodell: Jedes Flip-Flop schaltet t_co nach der steigenden Flanke an seinem
  Takteingang; ein Zeichen im Diagramm entspricht t_co. Decoder ohne eigene Laufzeit.
- Synchronzähler: alle Flip-Flops am Takt C, neuer Zustand t_co nach der Flanke.
- Zustände werden als Zahl 4 Q2 + 2 Q1 + Q0 angegeben.
Bei einer Abweichung endet das Skript mit Rückgabewert 1.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path

FEHLER: list[str] = []
WURZEL = Path(__file__).resolve().parents[2]
FOLIEN = WURZEL / "vorlesungen" / "10_register_zaehler.qmd"
BLATT = WURZEL / "labs" / "lab_10_register_zaehler.qmd"
QUIZ = WURZEL / "quizacademy" / "termin_10.csv"


def check(name: str, ist, soll) -> None:
    if ist != soll:
        FEHLER.append(f"{name}: ist {ist!r}, soll {soll!r}")


def bits(s: str):
    return [int(c) for c in s.replace(" ", "")]


def flanken(c):
    return [i for i in range(1, len(c)) if c[i - 1] == 0 and c[i] == 1]


def aus_flankenwerten(werte, start=0):
    """Signal für einen Takt aus "0011"-Perioden: Wert k gilt von Zeichen 4k+1 (Mitte der 0-Phase)
    bis 4k+4 und wird an der Flanke bei 4k+2 ausgewertet."""
    out = [start]
    for w in werte:
        out += [w] * 4
    return out[:4 * len(werte)]


# ---------------------------------------------------------------------------
# Modelle
# ---------------------------------------------------------------------------
def schieberegister(c, l, s, p, q0=(0, 0, 0, 0)):
    """Vierstufiges Schieberegister mit Ladeeingang; liefert je Zeichen das Tupel (Q1, Q2, Q3, Q4)."""
    e = set(flanken(c))
    q, out = tuple(q0), []
    for i in range(len(c)):
        if i in e:
            check(f"Schieberegister: L und s stabil an der Flanke {i}", (l[i], s[i]), (l[i - 1], s[i - 1]))
            q = tuple(p) if l[i - 1] else (s[i - 1],) + q[:-1]
        out.append(q)
    return out


def asynchron(c, n, start, quelle="qn", t_co=1):
    """Asynchronzähler aus T-Flip-Flops mit T = 1; Stufe k > 0 am Ausgang Q quer ("qn") bzw. Q ("q")
    der Stufe k-1. Jede Stufe schaltet t_co Zeichen nach der steigenden Flanke an ihrem Takteingang."""
    lang = len(c)
    q = [[0] * lang for _ in range(n)]
    plan = [set() for _ in range(n)]
    zust = [(start >> k) & 1 for k in range(n)]
    for i in range(lang):
        for k in range(n):
            if i in plan[k]:
                zust[k] ^= 1
            if i > 0:
                if k == 0:
                    vorher, jetzt = c[i - 1], c[i]
                else:
                    vorher, jetzt = q[k - 1][i - 1], zust[k - 1]
                    if quelle == "qn":
                        vorher, jetzt = 1 - vorher, 1 - jetzt
                if vorher == 0 and jetzt == 1:
                    if t_co == 0:
                        zust[k] ^= 1
                    else:
                        plan[k].add(i + t_co)
            q[k][i] = zust[k]
    return q


def synchron(c, n, start, folge, t_co=1):
    """Synchronzähler: folge(z) = Folgezustand; neuer Zustand t_co Zeichen nach der Flanke."""
    z, plan, out = start, {}, []
    for i in range(len(c)):
        if i in plan:
            z = plan.pop(i)
        if i > 0 and c[i - 1] == 0 and c[i] == 1:
            if t_co == 0:
                z = folge(z)
            else:
                plan[i + t_co] = folge(z)
        out.append(z)
    return [[(z >> k) & 1 for z in out] for k in range(n)]


def stand(q):
    return [sum(q[k][i] << k for k in range(len(q))) for i in range(len(q[0]))]


def qbits(z):
    return (z >> 2) & 1, (z >> 1) & 1, z & 1


# Ansteuergleichungen (Q2, Q1, Q0 -> Eingänge)
def binaer_t(z):
    q2, q1, q0 = qbits(z)
    return z ^ (1 | (q0 << 1) | ((q0 & q1) << 2))


def mod5_d(z):
    q2, q1, q0 = qbits(z)
    d2 = q1 & q0
    d1 = q1 ^ q0
    d0 = (1 - q2) & (1 - q0)
    return 4 * d2 + 2 * d1 + d0


def mod6_t(z):
    q2, q1, q0 = qbits(z)
    t2 = (q1 & q0) | (q2 & q0)
    t1 = (1 - q2) & q0
    t0 = 1
    return z ^ (4 * t2 + 2 * t1 + t0)


def gray_d(z):
    q2, q1, q0 = qbits(z)
    d2 = (q1 & (1 - q0)) | (q2 & q0)
    d1 = ((1 - q2) & q0) | (q1 & (1 - q0))
    d0 = ((1 - q2) & (1 - q1)) | (q2 & q1)
    return 4 * d2 + 2 * d1 + d0


# ---------------------------------------------------------------------------
# Minimierung (vollständige Suche, wie Termin 7)
# ---------------------------------------------------------------------------
def felder(term: str) -> frozenset[int]:
    n = len(term)
    return frozenset(i for i in range(2 ** n)
                     if all(t == "-" or int(t) == (i >> (n - 1 - k)) & 1 for k, t in enumerate(term)))


def kosten(terme) -> tuple[int, int]:
    return len(terme), sum(sum(ch != "-" for ch in t) for t in terme)


def minimale_formen(n: int, einsen: set[int], dcs: set[int] = frozenset()):
    erlaubt = set(einsen) | set(dcs)
    imp = ["".join(t) for t in product("01-", repeat=n) if felder("".join(t)) <= erlaubt and felder("".join(t)) & einsen]
    prim = [t for t in imp if not any(felder(t) < felder(u) for u in imp)]
    for k in range(1, len(prim) + 1):
        loes = [c for c in combinations(prim, k) if set(einsen) <= set().union(*(felder(t) for t in c))]
        if loes:
            best = min(kosten(c) for c in loes)
            return sorted(sorted(c) for c in loes if kosten(c) == best)
    raise AssertionError


def entwurf(name, folge_soll, eingang, typ, terme, dcs=frozenset()):
    """Prüft Zustandstabelle, Ansteuerwerte und minimale Gleichungen eines Synchronzählers.
    folge_soll: {Zustand: Folgezustand}; eingang(z) aus der Gleichung; typ "D" oder "T";
    terme: je Stufe 2, 1, 0 die Liste der Produktterme (Reihenfolge Q2 Q1 Q0)."""
    for z, f in folge_soll.items():
        check(f"{name}: Folgezustand von {z}", eingang(z), f)
    for k, stufe in zip((2, 1, 0), terme):
        einsen = set()
        for z, f in folge_soll.items():
            soll = (f >> k) & 1 if typ == "D" else ((f ^ z) >> k) & 1
            if soll:
                einsen.add(z)
        check(f"{name}: minimale Gleichung Stufe {k}", sorted(stufe) in minimale_formen(3, einsen, set(dcs)), True)


# ---------------------------------------------------------------------------
# WaveDrom
# ---------------------------------------------------------------------------
def welle(werte) -> str:
    out, vorher = [], None
    for v in werte:
        out.append("." if v == vorher else str(v))
        vorher = v
    return "".join(out)


def spur(name, werte):
    return {"name": name, "wave": welle(werte)}


def datenspur(name, werte):
    wave, data, vorher = [], [], None
    for v in werte:
        if v == vorher:
            wave.append(".")
        else:
            wave.append("=")
            data.append(str(v))
        vorher = v
    return {"name": name, "wave": "".join(wave), "data": data}


def diagramm(signal, head=None, period=None, hscale=1):
    if period is not None:
        signal = [{"name": l["name"], "period": period, **{k: v for k, v in l.items() if k != "name"}}
                  for l in signal]
    d = {"signal": signal}
    if head is not None:
        d["head"] = head
    d["config"] = {"hscale": hscale}
    return d


def als_block(d) -> str:
    zeilen = ["  " + json.dumps(s, ensure_ascii=False) for s in d["signal"]]
    rest = ", ".join(f"{json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in d.items() if k != "signal")
    return '{"signal": [\n' + ",\n".join(zeilen) + "\n],\n " + rest + "}"


HALB = 0.5
HEAD2 = {"tick": 0, "every": 1}


def takt(perioden):
    return bits("0011" * perioden)


def zaehler_spuren(c, q, z=None):
    sp = [spur("C", c)] + [spur(f"Q{k}", q[k]) for k in range(len(q))] + [datenspur("Stand", stand(q))]
    if z is not None:
        sp.append(spur("Z", z))
    return sp


def inhalt(q):
    return ["".join(map(str, t)) for t in q]


def zeiten(werte, wert=1):
    """Liste der Intervalle [a, b) mit werte == wert."""
    out, a = [], None
    for i, v in enumerate(list(werte) + [None]):
        if v == wert and a is None:
            a = i
        if v != wert and a is not None:
            out.append((a, i))
            a = None
    return out


# ===========================================================================
# Folien
# ===========================================================================
SOLL_FOLIEN = []

# 1. SIPO (sechs Perioden und eine halbe 0-Phase, damit der letzte Inhalt lesbar bleibt)
c = takt(6) + [0, 0]
s_sipo = aus_flankenwerten([1, 0, 1, 1, 0, 0]) + [0, 0]
q = schieberegister(c, [0] * 26, s_sipo, None)
check("SIPO Folie: Inhalt nach den Flanken", [inhalt(q)[i] for i in flanken(c)],
      ["1000", "0100", "1010", "1101", "0110", "0011"])
check("SIPO Folie: nach vier Flanken steht das erste Bit in Q4", q[flanken(c)[3]], (1, 1, 0, 1))
SOLL_FOLIEN.append(diagramm([spur("C", c), spur("s", s_sipo)] + [spur(f"Q{k + 1}", [t[k] for t in q]) for k in range(4)]
                            + [datenspur("Inhalt", inhalt(q))], HEAD2, HALB))

# 2. PISO
P_FOLIE = (1, 1, 0, 1)
l_piso = aus_flankenwerten([1, 0, 0, 0, 0, 0]) + [0, 0]
q = schieberegister(c, l_piso, [0] * 26, P_FOLIE)
check("PISO Folie: serieller Ausgang nach den Flanken 1 bis 4", [q[i][3] for i in flanken(c)[:4]],
      [P_FOLIE[3], P_FOLIE[2], P_FOLIE[1], P_FOLIE[0]])
check("PISO Folie: Inhalt nach den Flanken", [inhalt(q)[i] for i in flanken(c)],
      ["1101", "0110", "0011", "0001", "0000", "0000"])
SOLL_FOLIEN.append(diagramm([spur("C", c), spur("L", l_piso), datenspur("Inhalt", inhalt(q)),
                             spur("Q4", [t[3] for t in q])], HEAD2, HALB))

# 3. Asynchronzähler ideal (Vorwärts, Q quer an den nächsten Takt)
c8 = takt(8)
q = asynchron(c8, 3, 0, "qn", t_co=0)
check("Asynchronzähler Folie: Zählfolge", [stand(q)[i] for i in flanken(c8)], [1, 2, 3, 4, 5, 6, 7, 0])
check("Asynchronzähler Folie: Q1 hat ein Viertel der Taktfrequenz", zeiten(q[1])[0][1] - zeiten(q[1])[0][0], 8)
SOLL_FOLIEN.append(diagramm(zaehler_spuren(c8, q), HEAD2, HALB))

# 4. Asynchronzähler im Stufenmodell: 3 -> 4
c_zoom = [0, 1, 1, 1, 1, 1, 1, 1]
q = asynchron(c_zoom, 3, 3, "qn", t_co=1)
check("Asynchronzähler 3 -> 4: Stände", stand(q), [3, 3, 2, 0, 4, 4, 4, 4])
SOLL_FOLIEN.append(diagramm(zaehler_spuren(c_zoom, q), {"tick": -1, "every": 1}))

# 5. Zwischenzustände und Decoder (Z = Stand 2), drei Übergänge 1 -> 2 -> 3 -> 4;
#    zwei Zeichen je t_co, Taktperiode 6 t_co
c_dec = [0, 0] + ([1] * 6 + [0] * 6) * 3
q = asynchron(c_dec, 3, 1, "qn", t_co=2)
z_dec = [int(x == 2) for x in stand(q)]
check("Decoder Folie: Stände nach den Flanken (je t_co)",
      [[stand(q)[f + 2 * k] for k in range(4)] for f in flanken(c_dec)], [[1, 0, 2, 2], [2, 3, 3, 3], [3, 2, 0, 4]])
check("Decoder Folie: Z gewollt ab 2 t_co nach der ersten Flanke, Störimpuls von t_co bis 2 t_co nach der dritten",
      [(a - 2, b - 2) for a, b in zeiten(z_dec)], [(4, 14), (26, 28)])
SOLL_FOLIEN.append(diagramm(zaehler_spuren(c_dec, q, z_dec), period=HALB))

# 6. Synchronzähler im Stufenmodell: 3 -> 4
q = synchron(c_zoom, 3, 3, binaer_t, t_co=1)
check("Synchronzähler 3 -> 4: Stände", stand(q), [3, 3, 4, 4, 4, 4, 4, 4])
check("Synchroner Binärzähler: Zählfolge", [binaer_t(z) for z in range(8)], [1, 2, 3, 4, 5, 6, 7, 0])
SOLL_FOLIEN.append(diagramm(zaehler_spuren(c_zoom, q), {"tick": -1, "every": 1}))

# 7. Modulo-5-Zähler
MOD5 = {0: 1, 1: 2, 2: 3, 3: 4, 4: 0}
entwurf("Modulo-5 (D)", MOD5, mod5_d, "D", [["-11"], ["-01", "-10"], ["0-0"]], {5, 6, 7})
check("Modulo-5: nicht vorgesehene Zustände", {z: mod5_d(z) for z in (5, 6, 7)}, {5: 2, 6: 2, 7: 4})
c7 = takt(7)
q = synchron(c7, 3, 0, mod5_d, t_co=0)
check("Modulo-5 Folie: Zählfolge", [stand(q)[i] for i in flanken(c7)], [1, 2, 3, 4, 0, 1, 2])
SOLL_FOLIEN.append(diagramm(zaehler_spuren(c7, q), HEAD2, HALB))

# Zahlenwerte Folien
check("Einstieg: 32 768 = 2^15", 2 ** 15, 32768)
check("Einstieg: 15 Halbierungen ergeben 1 Hz", Fraction(32768, 2 ** 15), 1)
check("Asynchron: 8 Stufen, t_co 2 ns, t_su 1 ns -> T_min", 8 * 2 + 1, 17)
check("Asynchron: f_max in MHz (gerundet)", round(1000 / 17, 1), 58.8)
check("Asynchron: 32 Stufen mit denselben Werten", 32 * 2 + 1, 65)
check("Mod-5 ohne Don't Cares: D2 nur Minterm 3", minimale_formen(3, {3}), [["011"]])
check("Kurzcheck: 10 Stufen teilen durch", 2 ** 10, 1024)
check("Kurzcheck: SIPO 1010, s = 1", schieberegister([0, 1], [0, 0], [1, 1], None, (1, 0, 1, 0))[-1], (1, 1, 0, 1))
q = asynchron([0, 1, 1, 1, 1], 3, 7, "qn", t_co=1)
check("Kurzcheck: Zwischenzustände 7 -> 0", stand(q), [7, 7, 6, 4, 0])
check("Kurzcheck: Modulo-10 braucht 4 Flip-Flops, 6 unbenutzte Zustände", (min(n for n in range(1, 9) if 2 ** n >= 10),
                                                                            16 - 10), (4, 6))

# ===========================================================================
# Übungsblatt
# ===========================================================================
SOLL_BLATT = []

# Aufgabe 1 (Übung A): Schieberegister mit Ladeeingang
P_A1 = (0, 1, 0, 1)
l_a1 = aus_flankenwerten([0, 0, 1, 0, 0, 0]) + [0, 0]
s_a1 = aus_flankenwerten([1, 1, 0, 0, 1, 0]) + [0, 0]
q = schieberegister(c, l_a1, s_a1, P_A1)
inh = [inhalt(q)[i] for i in flanken(c)]
check("A1: Inhalt nach den Flanken", inh, ["1000", "1100", "0101", "0010", "1001", "0100"])
check("A1 b): Q4 nach den Flanken 3 bis 6 = P4, P3, P2, P1", [q[i][3] for i in flanken(c)[2:]],
      [P_A1[3], P_A1[2], P_A1[1], P_A1[0]])
SOLL_BLATT.append(diagramm([spur("C", c), spur("L", l_a1), spur("s", s_a1)], HEAD2, HALB))
SOLL_BLATT.append(diagramm([spur("C", c), spur("L", l_a1), spur("s", s_a1)]
                           + [spur(f"Q{k + 1}", [t[k] for t in q]) for k in range(4)], HEAD2, HALB))
# A1 c): 8 Bit von einem PISO in ein SIPO am selben Takt
p8 = (1, 0, 1, 1, 0, 0, 1, 0)
piso, sipo = p8, (0,) * 8
for _ in range(8):
    piso, sipo = (0,) + piso[:-1], (piso[-1],) + sipo[:-1]
check("A1 c): nach dem Laden und acht Schiebeflanken steht das Wort in gleicher Reihenfolge im SIPO", sipo, p8)
# A1 c): fortlaufende Übertragung, nächstes Laden an der neunten Flanke (acht Flanken nach dem ersten Laden)
p8b = (0, 1, 1, 0, 1, 0, 0, 1)
piso, sipo, empfangen = (0,) * 8, (0,) * 8, []
for flanke in range(1, 18):
    laden = flanke in (1, 9)
    alt = piso[-1]                          # Ausgang unmittelbar vor der Flanke
    piso = (p8 if flanke == 1 else p8b) if laden else (0,) + piso[:-1]
    sipo = (alt,) + sipo[:-1]
    if flanke in (9, 17):
        empfangen.append(sipo)
check("A1 c): Laden an Flanke 9 überträgt beide Wörter vollständig", empfangen, [p8, p8b])

# Aufgabe 2 (Übung B): Asynchronzähler mit Q an den nächsten Takt (rückwärts);
#    zwei Zeichen je t_co, Taktperiode 4 t_co
c_a2 = [0, 0] + ([1] * 4 + [0] * 4) * 5
q = asynchron(c_a2, 3, 0, "q", t_co=0)
check("A2 a): Zählfolge ideal", [stand(q)[i] for i in flanken(c_a2)], [7, 6, 5, 4, 3])
check("A2 a): volle Zählfolge", [stand(asynchron(takt(8), 3, 0, "q", 0))[i] for i in flanken(takt(8))],
      [7, 6, 5, 4, 3, 2, 1, 0])
for von, zw in ((0, [1, 3, 7]), (4, [5, 7, 3])):
    q = asynchron([0, 1, 1, 1, 1], 3, von, "q", t_co=1)
    check(f"A2 b): Übergang ab {von}", stand(q)[2:], zw)
q = asynchron(c_a2, 3, 0, "q", t_co=2)
z_a2 = [q[0][i] & q[1][i] & q[2][i] for i in range(len(c_a2))]
e = flanken(c_a2)
check("A2 c): Z = 1 (in t_co relativ zur jeweiligen Flanke, Nummer der Flanke)",
      [((a - max(x for x in e if x <= a)) / 2, (b - max(x for x in e if x <= a)) / 2,
        e.index(max(x for x in e if x <= a)) + 1) for a, b in zeiten(z_a2)], [(3, 5, 1), (1, 2, 3), (2, 3, 5)])
SOLL_BLATT.append(diagramm(zaehler_spuren(c_a2, q, z_a2), period=HALB))
# Übrige Übergänge ohne Störimpuls
for von in (3, 2, 1):
    q = asynchron([0, 1, 1, 1, 1], 3, von, "q", t_co=1)
    check(f"A2 c): kein Zustand 7 beim Übergang ab {von}", 7 in stand(q), False)

# Aufgabe 3 (Übung C): Modulo-6-Zähler mit T-Flip-Flops
MOD6 = {0: 1, 1: 2, 2: 3, 3: 4, 4: 5, 5: 0}
entwurf("A3 Modulo-6 (T)", MOD6, mod6_t, "T", [["-11", "1-1"], ["0-1"], ["---"]], {6, 7})
check("A3: nicht vorgesehene Zustände", {z: mod6_t(z) for z in (6, 7)}, {6: 7, 7: 2})
check("A3: T-Werte je Zustand", [z ^ MOD6[z] for z in range(6)], [1, 3, 1, 7, 1, 5])

# Aufgabe 4 (prüfungsnah): Gray-Code-Zähler mit D-Flip-Flops
GRAY = [0b000, 0b001, 0b011, 0b010, 0b110, 0b111, 0b101, 0b100]
GRAYF = {GRAY[i]: GRAY[(i + 1) % 8] for i in range(8)}
entwurf("A4 Gray (D)", GRAYF, gray_d, "D", [["-10", "1-1"], ["0-1", "-10"], ["00-", "11-"]])
check("A4: einschrittig", all(bin(a ^ b).count("1") == 1 for a, b in GRAYF.items()), True)
check("A4: gleiche Folge wie der Gray-Code aus Termin 3", [format(g, "03b") for g in GRAY],
      ["000", "001", "011", "010", "110", "111", "101", "100"])
# Binärzähler 3 -> 4 mit unterschiedlichen t_co: mögliche Zwischenzustände
zw = set()
for reihenfolge in ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)):
    z = 3
    for k in reihenfolge[:-1]:
        z ^= 1 << k
        zw.add(z)
check("A4 d): mögliche Zwischenzustände eines Synchronzählers 3 -> 4 bei ungleichen t_co", sorted(zw),
      [0, 1, 2, 5, 6, 7])

# Aufgabe 5: Zeitverhalten
TCO, TSU = 3, 1
check("A5 a): 8 Stufen je 3 ns", 8 * TCO, 24)
check("A5 a): T_min und f_max", (8 * TCO + TSU, Fraction(1000, 8 * TCO + TSU)), (25, 40))
check("A5 b): höchstens sechs Stufen bei 50 MHz", max(n for n in range(1, 20) if n * TCO + TSU <= 20), 6)
gatter = {1: 0}
for k in range(2, 8):
    gatter[k] = gatter[k - 1] + 1          # T_k = T_(k-1) UND Q_(k-1); T_1 = Q_0 ohne Gatter
check("A5 c): UND-Kette, Gatter bis T7", gatter[7], 6)
check("A5 c): T_min und f_max synchron", (TCO + 6 + TSU, Fraction(1000, TCO + 6 + TSU)), (10, 100))
check("A5 c): Register hinter dem Zähler", TCO + TSU, 4)
check("A5 d): ein UND-Gatter je Stufe", (TCO + 1 + TSU, Fraction(1000, TCO + 1 + TSU)), (5, 200))
check("A2 a): Frequenz an Q2 bei 8 MHz", Fraction(8_000_000, 2 ** 3), 1_000_000)


# Testfälle für Digital
def zeilen(t):
    z = [l.split() for l in t.strip().splitlines() if l.strip() and not l.startswith("#")]
    return z[0], z[1:]


tests = re.findall(r"```text\n(.*?)\n```", BLATT.read_text(encoding="utf-8"), re.S) if BLATT.exists() else []
if len(tests) >= 2:
    kopf, rows = zeilen(tests[0])
    check("A3 Testfall: Kopf", kopf, ["C", "Q2", "Q1", "Q0"])
    z = 0
    for r in rows:
        if r[0] == "C":
            z = mod6_t(z)
        check(f"A3 Testfall: Zeile {r}", r[1:], [str(b) for b in qbits(z)])
    check("A3 Testfall: mindestens ein voller Durchlauf", sum(r[0] == "C" for r in rows) >= 7, True)
    kopf, rows = zeilen(tests[1])
    check("A6 Testfall: Kopf", kopf, ["C", "L", "s", "P1", "P2", "P3", "P4", "Q1", "Q2", "Q3", "Q4"])
    qq = (0, 0, 0, 0)
    for r in rows:
        if r[0] == "C":
            l, s_ = int(r[1]), int(r[2])
            qq = tuple(map(int, r[3:7])) if l else (s_,) + qq[:-1]
        check(f"A6 Testfall: Zeile {r}", r[7:], [str(b) for b in qq])
    check("A6 Testfall: Laden, Schieben mit s = 0 und s = 1, P beim Schieben ohne Wirkung",
          ({r[1] for r in rows if r[0] == "C"}, {r[2] for r in rows if r[0] == "C" and r[1] == "0"},
           any(r[0] == "C" and r[1] == "0" and r[3:7] != ["0"] * 4 for r in rows)), ({"0", "1"}, {"0", "1"}, True))
else:
    FEHLER.append("Übungsblatt: zwei Testfälle erwartet")

# ===========================================================================
# Vergleich mit den WaveDrom-Blöcken
# ===========================================================================


def bloecke(pfad: Path):
    if not pfad.exists():
        return []
    return [json.loads(m) for m in re.findall(r"```\{\.wavedrom[^\n]*\}\n(.*?)\n```", pfad.read_text(encoding="utf-8"),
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
    check("Quiz: sechs Fragen", len(quiz), 6)
    q = schieberegister([0, 1, 0, 1, 0, 1], [0] * 6, [1, 1, 0, 0, 1, 1], None)
    check("Quiz 1: SIPO nach s = 1, 0, 1", q[-1], (1, 0, 1, 0))
    falsch = (0, 0, 0, 0)
    for x in (1, 0, 1):
        falsch = falsch[1:] + (x,)
    check("Quiz 1: falsche Schieberichtung ergibt einen Distraktor", "".join(map(str, falsch)), "0101")
    check("Quiz 1 Antwort", richtig[0], "1010")
    q = schieberegister([0, 1, 0, 1, 0, 1, 0, 1, 0, 1], [1, 1] + [0] * 8, [0] * 10, (1, 2, 3, 4))
    check("Quiz 2: PISO gibt P4, P3, P2, P1 aus", [q[i][3] for i in flanken([0, 1, 0, 1, 0, 1, 0, 1, 0, 1])[:4]],
          [4, 3, 2, 1])
    check("Quiz 2 Antwort", richtig[1], "P4, P3, P2, P1")
    check("Quiz 3: 1,024 MHz / 1 kHz = 2^10", Fraction(1_024_000, 1000), 2 ** 10)
    check("Quiz 3 Antwort", richtig[2], "10")
    q = asynchron([0, 1, 1, 1, 1], 3, 5, "qn", t_co=1)
    check("Quiz 4: 5 -> 6 über 4", stand(q)[1:], [5, 4, 6, 6])
    check("Quiz 4 Antwort", richtig[3], "4")
    check("Quiz 5: Modulo-12 braucht 4 Flip-Flops", min(n for n in range(1, 9) if 2 ** n >= 12), 4)
    check("Quiz 5 Antwort", richtig[4], "4")
    d2 = [(binaer_t(z) >> 2) & 1 for z in range(8)]
    kandidaten = {"D2 = Q2 ∨ (Q1 ∧ Q0)": lambda a, b, c: a | (b & c), "D2 = Q2 ⊕ Q1 ⊕ Q0": lambda a, b, c: a ^ b ^ c,
                  "D2 = Q2 ⊕ (Q1 ∧ Q0)": lambda a, b, c: a ^ (b & c), "D2 = Q2 ∧ (Q1 ⊕ Q0)": lambda a, b, c: a & (b ^ c)}
    check("Quiz 6: genau eine Gleichung liefert Q2+", [k for k, fn in kandidaten.items()
                                                       if [fn(*qbits(z)) for z in range(8)] == d2], ["D2 = Q2 ⊕ (Q1 ∧ Q0)"])
    check("Quiz 6 Antwort", richtig[5], "D2 = Q2 ⊕ (Q1 ∧ Q0)")
else:
    FEHLER.append("Quiz-Datei fehlt")

if FEHLER:
    print("\n".join(FEHLER))
    sys.exit(1)
print("Termin 10: alle Rechenprüfungen bestanden.")
