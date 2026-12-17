#!/usr/bin/env python3
"""Rechenprüfung zu Termin 7 (Kombinatorische Schaltungskomponenten II).

Aufruf aus dem Repository-Stamm (nur Python-Standardbibliothek):

    python3 code/pruefung/termin07_rechenpruefung.py

Prüft Multiplexer, Demultiplexer, Decoder, Encoder und die 7-Segment-Ansteuerung
sowie alle Werte aus Folien, Übungsblatt 7 und Quiz zu Termin 7 durch vollständiges
Durchprobieren der Eingangsbelegungen. Minimale disjunktive Formen werden durch
Aufzählen aller Überdeckungen aus Primimplikanten bestimmt (Kostenmaß des Kurses:
zuerst Anzahl der Terme, dann Anzahl der Variablen). Die Testfälle für Digital im
Übungsblatt werden aus dem Text gelesen und gegen die Funktionen geprüft; die Ausführung
in Digital übernimmt code/pruefung/termin07_digital_tests.py.

Kursfestlegungen: Variablen in der genannten Reihenfolge, erste Variable = MSB;
7-Segment-Anzeige mit 6 mit Segment a, 7 ohne Segment f, 9 mit Segment d; BCD-Eingänge
x3 x2 x1 x0. Bei einer Abweichung endet das Skript mit Rückgabewert 1.
"""

from __future__ import annotations

import csv
import re
import sys
from itertools import combinations, product
from pathlib import Path

FEHLER: list[str] = []
WURZEL = Path(__file__).resolve().parents[2]
FOLIEN = WURZEL / "vorlesungen" / "07_kombinatorische_komponenten_2.qmd"
BLATT = WURZEL / "labs" / "lab_07_kombinatorische_komponenten_2.qmd"
QUIZ = WURZEL / "quizacademy" / "termin_07.csv"


def check(name: str, ist, soll) -> None:
    if ist != soll:
        FEHLER.append(f"{name}: ist {ist!r}, soll {soll!r}")


def bits(x: int, n: int) -> tuple[int, ...]:
    return tuple((x >> (n - 1 - k)) & 1 for k in range(n))


# ---------------------------------------------------------------------------
# Bausteine als Funktionen
# ---------------------------------------------------------------------------
def mux(sel: tuple[int, ...], d: list[int]) -> int:
    """Multiplexer: Steuereingänge als Dualzahl (erstes Element = höchster Stellenwert)."""
    return d[int("".join(map(str, sel)), 2)]


def mux2_gleichung(s, d0, d1) -> int:
    return int(((not s) and d0) or (s and d1))


def mux4_gleichung(s1, s0, d) -> int:
    return int(((not s1) and (not s0) and d[0]) or ((not s1) and s0 and d[1])
               or (s1 and (not s0) and d[2]) or (s1 and s0 and d[3]))


def demux(sel, d, n) -> list[int]:
    k = int("".join(map(str, sel)), 2)
    return [d if i == k else 0 for i in range(n)]


def decoder(sel, n, en=1) -> list[int]:
    return demux(sel, en, n)


def encoder_einfach(x3, x2, x1, x0) -> tuple[int, int]:
    return int(x2 or x3), int(x1 or x3)


def prio(x3, x2, x1, x0) -> tuple[int, int, int]:
    """Prioritätsencoder nach Definition: höchster aktiver Eingang, g = mindestens einer aktiv."""
    for nr, x in ((3, x3), (2, x2), (1, x1), (0, x0)):
        if x:
            return nr >> 1, nr & 1, 1
    return 0, 0, 0


def prio_gleichung(x3, x2, x1, x0) -> tuple[int, int, int]:
    return int(x3 or x2), int(x3 or ((not x2) and x1)), int(x3 or x2 or x1 or x0)


def mehrheit(a, b, c) -> int:
    return int(a + b + c >= 2)


# ---------------------------------------------------------------------------
# Minimierung (vollständige Suche)
# ---------------------------------------------------------------------------
def felder(term: str) -> frozenset[int]:
    n = len(term)
    return frozenset(i for i in range(2 ** n) if all(t == "-" or int(t) == b for t, b in zip(term, bits(i, n))))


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
            return best, sorted(sorted(c) for c in loes if kosten(c) == best)
    raise AssertionError


def auswerten(terme, i: int, n: int) -> int:
    return int(any(i in felder(t) for t in terme))


# ===========================================================================
# 7-Segment-Festlegung
# ===========================================================================
SEGMENTE = {0: "abcdef", 1: "bc", 2: "abdeg", 3: "abcdg", 4: "bcfg", 5: "acdfg",
            6: "acdefg", 7: "abc", 8: "abcdefg", 9: "abcdfg"}
PSEUDO = set(range(10, 16))
sys.path.insert(0, str(WURZEL / "code" / "abbildungen"))
import termin07_komponenten as fig  # noqa: E402

check("Segmentfestlegung = Abbildungsgenerator", fig.SEGMENTE, SEGMENTE)


def einsen(s: str) -> set[int]:
    return {z for z in range(10) if s in SEGMENTE[z]}


# Segmenttabelle der Folie gegen die Festlegung
folien = FOLIEN.read_text(encoding="utf-8")
m = re.search(r"## Segmenttabelle\n\n(.*?)\n\n::: notes", folien, re.S)
tabelle = {}
for zeile in m.group(1).splitlines()[2:]:
    teile = [t.strip() for t in zeile.strip("|").split("|")]
    tabelle[int(teile[0])] = (teile[1], "".join(s for s, v in zip("abcdefg", teile[2:]) if v == "1"))
check("Segmenttabelle der Folie", tabelle, {z: (format(z, "04b"), SEGMENTE[z]) for z in range(10)})
check("Ziffer 8: alle Segmente", SEGMENTE[8], "abcdefg")
check("Folie: Segment e bei 0, 2, 6, 8", einsen("e"), {0, 2, 6, 8})
check("Folie: c dunkel nur bei 2, g dunkel bei 0, 1, 7",
      (set(range(10)) - einsen("c"), set(range(10)) - einsen("g")), ({2}, {0, 1, 7}))

# ===========================================================================
# Folien Abschnitt 1: Multiplexer und Demultiplexer
# ===========================================================================
check("2-zu-1-MUX: Gleichung = Definition",
      all(mux2_gleichung(s, d0, d1) == mux((s,), [d0, d1]) for s, d0, d1 in product((0, 1), repeat=3)), True)
check("Folie 2-zu-1: s = 1, d0 = 1, d1 = 0 -> 0", mux2_gleichung(1, 1, 0), 0)
check("4-zu-1-MUX: Gleichung = Definition",
      all(mux4_gleichung(s1, s0, d) == mux((s1, s0), list(d)) for s1, s0 in product((0, 1), repeat=2)
          for d in product((0, 1), repeat=4)), True)
check("Folie 4-zu-1: s1 s0 = 10 wählt d2", mux((1, 0), ["d0", "d1", "d2", "d3"]), "d2")
check("Multiplexerbaum = 4-zu-1-MUX",
      all(mux((s1,), [mux((s0,), d[:2]), mux((s0,), d[2:])]) == mux((s1, s0), list(d))
          for s1, s0 in product((0, 1), repeat=2) for d in product((0, 1), repeat=4)), True)
check("Folie Baum: s1 s0 = 01 -> d1", mux((0,), [mux((1,), ["d0", "d1"]), mux((1,), ["d2", "d3"])]), "d1")
check("16-zu-1 einstufig: UND mit 5 Eingängen", 4 + 1, 5)
check("Kurzcheck MUX: d = 1,0,0,1 bei 10", mux((1, 0), [1, 0, 0, 1]), 0)
check("Kurzcheck MUX: XNOR", all(mux((s1, s0), [1, 0, 0, 1]) == int(s1 == s0) for s1, s0 in product((0, 1), repeat=2)),
      True)
check("Kurzcheck DEMUX: s = 10, d blinkt", [demux((1, 0), d, 4) for d in (0, 1)], [[0, 0, 0, 0], [0, 0, 1, 0]])
check("Funktionsgenerator: Spalte y Mehrheit", [mehrheit(*bits(i, 3)) for i in range(8)], [0, 0, 0, 1, 0, 1, 1, 1])
check("Funktionsgenerator: a b c = 101 wählt Eingang 5 mit 1", mehrheit(1, 0, 1), 1)
check("Mehrheit 4-zu-1: d = 0, c, c, 1",
      all(mux((a, b), [0, c, c, 1]) == mehrheit(a, b, c) for a, b, c in product((0, 1), repeat=3)), True)
check("Folie: a = 1, b = 0, c = 1 -> Eingang 2 = c = 1", mux((1, 0), [0, 1, 1, 1]), 1)

# ===========================================================================
# Folien Abschnitt 2: Decoder und Encoder
# ===========================================================================
check("2-zu-4-Decoder: y_i = Minterm", all(
    decoder((x1, x0), 4) == [int((not x1) and (not x0)), int((not x1) and x0), int(x1 and (not x0)), int(x1 and x0)]
    for x1, x0 in product((0, 1), repeat=2)), True)
check("Decoder mit EN = Demultiplexer", all(decoder(s, 4, d) == demux(s, d, 4)
                                            for s in product((0, 1), repeat=2) for d in (0, 1)), True)
check("Decoder + ODER: Mehrheit = y3 v y5 v y6 v y7", all(
    mehrheit(a, b, c) == int(any(decoder((a, b, c), 8)[i] for i in (3, 5, 6, 7))) for a, b, c in product((0, 1), repeat=3)),
      True)
check("Encoder bei 1-aus-4", [encoder_einfach(*[int(k == i) for k in (3, 2, 1, 0)]) for i in range(4)],
      [(0, 0), (0, 1), (1, 0), (1, 1)])
check("Encoder: Tasten 1 und 2 -> 11", encoder_einfach(0, 1, 1, 0), (1, 1))
check("Encoder: keine Taste -> 00", encoder_einfach(0, 0, 0, 0), (0, 0))
check("Prioritätsencoder: Gleichungen = Definition",
      all(prio(*x) == prio_gleichung(*x) for x in product((0, 1), repeat=4)), True)
# Tabelle der Folie mit Strichen
for zeile, soll in (("1---", (1, 1, 1)), ("01--", (1, 0, 1)), ("001-", (0, 1, 1)), ("0001", (0, 0, 1)),
                    ("0000", (0, 0, 0))):
    check(f"Prioritätstabelle {zeile}", {prio(*bits(i, 4)) for i in felder(zeile)}, {soll})
check("Einstieg 1/2: mindestens 4 Leitungen", min(n for n in range(1, 11) if 2 ** n >= 10), 4)
check("Kurzcheck Decoder low-aktiv 101: nur Ausgang 5 ist 0",
      [i for i, y in enumerate(decoder((1, 0, 1), 8)) if 1 - y == 0], [5])
check("Kurzcheck Prioritätsencoder x2, x0", prio(0, 1, 0, 1), (1, 0, 1))
check("Kurzcheck: einfacher Encoder x2, x0", encoder_einfach(0, 1, 0, 1), (1, 0))
check("Kurzcheck: x2, x1 einfach 11, Priorität 10", (encoder_einfach(0, 1, 1, 0), prio(0, 1, 1, 0)[:2]),
      ((1, 1), (1, 0)))

# ===========================================================================
# Folien Abschnitt 3: Segment e, Segment c, Pseudotetraden
# ===========================================================================
MIN_X = {s: minimale_formen(4, einsen(s), PSEUDO) for s in "abcdefg"}
MIN_0 = {s: minimale_formen(4, einsen(s)) for s in "abcdefg"}
check("Segment e mit X", MIN_X["e"], ((2, 4), [["--10", "-0-0"]]))
check("Segment e ohne X", MIN_0["e"], ((2, 6), [["-000", "0-10"]]))
check("Segment e: Werte für 10 bis 15", [auswerten(["-0-0", "--10"], i, 4) for i in range(10, 16)], [1, 0, 0, 0, 1, 0])
check("Segment e = NICHT x0 UND (NICHT x2 ODER x1)",
      all(auswerten(["-0-0", "--10"], i, 4) == int((not bits(i, 4)[3]) and ((not bits(i, 4)[1]) or bits(i, 4)[2]))
          for i in range(16)), True)
check("Regel e: gerade Ziffer außer 4", {z for z in range(10) if z % 2 == 0 and z != 4}, einsen("e"))
check("Segment c mit X: x2 v NICHT x1 v x0", MIN_X["c"], ((3, 3), [["---1", "--0-", "-1--"]]))
check("Kurzcheck: Ziffer 4", SEGMENTE[4], "bcfg")
for s in "abcdefg":
    werte = {auswerten(t, 0b1010, 4) for t in MIN_X[s][1]}
    check(f"1010: Segment {s} eindeutig über alle minimalen Formen", len(werte), 1)
check("Folie Pseudotetraden: 1010 zeigt a, b, d, e, f, g",
      "".join(s for s in "abcdefg" if auswerten(MIN_X[s][1][0], 0b1010, 4)), "abdefg")
check("1010 ist keine Ziffer", "abdefg" in SEGMENTE.values(), False)

# ===========================================================================
# Übungsblatt 7
# ===========================================================================
def y1(a, b, c) -> int:
    return int(((not a) and c) or (b and (not c)))


spalte = [y1(*bits(i, 3)) for i in range(8)]
check("A1 a) Spalte y", spalte, [0, 1, 1, 1, 0, 0, 1, 0])
check("A1 b) 8-zu-1", all(mux(bits(i, 3), spalte) == spalte[i] for i in range(8)), True)


def zuordnen(steuer: tuple[int, int], rest: int):
    """Dateneingänge eines 4-zu-1-MUX: Steuervariablen (Indizes in a, b, c), Restvariable."""
    out = []
    for s1, s0 in product((0, 1), repeat=2):
        werte = []
        for r in (0, 1):
            v = [0, 0, 0]
            v[steuer[0]], v[steuer[1]], v[rest] = s1, s0, r
            werte.append(y1(*v))
        out.append({(0, 0): "0", (1, 1): "1", (0, 1): "abc"[rest], (1, 0): "¬" + "abc"[rest]}[tuple(werte)])
    return out


check("A1 c) a, b an den Steuereingängen", zuordnen((0, 1), 2), ["c", "1", "0", "¬c"])
check("A1 d) b, c an den Steuereingängen", zuordnen((1, 2), 0), ["0", "¬a", "1", "¬a"])
check("A1 e) a, c an den Steuereingängen", zuordnen((0, 2), 1), ["b", "1", "b", "0"])
check("A1 e) c, a an den Steuereingängen", zuordnen((2, 0), 1), ["b", "b", "1", "0"])
ohne_inverter = [(s, r) for s, r in (((0, 1), 2), ((1, 0), 2), ((1, 2), 0), ((2, 1), 0), ((0, 2), 1), ((2, 0), 1))
                 if not any(x.startswith("¬") for x in zuordnen(s, r))]
check("A1 e) nur a und c ohne Inverter", ohne_inverter, [((0, 2), 1), ((2, 0), 1)])

# Aufgabe 2
for en, x1, x0 in product((0, 1), repeat=3):
    soll = [int(en and (2 * x1 + x0) == k) for k in range(4)]
    gl = [int(en and not x1 and not x0), int(en and not x1 and x0), int(en and x1 and not x0), int(en and x1 and x0)]
    check(f"A2 b) EN={en} x={x1}{x0}", gl, soll)
def decoder_low(en_n, x1, x0) -> list[int]:
    """Low-aktive Freigabe und low-aktive Ausgänge: NAND mit Negationskreis am Freigabeeingang."""
    return [int(not ((not en_n) and m)) for m in decoder((x1, x0), 4)]


check("A2 c) gesperrt: alle Ausgänge 1", [decoder_low(1, x1, x0) for x1, x0 in product((0, 1), repeat=2)],
      [[1, 1, 1, 1]] * 4)
check("A2 c) freigegeben: nur gewählter Ausgang 0", all(
    decoder_low(0, x1, x0) == [1 - y for y in decoder((x1, x0), 4)] for x1, x0 in product((0, 1), repeat=2)), True)
check("A2 d) d am EN-Eingang: gewählter Ausgang = d, übrige 1", all(
    decoder_low(d, x1, x0) == [d if k == 2 * x1 + x0 else 1 for k in range(4)]
    for d, x1, x0 in product((0, 1), repeat=3)), True)

# Aufgabe 3
check("A3 a) Segment f", einsen("f"), {0, 4, 5, 6, 8, 9})
check("A3 b) mit X", MIN_X["f"], ((4, 7), [sorted(["1---", "-10-", "-1-0", "--00"])]))
check("A3 c) ohne X", MIN_0["f"][0], (4, 12))
check("A3 c) beide Lösungen ohne X", MIN_0["f"][1],
      sorted([sorted(["010-", "01-0", "0-00", "100-"]), sorted(["010-", "01-0", "100-", "-000"])]))
check("A3 d) Werte 10 bis 15", [auswerten(MIN_X["f"][1][0], i, 4) for i in range(10, 16)], [1] * 6)

# Aufgabe 4
a_wert = {z: int("a" in SEGMENTE[z]) for z in range(10)}
check("A4 Segment a", einsen("a"), {0, 2, 3, 5, 6, 7, 8, 9})
d8 = []
for g in range(8):
    paar = tuple(a_wert.get(2 * g + x0) for x0 in (0, 1))
    d8.append({(1, 0): "¬x0", (1, 1): "1", (0, 1): "x0", (0, 0): "0", (None, None): "X"}[paar])
check("A4 a) Dateneingänge", d8, ["¬x0", "1", "x0", "1", "1", "X", "X", "X"])
check("A4 a) mit d5..d7 = 1 gleich der minimalen Form",
      all(mux(bits(i >> 1, 3), [1 - (i & 1), 1, i & 1, 1, 1, 1, 1, 1]) == auswerten(MIN_X["a"][1][0], i, 4)
          for i in range(16)), True)
check("A4 minimale Form a", MIN_X["a"], ((4, 6), [sorted(["1---", "--1-", "-1-1", "-0-0"])]))
d4 = []
for g in range(4):
    werte = tuple(a_wert.get(4 * g + k) for k in range(4))
    d4.append(werte)
check("A4 b) Blöcke", d4, [(1, 0, 1, 1), (0, 1, 1, 1), (1, 1, None, None), (None,) * 4])
check("A4 b) d0 = x1 v NICHT x0, d1 = x1 v x0",
      ([int(x1 or not x0) for x1, x0 in product((0, 1), repeat=2)], [int(x1 or x0) for x1, x0 in product((0, 1), repeat=2)]),
      ([1, 0, 1, 1], [0, 1, 1, 1]))
check("A4 c) 1100 wählt Eingang 6", 0b1100 >> 1, 6)

# Aufgabe 5
check("A5 a) 3-zu-8 aus zwei 2-zu-4", all(
    decoder((x1, x0), 4, 1 - x2) + decoder((x1, x0), 4, x2) == decoder((x2, x1, x0), 8)
    for x2, x1, x0 in product((0, 1), repeat=3)), True)
check("A5 b) mit EN", all(
    decoder((x1, x0), 4, en and not x2) + decoder((x1, x0), 4, en and x2) == decoder((x2, x1, x0), 8, en)
    for en, x2, x1, x0 in product((0, 1), repeat=4)), True)
check("A5 d) x2 und x1", (encoder_einfach(0, 1, 1, 0), prio_gleichung(0, 1, 1, 0)), ((1, 1), (1, 0, 1)))

# Aufgabe 6: Testfälle aus dem Übungsblatt
blatt = BLATT.read_text(encoding="utf-8")
tests = re.findall(r"```text\n(.*?)```", blatt, re.S)
check("A6 Anzahl Testfälle", len(tests), 2)
t1 = [list(map(int, z.split())) for z in tests[0].splitlines()[1:]]
check("A6 a) Kopf", tests[0].splitlines()[0].split(), ["a", "b", "c", "y"])
check("A6 a) Zeilen", [(a, b, c, y) for a, b, c, y in t1], [(*bits(i, 3), y1(*bits(i, 3))) for i in range(8)])
check("A6 a) MUX-Lösung besteht", all(mux((a, b), [c, 1, 0, 1 - c]) == y for a, b, c, y in t1), True)
check("A6 a) vertauschte Bits scheitern genau bei a ungleich b",
      [(a, b, c) for a, b, c, y in t1 if mux((b, a), [c, 1, 0, 1 - c]) != y],
      [(a, b, c) for a, b, c, y in t1 if a != b])
t2 = [list(map(int, z.split())) for z in tests[1].splitlines()[1:]]
check("A6 b) Kopf", tests[1].splitlines()[0].split(), ["x3", "x2", "x1", "x0", "sa"])
check("A6 b) Zeilen", [tuple(z) for z in t2], [(*bits(i, 4), a_wert[i]) for i in range(10)])
check("A6 b) 4-zu-1-Lösung besteht", all(
    mux((x3, x2), [int(x1 or not x0), int(x1 or x0), 1, 1]) == sa for x3, x2, x1, x0, sa in t2), True)

# ===========================================================================
# Quiz
# ===========================================================================
quiz = list(csv.reader(QUIZ.open(encoding="utf-8"), delimiter=";"))[1:]
richtig = [r[2 + 2 * [r[k] for k in (3, 5, 7, 9)].index("correct")] for r in quiz]
check("Quiz 1: d = c, ¬c, ¬c, c ist a XOR b XOR c",
      all(mux((a, b), [c, 1 - c, 1 - c, c]) == a ^ b ^ c for a, b, c in product((0, 1), repeat=3)), True)
check("Quiz 1 Antwort", richtig[0], "a ⊕ b ⊕ c")
check("Quiz 1 Distraktor Mehrheit braucht 0, c, c, 1",
      any(mux((a, b), [c, 1 - c, 1 - c, c]) != mehrheit(a, b, c) for a, b, c in product((0, 1), repeat=3)), True)
quiz2 = {3, 4, 5}
quiz2_d = [{(0, 0): "0", (1, 1): "1", (0, 1): "c", (1, 0): "¬c"}[
    tuple(int(4 * a + 2 * b + c in quiz2) for c in (0, 1))] for a, b in product((0, 1), repeat=2)]
check("Quiz 2 Dateneingänge", quiz2_d, ["0", "c", "1", "0"])
check("Quiz 2 Antwort d1", quiz2_d[1], richtig[1])
check("Quiz 3", [i for i, y in enumerate(decoder((1, 1, 0), 8)) if y == 1], [6])
check("Quiz 3 Antwort", richtig[2], "nur Ausgang 6")
check("Quiz 4", demux((1, 1), 0, 4), [0, 0, 0, 0])
check("Quiz 4 Antwort", richtig[3], "alle vier sind 0")
check("Quiz 5: Belegungen mit 01 und g = 1", sorted(format(i, "04b") for i in range(16)
                                                if prio(*bits(i, 4)) == (0, 1, 1)), ["0010", "0011"])
check("Quiz 5 Antwort", richtig[4], "0011")
check("Quiz 5 Distraktoren", [prio(*bits(int(z, 2), 4))[:2] for z in ("0110", "0001", "1010")],
      [(1, 0), (0, 0), (1, 1)])
check("Quiz 6 Antwort", richtig[5], "Die Quelle liefert nur BCD-Ziffern.")

if FEHLER:
    print("\n".join(FEHLER))
    sys.exit(1)
print("Termin 7: alle Rechenprüfungen bestanden.")
