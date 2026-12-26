#!/usr/bin/env python3
"""Rechenprüfung zu Termin 9 (Flip-Flops II und Zeitverhalten).

Aufruf aus dem Repository-Stamm (nur Python-Standardbibliothek):

    python3 code/pruefung/termin09_rechenpruefung.py             # prüfen
    python3 code/pruefung/termin09_rechenpruefung.py --wavedrom  # Soll-Diagramme ausgeben

Prüft alle Zeitablaufdiagramme, Tabellen, Gleichungen, Zahlenwerte und Quizantworten aus
Folien, Übungsblatt 9 und Quiz zu Termin 9. Die WaveDrom-Diagramme werden aus den
Eingangsverläufen berechnet und mit den Blöcken in den Quelldateien verglichen (Reihenfolge
der Blöcke in der Datei). Die Testfälle für Digital im Übungsblatt werden aus dem Text
gelesen und mit denselben Modellen geprüft; die Ausführung in Digital übernimmt
code/pruefung/termin09_digital_tests.py.

Modelle (Kursfestlegungen, wie Termin 8):
- Flip-Flops übernehmen an der aktiven Flanke (steigend, wenn nichts anderes angegeben ist)
  den Folgezustand aus den Eingängen unmittelbar vor der Flanke; dargestellt wird Q
  unmittelbar nach der Flanke. In den Beispielen ändern sich die Eingänge nie gleichzeitig
  mit einer Taktflanke (wird geprüft), außer in der Aufgabe zu Setup- und Hold-Zeit.
- Charakteristische Gleichungen: D: Q+ = D; JK: Q+ = (J UND NICHT Q) ODER (NICHT K UND Q);
  T: Q+ = T XOR Q.
- Asynchrones Rücksetzen R (aktiv bei 1) wirkt sofort und hat Vorrang vor dem Takt;
  synchrones Rücksetzen wirkt über D' = D UND NICHT R erst an der nächsten aktiven Flanke.
- Master-Slave-Flip-Flop: zwei D-Latches; Master bei C = 0 transparent, Slave bei C = 1
  (steigende Flanke); für die fallende Flanke umgekehrt.
- Diagramme mit Taktphasen aus vier bzw. zwei Zeichen und `period: 0.5`.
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
FOLIEN = WURZEL / "vorlesungen" / "09_flipflops_zeitverhalten.qmd"
BLATT = WURZEL / "labs" / "lab_09_flipflops_zeitverhalten.qmd"
QUIZ = WURZEL / "quizacademy" / "termin_09.csv"
X = "x"


def check(name: str, ist, soll) -> None:
    if ist != soll:
        FEHLER.append(f"{name}: ist {ist!r}, soll {soll!r}")


def bits(s: str):
    return [int(c) for c in s.replace(" ", "")]


def dehnen(werte):
    """Je Taktphase drei Werte (a, b, c) auf vier Zeichen (a, b, b, c) strecken (wie Termin 8)."""
    out = []
    for i in range(0, len(werte), 3):
        a, b, c = werte[i:i + 3]
        out += [a, b, b, c]
    return out


def tb(s: str):
    return dehnen(bits(s))


# ---------------------------------------------------------------------------
# Modelle
# ---------------------------------------------------------------------------
def d_latch(en, d, q0):
    q, out = q0, []
    for e, x in zip(en, d):
        if e:
            q = x
        out.append(q)
    return out


def flanken(c, art="steigend"):
    a, b = (0, 1) if art == "steigend" else (1, 0)
    return [i for i in range(1, len(c)) if c[i - 1] == a and c[i] == b]


def keine_wechsel_an_flanken(name, c, *signale):
    for sig in signale:
        for i in range(1, len(c)):
            if c[i] != c[i - 1]:
                check(f"{name}: kein Eingangswechsel an der Taktflanke {i}", sig[i], sig[i - 1])


def ff(c, eingaenge, f, q0, art="steigend", reset=None, name="", pruefen=True):
    """Flankengesteuertes Flip-Flop: eingaenge = Liste von Signalen, f(q, *werte) = Folgezustand."""
    e = set(flanken(c, art))
    q, out = q0, []
    for i in range(len(c)):
        if reset and reset[i]:
            q = 0
        elif i in e:
            if pruefen:
                for s in eingaenge:
                    check(f"{name}: Eingang stabil an der Flanke {i}", s[i], s[i - 1])
            q = f(q, *[s[i - 1] for s in eingaenge])
        out.append(q)
    return out


def f_d(q, d):
    return d


def f_jk(q, j, k):
    return int((j and not q) or (not k and q))


def f_t(q, t):
    return t ^ q


def master_slave(c, d, qm0, q0, art="steigend"):
    en_m = [1 - x for x in c] if art == "steigend" else list(c)
    qm = d_latch(en_m, d, qm0)
    q = d_latch([1 - x for x in en_m], qm, q0)
    return qm, q


# ---------------------------------------------------------------------------
# WaveDrom (wie Termin 8)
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


def diagramm(signal, head=None, foot=None, hscale=1, edge=None, period=None):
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
    zeilen = ["  " + json.dumps(s, ensure_ascii=False) for s in d["signal"]]
    rest = ", ".join(f"{json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in d.items() if k != "signal")
    return '{"signal": [\n' + ",\n".join(zeilen) + "\n],\n " + rest + "}"


HALB = 0.5
TAKT4 = tb("000111 000111 000111 000111")        # vier Perioden, vier Zeichen je Phase
TAKT2 = bits("0011" * 6)                          # sechs Perioden, zwei Zeichen je Phase
HEAD4 = {"tick": 0, "every": 2}                   # Zahlen an jeder Taktflanke
HEAD2 = {"tick": 0, "every": 1}


def aus_flankenwerten(werte, start=0):
    """Signal für TAKT2: Wert k gilt von Zeichen 4k+1 (Mitte der 0-Phase) bis 4k+4."""
    out = [start]
    for w in werte:
        out += [w] * 4
    return out[:24]


# ===========================================================================
# Folien
# ===========================================================================
SOLL_FOLIEN = []

# 1. Master-Slave-Flip-Flop (steigende Flanke)
D1 = tb("011 100 010 011 100 000 011 110")
keine_wechsel_an_flanken("Master-Slave Folie", TAKT4, D1)
qm1, q1 = master_slave(TAKT4, D1, 0, 0)
check("Master-Slave Folie: gleich D-Flip-Flop", q1, ff(TAKT4, [D1], f_d, 0, name="MS Folie"))
check("Master-Slave Folie: Werte nach den Flanken", [q1[i] for i in (4, 12, 20, 28)], [1, 0, 0, 1])
check("Master-Slave Folie: Q ändert sich nur an steigenden Flanken",
      all(i in flanken(TAKT4) for i in range(1, 32) if q1[i] != q1[i - 1]), True)
SOLL_FOLIEN.append(diagramm([spur("C", TAKT4), spur("D", D1), spur("QM", qm1), spur("Q", q1)], HEAD4, period=HALB))

# 2. Asynchrones und synchrones Rücksetzen
D2 = tb("111 111 111 111 111 111 111 111")
R2 = tb("000 000 010 000 011 100 000 000")
keine_wechsel_an_flanken("Reset Folie", TAKT4, D2, R2)
qa2 = ff(TAKT4, [D2], f_d, 0, reset=R2, name="Reset asynchron")
qs2 = ff(TAKT4, [[d & (1 - r) for d, r in zip(D2, R2)]], f_d, 0, name="Reset synchron")
check("Reset asynchron", qa2, tb("000 111 100 111 100 000 000 111"))
check("Reset synchron", qs2, tb("000 111 111 111 111 000 000 111"))
SOLL_FOLIEN.append(diagramm([spur("C", TAKT4), spur("D", D2), spur("R", R2), spur("Q (asynchron)", qa2),
                             spur("Q (synchron)", qs2)], HEAD4, period=HALB))

# 3. JK-Flip-Flop
J3, K3 = aus_flankenwerten([1, 1, 0, 1, 0, 1]), aus_flankenwerten([0, 1, 0, 1, 1, 1])
keine_wechsel_an_flanken("JK Folie", TAKT2, J3, K3)
q3 = ff(TAKT2, [J3, K3], f_jk, 0, name="JK Folie")
check("JK Folie: Q nach den Flanken", [q3[i] for i in flanken(TAKT2)], [1, 0, 0, 1, 0, 1])
SOLL_FOLIEN.append(diagramm([spur("C", TAKT2), spur("J", J3), spur("K", K3), spur("Q", q3)], HEAD2, period=HALB))

# 4. T-Flip-Flop
T4 = aus_flankenwerten([1, 1, 0, 1, 0, 1])
keine_wechsel_an_flanken("T Folie", TAKT2, T4)
q4 = ff(TAKT2, [T4], f_t, 0, name="T Folie")
check("T Folie: Q nach den Flanken", [q4[i] for i in flanken(TAKT2)], [1, 0, 0, 1, 1, 0])
SOLL_FOLIEN.append(diagramm([spur("C", TAKT2), spur("T", T4), spur("Q", q4)], HEAD2, period=HALB))

# 5. Frequenzteiler: T = 1
q5 = ff(TAKT2, [[1] * 24], f_t, 0, name="Teiler")
check("Teiler: Periode von Q = 2 Taktperioden", q5, bits("0011 1100 0011 1100 0011 1100")[0:24])
SOLL_FOLIEN.append(diagramm([spur("C", TAKT2), spur("Q", q5)], HEAD2, period=HALB))
check("Teiler: f_Q bei 10 kHz", Fraction(10_000, 2), 5000)

# 6. Setup- und Hold-Fenster (1 Zeichen = 1 ns, T = 10 ns, t_su = 3 ns, t_h = 2 ns; Annahmen)
C6 = bits("00000 11111 00000 11111 00000 11111")
TSU, TH = 3, 2
D6 = [0] + [1] * 12 + [0] * 13 + [1] * 4
fenster = [int(any(e - TSU <= i < e + TH for e in flanken(C6))) for i in range(30)]
check("Fenster", fenster, bits("00111 11000 00111 11000 00111 11000"))


def setup_hold(c, d, tsu, th, q0):
    """Liefert je steigender Flanke 'ok', 'setup' oder 'hold' und den Verlauf von Q (x bei Verletzung)."""
    urteile, q, out = [], q0, []
    wechsel = [i for i in range(1, len(d)) if d[i] != d[i - 1]]
    e = flanken(c)
    for i in range(len(c)):
        if i in e:
            if any(i - tsu <= w < i for w in wechsel) or i in wechsel:
                urteile.append("setup")
                q = X
            elif any(i < w < i + th for w in wechsel):
                urteile.append("hold")
                q = X
            else:
                urteile.append("ok")
                q = d[i - 1]
        out.append(q)
    return urteile, out


u6, q6 = setup_hold(C6, D6, TSU, TH, 0)
check("Setup/Hold Folie: Urteile", u6, ["ok", "setup", "hold"])
SOLL_FOLIEN.append(diagramm([spur("C", C6), spur("D", D6), spur("Fenster", fenster), spur("Q", q6),
                             {"name": "t in ns", "wave": "=...." * 6, "data": ["0", "5", "10", "15", "20", "25"]}],
                            period=HALB))

# Maximale Taktfrequenz (Folie, Annahmen): t_co = 3 ns, längster Pfad 15 ns, t_su = 2 ns
tmin = 3 + 15 + 2
check("f_max Folie: T_min in ns", tmin, 20)
check("f_max Folie: f_max in MHz", Fraction(1000, tmin), 50)
check("Hold Folie: t_co + kürzester Pfad >= t_h (3 + 0 >= 1)", 3 + 0 >= 1, True)

# Charakteristische Gleichungen
for q in (0, 1):
    for j in (0, 1):
        for k in (0, 1):
            soll = {(0, 0): q, (0, 1): 0, (1, 0): 1, (1, 1): 1 - q}[(j, k)]
            check(f"JK-Tabelle J={j} K={k} Q={q}", f_jk(q, j, k), soll)
    for t in (0, 1):
        check(f"T: J = K = T bei T={t} Q={q}", f_jk(q, t, t), f_t(q, t))
        check(f"T aus D: D = T XOR Q bei T={t} Q={q}", f_d(q, t ^ q), f_t(q, t))
    check(f"D aus JK: J = D, K = NICHT D bei Q={q}", [f_jk(q, d, 1 - d) for d in (0, 1)], [0, 1])

# Kurzchecks
check("Kurzcheck 1: Master bei C = 0 transparent, Q_M folgt D", qm1[1:4], D1[1:4])
check("Kurzcheck 2: JK, Q = 1, J = K = 1, zwei Flanken", f_jk(f_jk(1, 1, 1), 1, 1), 1)

# ===========================================================================
# Übungsblatt 9
# ===========================================================================
SOLL_BLATT = []

# Aufgabe 1: Master-Slave-Flip-Flop, steigende und fallende Flanke
DA1 = tb("010 011 101 100 011 110 000 010")
keine_wechsel_an_flanken("A1", TAKT4, DA1)
qma1, qa1 = master_slave(TAKT4, DA1, 0, 0)
check("A1: gleich D-Flip-Flop", qa1, ff(TAKT4, [DA1], f_d, 0, name="A1"))
check("A1: Werte nach den steigenden Flanken", [qa1[i] for i in (4, 12, 20, 28)], [0, 1, 1, 0])
check("A1: anders als das Folienbeispiel", qa1 != q1 and qma1 != qm1, True)
qmf1, qf1 = master_slave(TAKT4, DA1, 0, 0, art="fallend")
check("A1 c): gleich D-Flip-Flop mit fallender Flanke", qf1, ff(TAKT4, [DA1], f_d, 0, art="fallend", name="A1 c"))
check("A1 c): Werte nach den fallenden Flanken", [qf1[i] for i in (8, 16, 24)], [1, 0, 0])
SOLL_BLATT.append(diagramm([spur("C", TAKT4), spur("D", DA1)], HEAD4, period=HALB))
SOLL_BLATT.append(diagramm([spur("C", TAKT4), spur("D", DA1), spur("QM", qma1), spur("Q", qa1),
                            spur("Q fallend", qf1)], HEAD4, period=HALB))

# Aufgabe 2 a): JK-Flip-Flop mit Störimpulsen zwischen den Flanken
JA2 = bits("0111 1000 0110 0111 1111 1000")
KA2 = bits("0111 1000 0111 1000 0110 0111")
keine_wechsel_an_flanken("A2 a", TAKT2, JA2, KA2)
qa2 = ff(TAKT2, [JA2, KA2], f_jk, 0, name="A2 a")
check("A2 a: J, K an den Flanken", [(JA2[i - 1], KA2[i - 1]) for i in flanken(TAKT2)],
      [(1, 1), (0, 0), (1, 1), (1, 0), (1, 1), (0, 1)])
check("A2 a: Q nach den Flanken", [qa2[i] for i in flanken(TAKT2)], [1, 1, 0, 1, 0, 0])
check("A2 a: Impulse zwischen den Flanken", [i for i in range(1, 24) if JA2[i] != JA2[i - 1] and TAKT2[i] == 1] +
      [i for i in range(1, 24) if KA2[i] != KA2[i - 1] and TAKT2[i] == 1], [11, 19])
# Aufgabe 2 b): T-Flip-Flop
TA2 = aus_flankenwerten([0, 1, 1, 1, 0, 1])
keine_wechsel_an_flanken("A2 b", TAKT2, TA2)
qt2 = ff(TAKT2, [TA2], f_t, 0, name="A2 b")
check("A2 b: Q nach den Flanken", [qt2[i] for i in flanken(TAKT2)], [0, 1, 0, 1, 1, 0])
SOLL_BLATT.append(diagramm([spur("C", TAKT2), spur("J", JA2), spur("K", KA2)], HEAD2, period=HALB))
SOLL_BLATT.append(diagramm([spur("C", TAKT2), spur("T", TA2)], HEAD2, period=HALB))
SOLL_BLATT.append(diagramm([spur("C", TAKT2), spur("J", JA2), spur("K", KA2), spur("Q", qa2)], HEAD2, period=HALB))
SOLL_BLATT.append(diagramm([spur("C", TAKT2), spur("T", TA2), spur("Q", qt2)], HEAD2, period=HALB))

# Aufgabe 3: Setup- und Hold-Zeit (Annahmen t_su = 2 ns, t_h = 1 ns, t_co = 3 ns; Flanken bei 10, 20, … ns)
TSU3, TH3, TCO3 = Fraction(2), Fraction(1), Fraction(3)
FLANKEN3 = [10, 20, 30, 40, 50]
WECHSEL3 = [(Fraction(6), 1), (Fraction(19), 0), (Fraction(61, 2), 1), (Fraction(37), 0), (Fraction(45), 1)]


def a3():
    d, q, ergebnis = 0, 0, []
    for e in FLANKEN3:
        vor = [t for t, _ in WECHSEL3 if e - TSU3 <= t <= e]
        nach = [t for t, _ in WECHSEL3 if e < t < e + TH3]
        wert_vor = ([0] + [v for t, v in WECHSEL3 if t < e])[-1]
        if vor:
            ergebnis.append((e, "Setup verletzt", X))
            q = X
        elif nach:
            ergebnis.append((e, "Hold verletzt", X))
            q = X
        else:
            q = wert_vor
            ergebnis.append((e, "eingehalten", q))
    return ergebnis


check("A3 Urteile", a3(), [(10, "eingehalten", 1), (20, "Setup verletzt", X), (30, "Hold verletzt", X),
                           (40, "eingehalten", 0), (50, "eingehalten", 1)])
check("A3 Abstände (letzter Wechsel davor, nächster danach)",
      [(float(e - max(t for t, _ in WECHSEL3 if t <= e)),
        float(min([t for t, _ in WECHSEL3 if t > e], default=e - 1) - e)) for e in FLANKEN3],
      [(4.0, 9.0), (1.0, 10.5), (11.0, 0.5), (3.0, 5.0), (5.0, -1.0)])
check("A3: Q nach der Flanke bei 40 ns gültig ab", 40 + TCO3, 43)

# Aufgabe 4: D-, JK- und T-Flip-Flop am gemeinsamen Takt mit asynchronem Rücksetzen
XA4 = aus_flankenwerten([1, 0, 1, 1, 0, 1])
YA4 = aus_flankenwerten([0, 0, 1, 0, 0, 1])
RA4 = [0] * 24
RA4[15] = RA4[16] = 1          # zwischen der vierten und fünften steigenden Flanke
keine_wechsel_an_flanken("A4", TAKT2, XA4, YA4, RA4)
qd4 = ff(TAKT2, [XA4], f_d, 0, reset=RA4, name="A4 D")
qjk4 = ff(TAKT2, [XA4, YA4], f_jk, 0, reset=RA4, name="A4 JK")
qt4 = ff(TAKT2, [YA4], f_t, 0, reset=RA4, name="A4 T")
e4 = flanken(TAKT2)
check("A4 D nach den Flanken", [qd4[i] for i in e4], [1, 0, 1, 1, 0, 1])
check("A4 JK nach den Flanken", [qjk4[i] for i in e4], [1, 1, 0, 1, 0, 1])
check("A4 T nach den Flanken", [qt4[i] for i in e4], [0, 0, 1, 1, 0, 1])
check("A4 vor (Zeichen 14) und nach dem Rücksetzen (15)", [(qd4[i], qjk4[i], qt4[i]) for i in (14, 15)],
      [(1, 1, 1), (0, 0, 0)])
qt4_ohne = ff(TAKT2, [YA4], f_t, 0, name="A4 T ohne R")
check("A4 c) T ohne Rücksetzen nach den Flanken 5 und 6", [qt4_ohne[i] for i in e4[4:]], [1, 0])
qjk4_ohne = ff(TAKT2, [XA4, YA4], f_jk, 0, name="A4 JK ohne R")
check("A4 c) JK ohne Rücksetzen nach den Flanken 5 und 6", [qjk4_ohne[i] for i in e4[4:]], [1, 0])
SOLL_BLATT.append(diagramm([spur("C", TAKT2), spur("x", XA4), spur("y", YA4), spur("R", RA4)], HEAD2, period=HALB))
SOLL_BLATT.append(diagramm([spur("C", TAKT2), spur("x", XA4), spur("y", YA4), spur("R", RA4), spur("QD", qd4),
                            spur("QJK", qjk4), spur("QT", qt4)], HEAD2, period=HALB))

# Aufgabe 5: maximale Taktfrequenz (Annahmen): 8-Bit-Ripple-Carry-Addierer im Stufenmodell (2n + 1) t_G
TG5 = Fraction(1, 2)          # ns
TCO5, TSU5, TH5 = Fraction(1), Fraction(1, 2), Fraction(1, 4)
pfad5 = (2 * 8 + 1) * TG5
check("A5 längster Pfad in ns", pfad5, Fraction(17, 2))
tmin5 = TCO5 + pfad5 + TSU5
check("A5 T_min in ns", tmin5, 10)
check("A5 f_max in MHz", Fraction(1000) / tmin5, 100)
check("A5 b) Hold: kürzester Pfad 1 t_G, t_co + 0,5 ns >= t_h", TCO5 + 1 * TG5 >= TH5, True)
check("A5 c) 16 Bit: T_min in ns", TCO5 + (2 * 16 + 1) * TG5 + TSU5, 18)
check("A5 c) 16 Bit: f_max in MHz (gerundet)", round(float(Fraction(1000) / (TCO5 + 33 * TG5 + TSU5)), 1), 55.6)
check("A5 d) bei 125 MHz fehlen", tmin5 - Fraction(1000, 125), 2)

# Aufgabe 6: Testfälle für Digital aus dem Übungsblatt
blatt = BLATT.read_text(encoding="utf-8") if BLATT.exists() else ""
tests = re.findall(r"```text\n(.*?)\n```", blatt, re.S)


def zeilen(t):
    z = [l.split() for l in t.strip().splitlines() if l.strip() and not l.startswith("#")]
    return z[0], z[1:]


if len(tests) >= 2:
    kopf, rows = zeilen(tests[0])
    check("A6 a) Kopf", kopf, ["C", "D", "Q"])
    c = [int(r[0]) for r in rows]
    d = [int(r[1]) for r in rows]
    _, q = master_slave(c, d, 0, 0)
    erwartet = [r[2] for r in rows]
    check("A6 a) Testfall (X nur vor der ersten steigenden Flanke)",
          [e for e, w in zip(erwartet, q) if e != "X" and e != str(w)], [])
    check("A6 a) erste steigende Flanke vor dem ersten erwarteten Wert",
          erwartet.index(next(e for e in erwartet if e != "X")) >= flanken(c)[0], True)
    kopf, rows = zeilen(tests[1])
    check("A6 b) Kopf", kopf, ["C", "T", "Q"])
    q = 0
    for r in rows:
        if r[0] == "C":
            q = f_t(q, int(r[1]))
        check(f"A6 b) Zeile {r}", str(q), r[2])
else:
    FEHLER.append("A6: zwei Testfälle im Übungsblatt erwartet")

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
    # 1: D-Flip-Flop, D nur zwischen zwei Flanken kurz 1
    c = bits("0011 0011 0011")
    d = bits("0001 1000 0000")
    check("Quiz 1: kurzer Impuls zwischen den Flanken", ff(c, [d], f_d, 0, name="Quiz 1")[-1], 0)
    check("Quiz 1 Antwort", richtig[0], "Q bleibt 0.")
    q = 0
    for _ in range(3):
        q = f_jk(q, 1, 1)
    check("Quiz 2: JK, Q = 0, J = K = 1, drei Flanken", q, 1)
    check("Quiz 2 Antwort", richtig[1], "Q = 1")
    c40 = bits("0011" * 8)
    q_1 = ff(c40, [[1] * 32], f_t, 0, name="Quiz 3 FF1")
    q_2 = ff(q_1, [[1] * 32], f_t, 0, name="Quiz 3 FF2")
    check("Quiz 3: Periode von Q2 = 4 Taktperioden", q_2, bits("0011 1111 1100 0000 0011 1111 1100 0000"))
    check("Quiz 3: 40 kHz / 4", Fraction(40_000, 4), 10_000)
    check("Quiz 3 Antwort", richtig[2], "10 kHz")
    u, _ = setup_hold(bits("0000011111"), [0] * 6 + [1] * 4, 2, 2, 0)
    check("Quiz 4: Wechsel nach der Flanke innerhalb der Hold-Zeit", u, ["hold"])
    check("Quiz 4 Antwort", richtig[3], "Hold verletzt, Q unbestimmt")
    qm, _ = master_slave([0, 1, 1, 1, 1], [1, 1, 0, 1, 0], 0, 0)
    check("Quiz 5: Master bei C = 1 konstant", qm[1:], [1, 1, 1, 1])
    check("Quiz 5 Antwort", richtig[4], "bleibt konstant")
    check("Quiz 6: asynchrones R wirkt sofort", ff([0, 0, 0, 0], [[1, 1, 1, 1]], f_d, 1, reset=[0, 1, 1, 0]),
          [1, 0, 0, 0])
    check("Quiz 6 Antwort", richtig[5], "sofort")
else:
    FEHLER.append("Quiz-Datei fehlt")

if FEHLER:
    print("\n".join(FEHLER))
    sys.exit(1)
print("Termin 9: alle Rechenprüfungen bestanden.")
