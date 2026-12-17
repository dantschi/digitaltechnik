#!/usr/bin/env python3
"""Rechenprüfung zu Termin 4 (Logische Funktionen & Normalformen).

Aufruf aus dem Repository-Stamm (nur Python-Standardbibliothek):

    python3 code/pruefung/termin04_rechenpruefung.py

Prüft die Wahrheitstabellen, Normalformen, Vereinfachungen und Gatterschaltungen aus
Folien, Übungsblatt und Quiz von Termin 4 über sämtliche Eingangsbelegungen. Zeilen
werden wie im Kurs nummeriert: Die Belegung, als Dualzahl gelesen, ergibt die
Zeilennummer, die erste Variable ist das MSB. Aussagen über Mindestgatterzahlen und
Universalgatter werden durch vollständiges Durchprobieren nachgewiesen.
Bei einer Abweichung endet das Skript mit Rückgabewert 1.
"""

from __future__ import annotations

import sys
from itertools import combinations, combinations_with_replacement, product

FEHLER: list[str] = []


def check(name: str, ist, soll) -> None:
    if ist != soll:
        FEHLER.append(f"{name}: ist {ist!r}, soll {soll!r}")


def nicht(x: int) -> int:
    return 1 - x


def nand(*x: int) -> int:
    return nicht(min(x))


def nor(*x: int) -> int:
    return nicht(max(x))


def xor(x: int, y: int) -> int:
    return x ^ y


def tabelle(f, n: int) -> list[int]:
    """Ausgangsspalte in Zeilenreihenfolge 0 bis 2^n - 1 (erste Variable = MSB)."""
    return [f(*belegung) for belegung in product((0, 1), repeat=n)]


def einsen(f, n: int) -> list[int]:
    return [i for i, y in enumerate(tabelle(f, n)) if y == 1]


def nullen(f, n: int) -> list[int]:
    return [i for i, y in enumerate(tabelle(f, n)) if y == 0]


def bits(i: int, n: int) -> tuple[int, ...]:
    return tuple((i >> (n - 1 - k)) & 1 for k in range(n))


def minterm(i: int, n: int):
    """m_i: 1 genau in Zeile i (0 in der Zeile -> negierte Variable)."""
    return lambda *x: int(x == bits(i, n))


def maxterm(i: int, n: int):
    """M_i: 0 genau in Zeile i (1 in der Zeile -> negierte Variable)."""
    return lambda *x: int(x != bits(i, n))


def dnf(zeilen: list[int], n: int):
    return lambda *x: max([minterm(i, n)(*x) for i in zeilen], default=0)


def knf(zeilen: list[int], n: int):
    return lambda *x: min([maxterm(i, n)(*x) for i in zeilen], default=1)


def gleich(name: str, f, g, n: int) -> None:
    check(name, tabelle(f, n), tabelle(g, n))


# --- Abschnitt 1: Schaltfunktionen und Gatter -------------------------------
check("Anzahl Funktionen n = 1, 2, 3, 4", [2 ** (2 ** n) for n in (1, 2, 3, 4)], [4, 16, 256, 65536])
check("Kurzcheck Gatter a=1, b=0", (nand(1, 0), nor(1, 0), xor(1, 0), nicht(xor(1, 0))), (1, 0, 1, 0))
check("Kurzcheck NOR3", einsen(lambda a, b, c: nor(a, b, c), 3), [0])
check("Einstiegsfrage Treppenhaus", einsen(xor, 2), [1, 2])

beispiel = lambda a, b, c: (a & nicht(b)) | (b & c)
check("Beispiel (a ∧ ¬b) ∨ (b ∧ c)", einsen(beispiel, 3), [3, 4, 5, 7])
check("Jalousie s ∧ ¬w ∧ ¬m", einsen(lambda s, w, m: s & nicht(w) & nicht(m), 3), [4])

# --- Mehrheitsentscheid -------------------------------------------------------
mehrheit = lambda a, b, c: int(a + b + c >= 2)
check("Mehrheit Minterme", einsen(mehrheit, 3), [3, 5, 6, 7])
check("Mehrheit Maxterme", nullen(mehrheit, 3), [0, 1, 2, 4])
gleich("Mehrheit DNF", dnf([3, 5, 6, 7], 3), mehrheit, 3)
gleich("Mehrheit KNF", knf([0, 1, 2, 4], 3), mehrheit, 3)
gleich("Mehrheit disjunktive Form", lambda a, b, c: (b & c) | (a & c) | (a & b), mehrheit, 3)
gleich("Mehrheit konjunktive Form", lambda a, b, c: (a | b) & (a | c) & (b | c), mehrheit, 3)
gleich("Mehrheit NAND-NAND", lambda a, b, c: nand(nand(a, b), nand(a, c), nand(b, c)), mehrheit, 3)
gleich("Mehrheit NOR-NOR", lambda a, b, c: nor(nor(a, b), nor(a, c), nor(b, c)), mehrheit, 3)
gleich("Mehrheit selbstdual", lambda a, b, c: nicht(mehrheit(nicht(a), nicht(b), nicht(c))), mehrheit, 3)
gleich("Mehrheit: dualer Ausdruck gleich", lambda a, b, c: (b | c) & (a | c) & (a | b), mehrheit, 3)
# Folie DNF oder KNF: 15 Einsen, eine Null -> KNF a ∨ b ∨ c ∨ d
gleich("15 Einsen: KNF", knf([0], 4), lambda a, b, c, d: a | b | c | d, 4)

# Kurzcheck Minterm oder Maxterm (Zeile 6)
check("m6", einsen(lambda a, b, c: a & b & nicht(c), 3), [6])
check("M6", nullen(lambda a, b, c: nicht(a) | nicht(b) | c, 3), [6])
check("a ∨ b ∨ ¬c ist M1", nullen(lambda a, b, c: a | b | nicht(c), 3), [1])

# --- Abschnitt 3: Universalgatter --------------------------------------------
gleich("NICHT aus NAND", lambda a: nand(a, a), nicht, 1)
gleich("UND aus NAND", lambda a, b: nand(nand(a, b), nand(a, b)), lambda a, b: a & b, 2)
gleich("ODER aus NAND", lambda a, b: nand(nand(a, a), nand(b, b)), lambda a, b: a | b, 2)
gleich("NICHT aus NOR", lambda a: nor(a, a), nicht, 1)
gleich("ODER aus NOR", lambda a, b: nor(nor(a, b), nor(a, b)), lambda a, b: a | b, 2)
gleich("UND aus NOR", lambda a, b: nor(nor(a, a), nor(b, b)), lambda a, b: a & b, 2)
gleich("ODER mit negierten Eingängen = NAND", lambda a, b: nicht(a) | nicht(b), nand, 2)
gleich("UND mit negierten Eingängen = NOR", lambda a, b: nicht(a) & nicht(b), nor, 2)
gleich("Kurzcheck Negationskreise", lambda a, b: nicht(nicht(a) | nicht(b)), lambda a, b: a & b, 2)

# XOR aus vier NAND (Folie) mit Hilfsspalten x, u, v
for a, b in product((0, 1), repeat=2):
    x = nand(a, b)
    u, v = nand(a, x), nand(b, x)
    check(f"XOR aus 4 NAND {a}{b}", nand(u, v), a ^ b)
check("XOR 4 NAND Spalten u, v",
      [(nand(a, nand(a, b)), nand(b, nand(a, b))) for a, b in product((0, 1), repeat=2)],
      [(1, 1), (1, 0), (0, 1), (1, 1)])
# Herleitung in den Notizen: negierte Variable erweitern, gemeinsamen Teilausdruck bilden
gleich("XOR-Herleitung Schritt 2: a UND NICHT b = a UND (NICHT a ODER NICHT b)",
       lambda a, b: a & nicht(b), lambda a, b: a & (nicht(a) | nicht(b)), 2)
gleich("XOR-Herleitung Schritt 2: NICHT a UND b = (NICHT a ODER NICHT b) UND b",
       lambda a, b: nicht(a) & b, lambda a, b: (nicht(a) | nicht(b)) & b, 2)
gleich("XOR-Herleitung Schritt 3: (a UND x) ODER (x UND b) mit x = NAND(a, b)",
       lambda a, b: (a & nand(a, b)) | (nand(a, b) & b), lambda a, b: a ^ b, 2)

# Monotonie: UND, ODER (auch mit Konstanten) monoton, NICHT nicht
def monoton(f, n: int) -> bool:
    t = tabelle(f, n)
    return all(t[i] <= t[j] for i in range(2 ** n) for j in range(2 ** n) if i & j == i)


check("UND, ODER monoton", (monoton(lambda a, b: a & b, 2), monoton(lambda a, b: a | b, 2)), (True, True))
check("NICHT nicht monoton", monoton(nicht, 1), False)
# Abschluss: alle aus a, b und den Konstanten mit UND/ODER erzeugbaren Funktionen sind monoton
def abschluss(startmenge: set[tuple[int, ...]], operationen) -> set[tuple[int, ...]]:
    menge = set(startmenge)
    while True:
        neu = {tuple(op(x, y) for x, y in zip(f, g)) for f in menge for g in menge for op in operationen}
        if neu <= menge:
            return menge
        menge |= neu


A, B = (0, 0, 1, 1), (0, 1, 0, 1)
und_oder = abschluss({A, B, (0, 0, 0, 0), (1, 1, 1, 1)}, [lambda x, y: x & y, lambda x, y: x | y])
check("UND/ODER mit Konstanten: nur monotone Funktionen",
      all(monoton(lambda a, b, t=t: t[2 * a + b], 2) for t in und_oder), True)
check("UND/ODER mit Konstanten: kein ¬a", (1, 1, 0, 0) in und_oder, False)

# Nur NAND und NOR sind unter den 16 Funktionen mit zwei Eingängen allein vollständig
vollstaendig = []
for k in range(16):
    t = bits(k, 4)  # Ausgang für (0,0), (0,1), (1,0), (1,1)
    menge = abschluss({A, B}, [lambda x, y, t=t: t[2 * x + y]])
    if len(menge) == 16:
        vollstaendig.append(t)
check("Universalgatter", sorted(vollstaendig), sorted([(1, 1, 1, 0), (1, 0, 0, 0)]))


# Mindestanzahl NAND-Gatter mit zwei Eingängen (vollständiges Durchprobieren)
def nand_funktionen(eingaenge: list[tuple[int, ...]], gatter: int) -> set[tuple[int, ...]]:
    """Alle Funktionen, die ein Netz aus genau `gatter` NAND2 an seinem letzten Gatter liefert."""
    ergebnis: set[tuple[int, ...]] = set()

    def rekursion(signale: list[tuple[int, ...]], rest: int) -> None:
        for x, y in combinations_with_replacement(range(len(signale)), 2):
            neu = tuple(nand(p, q) for p, q in zip(signale[x], signale[y]))
            if rest == 1:
                ergebnis.add(neu)
            else:
                rekursion(signale + [neu], rest - 1)

    rekursion(list(eingaenge), gatter)
    return ergebnis


def min_nand(ziel: tuple[int, ...], eingaenge: list[tuple[int, ...]], maximal: int = 4) -> int | None:
    for g in range(1, maximal + 1):
        if ziel in nand_funktionen(eingaenge, g):
            return g
    return None


ODER = tuple(a | b for a, b in zip(A, B))
check("ODER braucht 3 NAND2", min_nand(ODER, [A, B]), 3)
check("UND braucht 2 NAND2", min_nand(tuple(a & b for a, b in zip(A, B)), [A, B]), 2)
check("XOR braucht 4 NAND2", min_nand(tuple(a ^ b for a, b in zip(A, B)), [A, B]), 4)
check("Quiz a ∨ ¬b braucht 2 NAND2", min_nand(tuple(a | nicht(b) for a, b in zip(A, B)), [A, B]), 2)
check("Quiz ein NAND2 liefert nur", nand_funktionen([A, B], 1), {(1, 1, 1, 0), (1, 1, 0, 0), (1, 0, 1, 0)})

# NAND ist nicht assoziativ (Aufgabe 5c)
gegen = [x for x in product((0, 1), repeat=3) if nand(nand(x[0], x[1]), x[2]) != nand(*x)]
check("NAND-Kette Gegenbeispiele", (0, 0, 1) in gegen, True)
gleich("NAND-Kette = (a ∧ b) ∨ ¬c", lambda a, b, c: nand(nand(a, b), c), lambda a, b, c: (a & b) | nicht(c), 3)
gleich("NAND3 aus drei NAND2", lambda a, b, c: nand(nand(nand(a, b), nand(a, b)), c), nand, 3)

# --- Übungsblatt 4 ------------------------------------------------------------
tresor = lambda d, k, s: d | (k & s)
check("Aufgabe 1a Tresor", einsen(tresor, 3), [3, 4, 5, 6, 7])
gleich("Aufgabe 2a DNF", dnf([3, 4, 5, 6, 7], 3), tresor, 3)
gleich("Aufgabe 2a KNF", knf([0, 1, 2], 3), tresor, 3)
gleich("Aufgabe 2a KNF ausgeschrieben",
       lambda d, k, s: (d | k | s) & (d | k | nicht(s)) & (d | nicht(k) | s), tresor, 3)
gleich("Aufgabe 2b M0 ∧ M1", lambda d, k, s: maxterm(0, 3)(d, k, s) & maxterm(1, 3)(d, k, s), lambda d, k, s: d | k, 3)
gleich("Aufgabe 2b M0 ∧ M2", lambda d, k, s: maxterm(0, 3)(d, k, s) & maxterm(2, 3)(d, k, s), lambda d, k, s: d | s, 3)
gleich("Aufgabe 2b Ergebnis", lambda d, k, s: (d | k) & (d | s), tresor, 3)

luefter = lambda l, h, f: (l | h) & nicht(f)
check("Aufgabe 1b Lüfter", einsen(luefter, 3), [2, 4, 6])

netz = lambda a, b, c: nand(nand(a, b), b ^ c)
check("Aufgabe 1c Netz", einsen(netz, 3), [0, 3, 4, 6, 7])
check("Aufgabe 1c Spalten p, q", [(nand(a, b), b ^ c) for a, b, c in product((0, 1), repeat=3)],
      [(1, 0), (1, 1), (1, 1), (1, 0), (1, 0), (1, 1), (0, 1), (0, 0)])
gleich("Aufgabe 1c De Morgan", netz, lambda a, b, c: (a & b) | nicht(b ^ c), 3)

knf_2c = lambda a, b, c: (a | b | c) & (nicht(a) | b | nicht(c))
check("Aufgabe 2c Nullen", nullen(knf_2c, 3), [0, 5])
gleich("Aufgabe 2c DNF", dnf([1, 2, 3, 4, 6, 7], 3), knf_2c, 3)

gleich("Aufgabe 3b NAND", lambda d, k, s: nand(nand(d, d), nand(k, s)), tresor, 3)
check("Aufgabe 3b Spalten G1, G2",
      [(nand(d, d), nand(k, s)) for d, k, s in product((0, 1), repeat=3)],
      [(1, 1), (1, 1), (1, 1), (1, 0), (0, 1), (0, 1), (0, 1), (0, 0)])
gleich("Aufgabe 3c NOR", lambda d, k, s: nor(nor(k, d), nor(d, s)), tresor, 3)
check("Aufgabe 3c Spalten G1, G2 (Zeilen 0-2)",
      [(nor(k, d), nor(d, s)) for d, k, s in list(product((0, 1), repeat=3))[:3]],
      [(1, 1), (1, 0), (0, 1)])

warn = lambda v, t, g: v & (t | nicht(g))
check("Aufgabe 4a Warnleuchte", einsen(warn, 3), [4, 6, 7])
check("Aufgabe 4b Anzahl Minterme/Maxterme", (len(einsen(warn, 3)), len(nullen(warn, 3))), (3, 5))
gleich("Aufgabe 4b DNF", dnf([4, 6, 7], 3), warn, 3)
gleich("Aufgabe 4c m4 ∨ m6", lambda v, t, g: minterm(4, 3)(v, t, g) | minterm(6, 3)(v, t, g),
       lambda v, t, g: v & nicht(g), 3)
gleich("Aufgabe 4c m6 ∨ m7", lambda v, t, g: minterm(6, 3)(v, t, g) | minterm(7, 3)(v, t, g),
       lambda v, t, g: v & t, 3)
gleich("Aufgabe 4c disjunktive Form", lambda v, t, g: (v & t) | (v & nicht(g)), warn, 3)
warn_nand = lambda v, t, g: nand(nand(t, v), nand(v, nand(g, g)))
gleich("Aufgabe 4d NAND", warn_nand, warn, 3)
check("Aufgabe 4e Spalten G1, G2, G3",
      [(nand(g, g), nand(t, v), nand(v, nand(g, g))) for v, t, g in product((0, 1), repeat=3)],
      [(1, 1, 1), (0, 1, 1), (1, 1, 1), (0, 1, 1), (1, 1, 0), (0, 1, 1), (1, 0, 0), (0, 0, 1)])
gleich("Aufgabe 4d Fehler: NAND statt UND am Ausgang",
       lambda v, t, g: nand(v, t | nicht(g)), lambda v, t, g: nicht(warn(v, t, g)), 3)

# Aufgabe 5 (Fehlersuche)
check("Aufgabe 5a falscher Maxterm ist M2", nullen(lambda a, b, c: a | nicht(b) | c, 3), [2])
check("Aufgabe 5a M5", nullen(lambda a, b, c: nicht(a) | b | nicht(c), 3), [5])
check("Aufgabe 5b UND der Minterme", einsen(lambda a, b: (nicht(a) & b) & (a & nicht(b)), 2), [])
check("Aufgabe 5b ODER der Minterme", einsen(lambda a, b: (nicht(a) & b) | (a & nicht(b)), 2), [1, 2])
gleich("Aufgabe 5d NAND + Inverter = UND", lambda a, b: nand(nand(a, b), nand(a, b)), lambda a, b: a & b, 2)

# Aufgabe 6a/b: vier NOR statt vier NAND
for a, b in product((0, 1), repeat=2):
    p = nor(a, b)
    q, r = nor(a, p), nor(p, b)
    check(f"Aufgabe 6a q {a}{b}", q, nicht(a) & b)
    check(f"Aufgabe 6a r {a}{b}", r, a & nicht(b))
    check(f"Aufgabe 6a y {a}{b}", nor(q, r), nicht(a ^ b))
gleich("Aufgabe 6b duale Form von XOR", lambda a, b: (nicht(a) | b) & (a | nicht(b)), lambda a, b: nicht(a ^ b), 2)
gleich("Aufgabe 6b Dualität NAND -> NOR", lambda a, b: nicht(nand(nicht(a), nicht(b))), nor, 2)

# Aufgabe 6c: Treppenhaus mit drei Schaltern
treppe3 = lambda a, b, c: (a + b + c) % 2
check("Aufgabe 6c Einsen", einsen(treppe3, 3), [1, 2, 4, 7])
gleich("Aufgabe 6c XOR-Kette", lambda a, b, c: (a ^ b) ^ c, treppe3, 3)
check("Aufgabe 6c Minterme paarweise Abstand 2",
      {bin(i ^ j).count("1") for i, j in combinations([1, 2, 4, 7], 2)}, {2})
# Jeder Produktterm, der ein Implikant der Paritätsfunktion ist, enthält alle drei Variablen
implikanten = []
for term in product((None, 0, 1), repeat=3):  # None: Variable kommt nicht vor
    abgedeckt = [i for i in range(8) if all(w is None or bits(i, 3)[k] == w for k, w in enumerate(term))]
    if all(treppe3(*bits(i, 3)) for i in abgedeckt):
        implikanten.append(term)
check("Aufgabe 6c nur Minterme als Implikanten", all(None not in t for t in implikanten), True)
genau_eins = lambda a, b, c: int(a + b + c == 1)
check("Aufgabe 6c =1 mit drei Eingängen weicht ab bei",
      [i for i in range(8) if genau_eins(*bits(i, 3)) != treppe3(*bits(i, 3))], [7])

# Folie KNF -> NOR-NOR: Tresor ist nicht selbstdual (Gegenbeispiel d=1, k=s=0)
check("Tresor dual", (tresor(1, 0, 0), 1 & (0 | 0)), (1, 0))
check("Konstante 0 = a ∧ ¬a", [a & nicht(a) for a in (0, 1)], [0, 0])
# Längster Pfad XOR: 5-NAND-Lösung (Inverter, NAND, NAND) und 4-NAND-Lösung (G1, G2, G4) je 3 Gatter
gleich("XOR aus 5 NAND", lambda a, b: nand(nand(a, nand(b, b)), nand(nand(a, a), b)), xor, 2)

# --- Quiz ---------------------------------------------------------------------
y_q1 = lambda a, b: b
check("Quiz 1 Einsen", einsen(y_q1, 2), [1, 3])
gleich("Quiz 1 DNF", lambda a, b: (nicht(a) & b) | (a & b), y_q1, 2)
check("Quiz 1 UND der Minterme", einsen(lambda a, b: (nicht(a) & b) & (a & b), 2), [])
gleich("Quiz 1 KNF", lambda a, b: (a | b) & (nicht(a) | b), y_q1, 2)
gleich("Quiz 1 Minterme der Nullen", lambda a, b: (a & nicht(b)) | (nicht(a) & nicht(b)),
       lambda a, b: nicht(y_q1(a, b)), 2)

y_q3 = lambda a, b, c: nand(nor(a, b), c)
check("Quiz 3 Nullen", nullen(y_q3, 3), [1])
check("Quiz 3 Kreis am ersten Gatter übersehen", nullen(lambda a, b, c: nand(a | b, c), 3), [3, 5, 7])
check("Quiz 3 Kreis am zweiten Gatter übersehen", nullen(lambda a, b, c: nor(a, b) & c, 3),
      [0, 2, 3, 4, 5, 6, 7])
check("Quiz 3 NAND3", nullen(lambda a, b, c: nand(a, b, c), 3), [7])

check("Quiz 4 M3", nullen(lambda a, b, c: a | nicht(b) | nicht(c), 3), [3])
check("Quiz 4 Minterm-Regel ergibt M4", nullen(lambda a, b, c: nicht(a) | b | c, 3), [4])
check("Quiz 4 m3, m4", (einsen(lambda a, b, c: nicht(a) & b & c, 3), einsen(lambda a, b, c: a & nicht(b) & nicht(c), 3)),
      ([3], [4]))
check("Quiz 5 Konstante 1 an ODER bei lauter Nullen", 0 | 1, 1)
check("Quiz 6 Anzahl Maxterme", 2 ** 4 - 13, 3)

if FEHLER:
    print("\n".join(FEHLER))
    sys.exit(1)
print("Termin 4: alle Rechenprüfungen bestanden.")
