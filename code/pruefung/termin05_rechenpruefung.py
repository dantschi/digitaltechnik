#!/usr/bin/env python3
"""Rechenprüfung zu Termin 5 (Systematische Vereinfachung).

Aufruf aus dem Repository-Stamm (nur Python-Standardbibliothek):

    python3 code/pruefung/termin05_rechenpruefung.py

Prüft die KV-Diagramme, Primimplikanten, Kernprimimplikanten, minimalen disjunktiven
und konjunktiven Formen, Don't-Cares und Bündelminimierungen aus Folien, Übungsblatt
und Quiz von Termin 5. Feldnummer = Zeilennummer der Wahrheitstabelle: Die Belegung,
als Dualzahl gelesen, ergibt die Nummer; die erste Variable ist das MSB.

Terme werden als Muster geschrieben, eine Stelle je Variable: '1' = Variable im Block
konstant 1, '0' = konstant 0, '-' = wechselt. Beispiel bei a, b, c, d: '-0-0' ist der
Block der vier Ecken. Als UND-Term gelesen ist das b̄ ∧ d̄, als ODER-Term eines
Nullenblocks b ∨ d.

Kostenmaß des Kurses: zuerst die Anzahl der Terme, dann die Gesamtzahl der Variablen.
Minimale Formen werden durch vollständiges Durchprobieren aller Auswahlen von
Primimplikanten bestimmt, gemeinsame Minimierungen (Bündel) durch Durchprobieren aller
Auswahlen von Implikanten der einzelnen Ausgänge mit dem Aufwand (Gatter, Eingänge)
einer zweistufigen Schaltung ohne NICHT-Gatter.
Bei einer Abweichung endet das Skript mit Rückgabewert 1.
"""

from __future__ import annotations

import sys
from itertools import combinations, product

FEHLER: list[str] = []
VARS = "abcd"


def check(name: str, ist, soll) -> None:
    if ist != soll:
        FEHLER.append(f"{name}: ist {ist!r}, soll {soll!r}")


# ---------------------------------------------------------------------------
# Grundlagen
# ---------------------------------------------------------------------------
def bits(i: int, n: int) -> tuple[int, ...]:
    return tuple((i >> (n - 1 - k)) & 1 for k in range(n))


def felder(term: str) -> frozenset[int]:
    n = len(term)
    return frozenset(i for i in range(2 ** n)
                     if all(t == "-" or int(t) == b for t, b in zip(term, bits(i, n))))


def variablen(term: str) -> int:
    return sum(1 for t in term if t != "-")


def alle_terme(n: int) -> list[str]:
    return ["".join(t) for t in product("01-", repeat=n)]


def text(term: str, art: str = "und", namen: str = VARS) -> str:
    """Lesbare Form, Negation als ¬ (nur für Meldungen)."""
    if art == "und":
        lit = [(namen[k] if t == "1" else "¬" + namen[k]) for k, t in enumerate(term) if t != "-"]
        return " ∧ ".join(lit) or "1"
    lit = [(namen[k] if t == "0" else "¬" + namen[k]) for k, t in enumerate(term) if t != "-"]
    return "(" + " ∨ ".join(lit) + ")" if lit else "0"


def block_von(zellen, n: int) -> str | None:
    """Term zu einer Feldmenge oder None, wenn die Felder keinen Block bilden."""
    zellen = frozenset(zellen)
    for t in alle_terme(n):
        if felder(t) == zellen:
            return t
    return None


def kosten(terme) -> tuple[int, int]:
    return (len(terme), sum(variablen(t) for t in terme))


# ---------------------------------------------------------------------------
# Primimplikanten und minimale Formen
# ---------------------------------------------------------------------------
def implikanten(n: int, ziel: frozenset[int], erlaubt: frozenset[int]) -> list[str]:
    return [t for t in alle_terme(n) if felder(t) <= erlaubt and felder(t) & ziel]


def primimplikanten(n: int, ziel, erlaubt) -> set[str]:
    imp = implikanten(n, frozenset(ziel), frozenset(erlaubt))
    return {t for t in imp if not any(felder(t) < felder(u) for u in imp)}


def kernprimimplikanten(primes: set[str], ziel) -> set[str]:
    kern = set()
    for z in ziel:
        enthalten = [t for t in primes if z in felder(t)]
        if len(enthalten) == 1:
            kern.add(enthalten[0])
    return kern


def minimale_formen(n: int, ziel, erlaubt) -> tuple[tuple[int, int], set[frozenset[str]]]:
    """Alle Auswahlen von Primimplikanten mit minimalen Kosten, die ziel überdecken."""
    ziel = frozenset(ziel)
    primes = sorted(primimplikanten(n, ziel, erlaubt))
    for k in range(len(primes) + 1):
        beste, formen = None, set()
        for auswahl in combinations(primes, k):
            abgedeckt = set().union(*(felder(t) for t in auswahl)) if auswahl else set()
            if ziel <= abgedeckt:
                c = kosten(auswahl)
                if beste is None or c < beste:
                    beste, formen = c, {frozenset(auswahl)}
                elif c == beste:
                    formen.add(frozenset(auswahl))
        if beste is not None:
            return beste, formen
    raise AssertionError("keine Überdeckung")


def funktion(n: int, einsen, dcs=()):
    einsen, dcs = frozenset(einsen), frozenset(dcs)
    nullen = frozenset(range(2 ** n)) - einsen - dcs
    return einsen, dcs, nullen


def wert_disjunktiv(terme, i: int) -> int:
    return int(any(i in felder(t) for t in terme))


def wert_konjunktiv(terme, i: int) -> int:
    # Ein ODER-Term eines Nullenblocks ist genau in den Feldern des Blocks 0.
    return int(all(i not in felder(t) for t in terme))


def pruefe_form(name: str, n: int, einsen, dcs, terme, art: str = "dnf") -> dict[int, int]:
    """Form über alle Felder prüfen; liefert die Werte der Don't-Cares."""
    einsen, dcs, nullen = funktion(n, einsen, dcs)
    wert = wert_disjunktiv if art == "dnf" else wert_konjunktiv
    for i in range(2 ** n):
        if i in einsen and wert(terme, i) != 1:
            FEHLER.append(f"{name}: Feld {i} soll 1 sein")
        if i in nullen and wert(terme, i) != 0:
            FEHLER.append(f"{name}: Feld {i} soll 0 sein")
    return {i: wert(terme, i) for i in sorted(dcs)}


def minimal(name: str, n: int, einsen, dcs, erwartet: set[frozenset[str]] | frozenset[str],
            art: str = "dnf", kosten_soll: tuple[int, int] | None = None) -> None:
    """Erwartete minimale Form(en) mit vollständigem Durchprobieren vergleichen."""
    einsen, dcs, nullen = funktion(n, einsen, dcs)
    ziel = einsen if art == "dnf" else nullen
    c, formen = minimale_formen(n, ziel, ziel | dcs)
    if isinstance(erwartet, frozenset):
        erwartet = {erwartet}
    check(f"{name}: minimale Formen", sorted(map(sorted, formen)), sorted(map(sorted, erwartet)))
    if kosten_soll is not None:
        check(f"{name}: Kosten", c, kosten_soll)
    for form in erwartet:
        pruefe_form(name, n, einsen, dcs, form, art)


def F(*terme: str) -> frozenset[str]:
    return frozenset(terme)


# ---------------------------------------------------------------------------
# Bündel: gemeinsame zweistufige Realisierung mehrerer Ausgänge
# ---------------------------------------------------------------------------
def aufwand(auswahl: list[frozenset[str]]) -> tuple[int, int]:
    """(Gatter, Gattereingänge) einer zweistufigen UND-ODER-Schaltung, NICHT-Gatter ohne Kosten."""
    und = {t for terme in auswahl for t in terme if variablen(t) >= 2}
    oder = [terme for terme in auswahl if len(terme) >= 2]
    return (len(und) + len(oder), sum(variablen(t) for t in und) + sum(len(t) for t in oder))


def ueberdeckungen(n: int, einsen, dcs=(), max_terme: int = 4) -> list[frozenset[str]]:
    einsen, dcs, _ = funktion(n, einsen, dcs)
    imp = implikanten(n, einsen, einsen | dcs)
    out = []
    for k in range(1, max_terme + 1):
        for auswahl in combinations(imp, k):
            if einsen <= set().union(*(felder(t) for t in auswahl)):
                out.append(frozenset(auswahl))
    return out


def buendel(n: int, ausgaenge) -> tuple[tuple[int, int], list[tuple[frozenset[str], ...]]]:
    """Minimaler Gesamtaufwand und alle Auswahlen, die ihn erreichen."""
    listen = [ueberdeckungen(n, e) for e in ausgaenge]
    beste, loesungen = None, []
    for kombi in product(*listen):
        a = aufwand(list(kombi))
        if beste is None or a < beste:
            beste, loesungen = a, [kombi]
        elif a == beste:
            loesungen.append(kombi)
    return beste, loesungen


# ===========================================================================
# Folien
# ===========================================================================
# Einstiegsfrage: y1 = m1 ∨ m3 ∨ m5 ∨ m7, y2 = c
y1_einstieg = lambda a, b, c: int((not a and not b and c) or (not a and b and c) or (a and not b and c) or (a and b and c))
check("Einstieg Einsen von y1", [i for i in range(8) if y1_einstieg(*bits(i, 3))], [1, 3, 5, 7])
check("Einstieg y1 = c", all(y1_einstieg(*bits(i, 3)) == bits(i, 3)[2] for i in range(8)), True)
minimal("Einstieg", 3, {1, 3, 5, 7}, (), F("--1"), kosten_soll=(1, 1))

# Zusammenfassen braucht Nachbarn: m1 ∨ m5 = b̄ ∧ c; Zeilen 3 und 4 nicht benachbart
check("Nachbarn m1, m5", block_von({1, 5}, 3), "-01")
check("Nachbarn 3, 4", block_von({3, 4}, 3), None)

# Zwei Variablen: Einsen in 1 und 3 -> b
minimal("KV2", 2, {1, 3}, (), F("-1"), kosten_soll=(1, 1))

# Lage der Feldnummern (Gray-Code an den Kanten)
GRAY2 = [0, 1, 3, 2]
check("KV3 Feldnummern", [[4 * r + c for c in GRAY2] for r in (0, 1)], [[0, 1, 3, 2], [4, 5, 7, 6]])
check("KV4 Feldnummern", [[4 * r + c for c in GRAY2] for r in GRAY2],
      [[0, 1, 3, 2], [4, 5, 7, 6], [12, 13, 15, 14], [8, 9, 11, 10]])
# Nachbarn unterscheiden sich in genau einem Bit (auch über den Rand)
for r in range(4):
    for c in range(4):
        f = 4 * GRAY2[r] + GRAY2[c]
        for g in (4 * GRAY2[r] + GRAY2[(c + 1) % 4], 4 * GRAY2[(r + 1) % 4] + GRAY2[c]):
            check(f"KV4 Nachbarn {f}, {g}", bin(f ^ g).count("1"), 1)
check("KV4 Nachbarn von 0", sorted(i for i in range(16) if bin(i).count("1") == 1), [1, 2, 4, 8])
check("KV3 Nachbarn von 5", sorted(i for i in range(8) if bin(i ^ 5).count("1") == 1), [1, 4, 7])

# Mehrheitsentscheid
MEHRHEIT = {3, 5, 6, 7}
minimal("Mehrheit", 3, MEHRHEIT, (), F("11-", "1-1", "-11"), kosten_soll=(3, 6))

# Viererblöcke
check("Vierer untere Zeile", block_von({4, 5, 6, 7}, 3), "1--")
check("Vierer linke Spalten", block_von({0, 1, 4, 5}, 3), "-0-")
check("Vierer äußere Spalten", block_von({0, 2, 4, 6}, 3), "--0")

# Unzulässige Blöcke und richtige Alternativen
check("Unzulässig 3 Felder", block_von({0, 1, 3}, 3), None)
check("Unzulässig mit 0: Term c deckt 5", felder("--1"), frozenset({1, 3, 5, 7}))
check("Unzulässig 6 Felder", block_von({1, 2, 3, 5, 6, 7}, 3), None)
minimal("Unzulässig links", 3, {0, 1, 3}, (), F("00-", "0-1"), kosten_soll=(2, 4))
minimal("Unzulässig Mitte", 3, {1, 3, 7}, (), F("0-1", "-11"), kosten_soll=(2, 4))
minimal("Unzulässig rechts", 3, {1, 2, 3, 5, 6, 7}, (), F("--1", "-1-"), kosten_soll=(2, 2))
check("Diagonale 1, 4", block_von({1, 4}, 3), None)

# Kurzcheck Abschnitt 1
check("Kurzcheck 2, 6", block_von({2, 6}, 3), "-10")
check("Kurzcheck 0, 2", block_von({0, 2}, 3), "0-0")
check("Kurzcheck 1, 4", block_von({1, 4}, 3), None)

# Vier Variablen: Blöcke über den Rand
check("Ecken", block_von({0, 2, 8, 10}, 4), "-0-0")
check("Erste und letzte Zeile", block_von({1, 3, 9, 11}, 4), "-0-1")
check("Achterblock Mitte", block_von({4, 5, 6, 7, 12, 13, 14, 15}, 4), "-1--")

# Hauptbeispiel Abschnitt 2
BEISPIEL = {0, 2, 4, 5, 8, 10, 13, 15}
e, d, z = funktion(4, BEISPIEL)
check("Beispiel Primimplikanten", primimplikanten(4, e, e), {"-0-0", "11-1", "010-", "0-00", "-101"})
check("Beispiel Kernprimimplikanten", kernprimimplikanten(primimplikanten(4, e, e), e), {"-0-0", "11-1"})
check("Beispiel Felder mit zwei Primimplikanten",
      sorted(i for i in e if sum(i in felder(t) for t in primimplikanten(4, e, e)) == 2), [0, 4, 5, 13])
minimal("Beispiel disjunktiv", 4, BEISPIEL, (), F("010-", "11-1", "-0-0"), kosten_soll=(3, 8))
minimal("Beispiel konjunktiv", 4, BEISPIEL, (), F("-0-1", "011-", "11-0"), art="knf", kosten_soll=(3, 8))
check("Beispiel Nullen", sorted(z), [1, 3, 6, 7, 9, 11, 12, 14])
# Blöcke aus Nullen: fünf Primimplikanten, nur zwei davon Kernprimimplikanten
pz = primimplikanten(4, z, z)
check("Beispiel Primimplikanten der Nullen", pz, {"-0-1", "11-0", "011-", "0-11", "-110"})
check("Beispiel Kernprimimplikanten der Nullen", kernprimimplikanten(pz, z), {"-0-1", "11-0"})
check("Beispiel Nullen nur in einem Primimplikanten",
      {f: [t for t in pz if f in felder(t)] for f in sorted(z) if sum(f in felder(t) for t in pz) == 1},
      {1: ["-0-1"], 9: ["-0-1"], 11: ["-0-1"], 12: ["11-0"]})
check("Beispiel offene Nullen 6 und 7", sorted(z - felder("-0-1") - felder("11-0")), [6, 7])
check("Beispiel DNF-Kosten", (len(e), 4 * len(e)), (8, 32))
check("Beispiel Probe Feld 6", wert_disjunktiv({"010-", "11-1", "-0-0"}, 6), 0)
check("Beispiel Probe Feld 13", wert_disjunktiv({"010-", "11-1", "-0-0"}, 13), 1)
check("Beispiel KNF Probe Feld 7", wert_konjunktiv({"-0-1", "011-", "11-0"}, 7), 0)
check("Beispiel KNF Probe Feld 0", wert_konjunktiv({"-0-1", "011-", "11-0"}, 0), 1)

# Überflüssiger Viererblock
FALLE = {3, 4, 5, 7, 9, 13, 14, 15}
e, d, z = funktion(4, FALLE)
pf = primimplikanten(4, e, e)
check("Falle Primimplikanten", pf, {"010-", "0-11", "111-", "1-01", "-1-1"})
check("Falle Kernprimimplikanten", kernprimimplikanten(pf, e), {"010-", "0-11", "111-", "1-01"})
minimal("Falle", 4, FALLE, (), F("010-", "0-11", "111-", "1-01"), kosten_soll=(4, 12))
check("Falle mit Viererblock", kosten({"-1-1", "010-", "0-11", "111-", "1-01"}), (5, 14))

# Kurzcheck Abschnitt 2: Ecken
check("Kurzcheck Ecken", block_von({0, 2, 8, 10}, 4), "-0-0")

# BCD-Ziffer mindestens 5
PSEUDO = set(range(10, 16))
minimal("BCD ≥ 5 mit X", 4, {5, 6, 7, 8, 9}, PSEUDO, F("1---", "-11-", "-1-1"), kosten_soll=(3, 5))
check("BCD ≥ 5 Kernprimimplikanten",
      kernprimimplikanten(primimplikanten(4, {5, 6, 7, 8, 9}, {5, 6, 7, 8, 9} | PSEUDO), {5, 6, 7, 8, 9}),
      {"1---", "-11-", "-1-1"})
minimal("BCD ≥ 5 ohne X", 4, {5, 6, 7, 8, 9}, (), F("011-", "01-1", "100-"), kosten_soll=(3, 9))
check("BCD ≥ 5 Aufwand mit und ohne X", (aufwand([F("1---", "-11-", "-1-1")]), aufwand([F("011-", "01-1", "100-")])),
      ((3, 7), (4, 12)))
check("BCD ≥ 5 Werte der X", pruefe_form("BCD ≥ 5", 4, {5, 6, 7, 8, 9}, PSEUDO, {"1---", "-11-", "-1-1"}),
      {i: 1 for i in range(10, 16)})

# Bündel: angenommen und knapp angenommen
KNAPP = {3, 5, 6}
minimal("Knapp einzeln", 3, KNAPP, (), F("011", "101", "110"), kosten_soll=(3, 9))
einzeln = [F("11-", "1-1", "-11"), F("011", "101", "110")]
check("Bündel einzeln Aufwand", aufwand(einzeln), (8, 21))
gemeinsam = [F("011", "101", "11-"), F("011", "101", "110")]
check("Bündel gemeinsam Aufwand", aufwand(gemeinsam), (6, 17))
pruefe_form("Bündel gemeinsam y1", 3, MEHRHEIT, (), gemeinsam[0])
pruefe_form("Bündel gemeinsam y2", 3, KNAPP, (), gemeinsam[1])
check("Bündel gemeinsam y1 Kosten", kosten(gemeinsam[0]), (3, 8))
best, loes = buendel(3, [MEHRHEIT, KNAPP])
check("Bündel Minimum", best, (6, 17))
check("Bündel Lösungen", sorted(sorted(l[0]) for l in loes),
      sorted([sorted(F("011", "101", "11-")), sorted(F("011", "110", "1-1")), sorted(F("101", "110", "-11"))]))
check("Bündel dreistufig y1 = y2 ∨ (a ∧ b)",
      [int(i in KNAPP or i in felder("11-")) for i in range(8)], [int(i in MEHRHEIT) for i in range(8)])

# Kurzcheck Abschnitt 3: gerade BCD-Ziffer
GERADE = {0, 2, 4, 6, 8}
minimal("Gerade mit X", 4, GERADE, PSEUDO, F("---0"), kosten_soll=(1, 1))
check("Gerade Werte der X", pruefe_form("Gerade", 4, GERADE, PSEUDO, {"---0"}),
      {10: 1, 11: 0, 12: 1, 13: 0, 14: 1, 15: 0})
minimal("Gerade ohne X", 4, GERADE, (), F("0--0", "-000"), kosten_soll=(2, 5))

# ===========================================================================
# Übungsblatt 5
# ===========================================================================
# Aufgabe 1
minimal("A1a", 3, {0, 1, 4, 5, 7}, (), F("-0-", "1-1"), kosten_soll=(2, 3))
a1b = lambda a, b, c: int((not a and not b and not c) or (not a and b) or (a and not c) or (a and b and c))
check("A1b Einsen", [i for i in range(8) if a1b(*bits(i, 3))], [0, 2, 3, 4, 6, 7])
minimal("A1b", 3, {0, 2, 3, 4, 6, 7}, (), F("--0", "-1-"), kosten_soll=(2, 2))
FLUR = {i for i in range(8) if bin(i).count("1") % 2 == 1}
check("A1c Einsen", sorted(FLUR), [1, 2, 4, 7])
check("A1c keine Nachbarn", [(i, j) for i in FLUR for j in FLUR if bin(i ^ j).count("1") == 1], [])
minimal("A1c", 3, FLUR, (), F("001", "010", "100", "111"), kosten_soll=(4, 12))

# Aufgabe 2
A2 = {0, 2, 3, 7, 8, 10, 11, 12, 14, 15}
e, d, z = funktion(4, A2)
p2 = primimplikanten(4, e, e)
check("A2 Primimplikanten", p2, {"-0-0", "1--0", "--11", "-01-", "1-1-"})
check("A2 Kernprimimplikanten", kernprimimplikanten(p2, e), {"-0-0", "1--0", "--11"})
check("A2 Kern für Feld 0, 12, 7", [[t for t in p2 if f in felder(t)] for f in (0, 12, 7)],
      [["-0-0"], ["1--0"], ["--11"]])
minimal("A2a", 4, A2, (), F("1--0", "-0-0", "--11"), kosten_soll=(3, 6))
check("A2 Nullen", sorted(z), [1, 4, 5, 6, 9, 13])
minimal("A2b", 4, A2, (), F("--01", "01-0"), art="knf", kosten_soll=(2, 5))
for feld, soll in ((6, 0), (11, 1)):
    check(f"A2c Probe {feld} disjunktiv", wert_disjunktiv({"1--0", "-0-0", "--11"}, feld), soll)
    check(f"A2c Probe {feld} konjunktiv", wert_konjunktiv({"--01", "01-0"}, feld), soll)

# Aufgabe 3 a: Würfel, w = 4a + 2b + c, 000 und 111 kommen nicht vor
LED = {1: {"y1"}, 2: {"y2"}, 3: {"y1", "y2"}, 4: {"y2", "y3"}, 5: {"y1", "y2", "y3"}, 6: {"y2", "y3", "y4"}}
WX = {0, 7}
w_einsen = {y: {w for w, an in LED.items() if y in an} for y in ("y1", "y2", "y3", "y4")}
check("A3a Einsen", w_einsen, {"y1": {1, 3, 5}, "y2": {2, 3, 4, 5, 6}, "y3": {4, 5, 6}, "y4": {6}})
check("A3a Augenzahl", {w: len({"y1": 1, "y2": 2, "y3": 2, "y4": 2}.keys() & an) for w, an in LED.items()},
      {1: 1, 2: 1, 3: 2, 4: 2, 5: 3, 6: 3})
check("A3a Anzahl LEDs", {w: sum({"y1": 1, "y2": 2, "y3": 2, "y4": 2}[y] for y in an) for w, an in LED.items()},
      {w: w for w in range(1, 7)})
mit_x = {"y1": F("--1"), "y2": F("1--", "-1-"), "y3": F("1--"), "y4": F("11-")}
for y, form in mit_x.items():
    minimal(f"A3a {y} mit X", 3, w_einsen[y], WX, form)
check("A3a mit X Kosten gesamt", tuple(map(sum, zip(*(kosten(f) for f in mit_x.values())))), (5, 6))
ohne_x = {"y1": {F("0-1", "-01")}, "y2": {F("10-", "01-", "-10"), F("10-", "01-", "1-0")},
          "y3": {F("10-", "1-0")}, "y4": {F("110")}}
for y, formen in ohne_x.items():
    minimal(f"A3a {y} ohne X", 3, w_einsen[y], (), formen)
check("A3a ohne X Kosten gesamt",
      tuple(map(sum, zip(*(kosten(next(iter(f))) for f in ohne_x.values())))), (8, 17))
check("A3a y3 ohne X", kosten(F("10-", "1-0")), (2, 4))
anzeige = {w: {y for y, form in mit_x.items() if wert_disjunktiv(form, w)} for w in (0, 7)}
check("A3a Störung 000 und 111", anzeige, {0: set(), 7: {"y1", "y2", "y3", "y4"}})

# Aufgabe 3 b: Bündel mit gemeinsamem Term a ∧ b̄ ∧ c̄
B1, B2 = {1, 3, 4, 5, 7}, {2, 3, 4, 6, 7}
minimal("A3b y1 einzeln", 3, B1, (), F("--1", "10-"), kosten_soll=(2, 3))
minimal("A3b y2 einzeln", 3, B2, (), F("-1-", "1-0"), kosten_soll=(2, 3))
check("A3b einzeln Aufwand", aufwand([F("--1", "10-"), F("-1-", "1-0")]), (4, 8))
gem = [F("--1", "100"), F("-1-", "100")]
pruefe_form("A3b gemeinsam y1", 3, B1, (), gem[0])
pruefe_form("A3b gemeinsam y2", 3, B2, (), gem[1])
check("A3b gemeinsam Aufwand", aufwand(gem), (3, 7))
best, loes = buendel(3, [B1, B2])
check("A3b Minimum", (best, len(loes)), ((3, 7), 1))
check("A3b gemeinsame Einsen", sorted(B1 & B2), [3, 4, 7])

# Aufgabe 4: Monate mit 31 Tagen
MONAT31 = {1, 3, 5, 7, 8, 10, 12}
MX = {0, 13, 14, 15}
minimal("A4 disjunktiv", 4, MONAT31, MX, F("0--1", "1--0"), kosten_soll=(2, 4))
minimal("A4 konjunktiv", 4, MONAT31, MX, F("0--0", "1--1"), art="knf", kosten_soll=(2, 4))
check("A4 Nullen", sorted(funktion(4, MONAT31, MX)[2]), [2, 4, 6, 9, 11])
check("A4 Werte der X", pruefe_form("A4", 4, MONAT31, MX, {"0--1", "1--0"}), {0: 0, 13: 0, 14: 1, 15: 0})
check("A4 XOR", [bits(i, 4)[0] ^ bits(i, 4)[3] for i in range(16)],
      [wert_disjunktiv({"0--1", "1--0"}, i) for i in range(16)])
minimal("A4 ohne X", 4, MONAT31, (), F("0--1", "10-0", "1-00"), kosten_soll=(3, 8))

# Aufgabe 5: Fehlersuche
check("A5a drei Felder", block_von({4, 5, 7}, 3), None)
check("A5a a deckt Feld 6", felder("1--"), frozenset({4, 5, 6, 7}))
minimal("A5a richtig", 3, {4, 5, 7}, (), F("10-", "1-1"), kosten_soll=(2, 4))
check("A5b Rand", block_von({8, 10}, 4), "10-0")
minimal("A5b Rand", 4, {8, 10}, (), F("10-0"), kosten_soll=(1, 3))
# A5c: nicht jedes X muss in einen Block (Beispiel: Ziffer 0 mit Pseudotetraden als X)
minimal("A5c Ziffer 0", 4, {0}, PSEUDO, F("0000"), kosten_soll=(1, 4))
check("A5c X bleiben 0", pruefe_form("A5c", 4, {0}, PSEUDO, {"0000"}), {i: 0 for i in range(10, 16)})
check("A5c jeder Block mit 0 und Pseudotetrade enthält eine 0",
      all(felder(t) & (set(range(1, 10))) for t in alle_terme(4) if 0 in felder(t) and felder(t) & PSEUDO), True)
check("A5d Nullenblock a = 1, b = 0", (block_von({8, 9, 10, 11}, 4), text("10--", "oder")), ("10--", "(¬a ∨ b)"))
check("A5d Probe", [wert_konjunktiv({"10--"}, i) for i in (8, 11, 0, 12)], [0, 0, 1, 1])

# Aufgabe 6 a: Funktion ohne Kernprimimplikanten
ZYK = {0, 1, 2, 5, 6, 7}
e, d, z = funktion(3, ZYK)
p6 = primimplikanten(3, e, e)
check("A6a Primimplikanten", p6, {"00-", "0-0", "-01", "-10", "1-1", "11-"})
check("A6a Kernprimimplikanten", kernprimimplikanten(p6, e), set())
check("A6a jede 1 in zwei Primimplikanten", {i: sum(i in felder(t) for t in p6) for i in sorted(e)},
      {i: 2 for i in sorted(e)})
check("A6a jeder Viererblock enthält 3 oder 4",
      all(felder(t) & {3, 4} for t in alle_terme(3) if len(felder(t)) == 4), True)
minimal("A6a", 3, ZYK, (), {F("00-", "1-1", "-10"), F("0-0", "11-", "-01")}, kosten_soll=(3, 6))

# Aufgabe 6 b: Tank mit Sensoren u, m, o (u = MSB); gültig: 000, 100, 110, 111
TX = {1, 2, 3, 5}
check("A6b ungültige Zustände", sorted(set(range(8)) - {0, 4, 6, 7}), sorted(TX))
minimal("A6b Pumpe", 3, {0, 4}, TX, F("-0-"), kosten_soll=(1, 1))
minimal("A6b Alarm", 3, {7}, TX, F("--1"), kosten_soll=(1, 1))
check("A6b Sensor m ausgefallen, voll gemeldet als 101", (wert_disjunktiv({"-0-"}, 5), wert_disjunktiv({"--1"}, 5)),
      (1, 1))
# Sicher: Meldet o Wasser (Felder 1, 3, 5, 7), bleibt die Pumpe aus; nur 010 bleibt X
minimal("A6b Pumpe sicher", 3, {0, 4}, {2}, F("-00"), kosten_soll=(1, 2))
check("A6b sicher: Wert von 010", pruefe_form("A6b sicher", 3, {0, 4}, {2}, {"-00"}), {2: 0})
check("A6b sicher bei Ausfall von m", wert_disjunktiv({"-00"}, 5), 0)

# ===========================================================================
# Quiz
# ===========================================================================
check("Quiz 1 Rand oben und unten", block_von({1, 3, 9, 11}, 4), "-0-1")
check("Quiz 1 drei Felder", block_von({0, 1, 3}, 4), None)
check("Quiz 1 Diagonale", block_von({0, 5}, 4), None)
check("Quiz 1 sechs Felder", block_von({0, 1, 3, 4, 5, 7}, 4), None)
check("Quiz 2 Zeilen 01, 11 und Spalten 01, 11", (sorted(4 * r + c for r in (1, 3) for c in (1, 3)),
                                                  block_von({5, 7, 13, 15}, 4)), ([5, 7, 13, 15], "-1-1"))
minimal("Quiz 3 Ziffern 4 bis 7", 4, {4, 5, 6, 7}, PSEUDO, F("-1--"), kosten_soll=(1, 1))
check("Quiz 3 ohne X", minimale_formen(4, {4, 5, 6, 7}, {4, 5, 6, 7})[1], {F("01--")})
check("Quiz 3 a ∨ b deckt 8 und 9", {8, 9} <= felder("1---"), True)
check("Quiz 3 b ∧ ¬c deckt 6 und 7 nicht", felder("-10-") & {6, 7}, frozenset())
Q4 = {0, 1, 3, 7}
pq4 = primimplikanten(3, Q4, Q4)
check("Quiz 4 Primimplikanten", pq4, {"00-", "0-1", "-11"})
check("Quiz 4 Kernprimimplikanten", kernprimimplikanten(pq4, Q4), {"00-", "-11"})
minimal("Quiz 4", 3, Q4, (), F("00-", "-11"), kosten_soll=(2, 4))
check("Quiz 5 Nullenblock 4, 6", (block_von({4, 6}, 3), text("1-0", "oder")), ("1-0", "(¬a ∨ c)"))
check("Quiz 5 Probe", [wert_konjunktiv({"1-0"}, i) for i in range(8)], [1, 1, 1, 1, 0, 1, 0, 1])
Q6Y1, Q6Y2 = felder("11-") | felder("0-1"), felder("11-") | felder("1-1")
check("Quiz 6 Einsen", (sorted(Q6Y1), sorted(Q6Y2)), ([1, 3, 6, 7], [5, 6, 7]))
minimal("Quiz 6 y1", 3, Q6Y1, (), F("11-", "0-1"), kosten_soll=(2, 4))
minimal("Quiz 6 y2", 3, Q6Y2, (), F("11-", "1-1"), kosten_soll=(2, 4))
check("Quiz 6 einzeln", aufwand([F("11-", "0-1")])[0] + aufwand([F("11-", "1-1")])[0], 6)
best6, _ = buendel(3, [Q6Y1, Q6Y2])
check("Quiz 6 Bündel: Gatter", best6[0], 5)
# Folie „Gemeinsam minimiert“: Ersparnis (weiterhin geprüft)
check("Bündel Ersparnis", (aufwand(einzeln), aufwand(gemeinsam)), ((8, 21), (6, 17)))

if FEHLER:
    print("\n".join(FEHLER))
    sys.exit(1)
print("Termin 5: alle Rechenprüfungen bestanden.")
