#!/usr/bin/env python3
"""Rechenprüfung zu Termin 6 (Kombinatorische Schaltungskomponenten I).

Aufruf aus dem Repository-Stamm (nur Python-Standardbibliothek):

    python3 code/pruefung/termin06_rechenpruefung.py

Prüft Halb- und Volladdierer, Ripple-Carry-Addierer, Addier-/Subtrahierwerk,
Komparatoren sowie alle Zahlenwerte aus Folien, Übungsblatt und Quiz von Termin 6
durch vollständiges Durchprobieren der Eingangsbelegungen.

Laufzeiten werden im Stufenmodell des Kurses bestimmt: Jedes Gatter (auch XOR und
Gatter mit drei Eingängen) hat dieselbe Gatterlaufzeit t_G; Leitungen haben keine
Laufzeit. Ein Gatterausgang zum Zeitpunkt t + 1 ergibt sich aus den Gattereingängen
zum Zeitpunkt t (Transportverzögerung, Zeit in Vielfachen von t_G). Die Eingänge
wechseln zum Zeitpunkt 0 aus einem eingeschwungenen Zustand. Die Simulation läuft
bitparallel über alle Paare aus alter und neuer Eingangsbelegung; daraus folgen die
größten Einschwingzeiten, die mit dem längsten Pfad im Gatternetz verglichen werden.
Das WaveDrom-Diagramm der Folien wird gegen dieselbe Simulation geprüft.

Bei einer Abweichung endet das Skript mit Rückgabewert 1.
"""

from __future__ import annotations

import json
import random
import re
import sys
from itertools import combinations, product
from pathlib import Path

FEHLER: list[str] = []
WURZEL = Path(__file__).resolve().parents[2]
FOLIEN = WURZEL / "vorlesungen" / "06_kombinatorische_komponenten_1.qmd"


def check(name: str, ist, soll) -> None:
    if ist != soll:
        FEHLER.append(f"{name}: ist {ist!r}, soll {soll!r}")


def bits(x: int, n: int) -> tuple[int, ...]:
    """Bits von x, MSB zuerst."""
    return tuple((x >> (n - 1 - k)) & 1 for k in range(n))


def zahl(bitfolge) -> int:
    z = 0
    for b in bitfolge:
        z = 2 * z + b
    return z


def b4(x: int) -> str:
    return format(x, "04b")


# ---------------------------------------------------------------------------
# Gatternetze und Simulation im Stufenmodell
# ---------------------------------------------------------------------------
class Netz:
    """Gatternetz: Gatter (Ausgang, Art, Eingänge) in topologischer Reihenfolge."""

    def __init__(self, eingaenge: list[str]):
        self.eingaenge = list(eingaenge)
        self.gatter: list[tuple[str, str, tuple[str, ...]]] = []

    def g(self, aus: str, art: str, *ein: str) -> str:
        self.gatter.append((aus, art, ein))
        return aus

    @staticmethod
    def op(art: str, werte: list[int], voll: int) -> int:
        if art == "UND":
            r = voll
            for w in werte:
                r &= w
            return r
        if art == "ODER":
            r = 0
            for w in werte:
                r |= w
            return r
        if art in ("XOR", "XNOR"):
            r = 0
            for w in werte:
                r ^= w
            return r if art == "XOR" else r ^ voll
        if art == "NICHT":
            return werte[0] ^ voll
        raise ValueError(art)

    def statisch(self, ein: dict[str, int], voll: int = 1) -> dict[str, int]:
        w = dict(ein)
        for aus, art, e in self.gatter:
            w[aus] = self.op(art, [w[x] for x in e], voll)
        return w

    def simuliere(self, alt: dict[str, int], neu: dict[str, int], schritte: int, voll: int = 1):
        """Zustände zu den Zeitpunkten 0 .. schritte (Index = Zeit in t_G) und die alte Ruhelage."""
        ruhe = self.statisch(alt, voll)
        w = dict(ruhe)
        w.update(neu)                       # Zeitpunkt 0: Eingänge neu, Gatter noch alt
        verlauf = [dict(w)]
        for _ in range(schritte):
            n = dict(neu)
            for aus, art, e in self.gatter:
                n[aus] = self.op(art, [w[x] for x in e], voll)
            w = n
            verlauf.append(dict(w))
        return ruhe, verlauf

    def laengster_pfad(self) -> dict[str, dict[str, int]]:
        """Für jedes Netz: größte Gatterzahl von jedem Eingang aus (fehlt = kein Pfad)."""
        lp: dict[str, dict[str, int]] = {e: {e: 0} for e in self.eingaenge}
        for aus, _, e in self.gatter:
            d: dict[str, int] = {}
            for x in e:
                for q, t in lp[x].items():
                    d[q] = max(d.get(q, -1), t + 1)
            lp[aus] = d
        return lp


def va_zwei_ha(netz: Netz, a: str, b: str, c: str, s: str, cout: str, k: str) -> None:
    """Volladdierer aus zwei Halbaddierern und ODER (Folie „Volladdierer aus zwei Halbaddierern“)."""
    netz.g(f"p{k}", "XOR", a, b)
    netz.g(f"g{k}", "UND", a, b)
    netz.g(s, "XOR", f"p{k}", c)
    netz.g(f"t{k}", "UND", f"p{k}", c)
    netz.g(cout, "ODER", f"g{k}", f"t{k}")


def va_zweistufig(netz: Netz, a: str, b: str, c: str, s: str, cout: str, k: str) -> None:
    """Volladdierer mit zweistufigem Übertrag (drei UND, ein ODER) und zwei XOR für s."""
    netz.g(f"x{k}", "XOR", a, b)
    netz.g(s, "XOR", f"x{k}", c)
    netz.g(f"u{k}", "UND", a, b)
    netz.g(f"v{k}", "UND", a, c)
    netz.g(f"w{k}", "UND", b, c)
    netz.g(cout, "ODER", f"u{k}", f"v{k}", f"w{k}")


def rca(n: int, va=va_zwei_ha) -> Netz:
    """n-Bit-Ripple-Carry-Addierer: Stufe i mit a_i, b_i, c_i -> s_i, c_{i+1}."""
    netz = Netz([f"a{i}" for i in range(n)] + [f"b{i}" for i in range(n)] + ["c0"])
    for i in range(n):
        va(netz, f"a{i}", f"b{i}", f"c{i}", f"s{i}", f"c{i + 1}", str(i))
    return netz


def addsub4() -> Netz:
    """Addier-/Subtrahierwerk: b_i über XOR mit M, M auch an c0, V = c4 XOR c3."""
    netz = Netz([f"a{i}" for i in range(4)] + [f"b{i}" for i in range(4)] + ["M"])
    for i in range(4):
        netz.g(f"bx{i}", "XOR", f"b{i}", "M")
    for i in range(4):
        cin = "M" if i == 0 else f"c{i}"
        va_zwei_ha(netz, f"a{i}", f"bx{i}", cin, f"s{i}", f"c{i + 1}", str(i))
    netz.g("V", "XOR", "c4", "c3")
    return netz


def eingabe(n: int, a: int, b: int, c0: int) -> dict[str, int]:
    d = {f"a{i}": (a >> i) & 1 for i in range(n)}
    d.update({f"b{i}": (b >> i) & 1 for i in range(n)})
    d["c0"] = c0
    return d


def summe(w: dict[str, int], n: int) -> int:
    return sum(w[f"s{i}"] << i for i in range(n)) + (w[f"c{n}"] << n)


# ---------------------------------------------------------------------------
# Bitparallele Simulation über alle Übergänge alt -> neu
# ---------------------------------------------------------------------------
def muster(p: int, nbits: int) -> int:
    """Ganzzahl mit Bit k gesetzt genau dann, wenn Bit p von k gesetzt ist (k < 2**nbits)."""
    periode = 1 << (p + 1)
    block = ((1 << (1 << p)) - 1) << (1 << p)
    m, laenge = block, periode
    while laenge < (1 << nbits):
        m |= m << laenge
        laenge *= 2
    return m


def einschwingzeiten(netz: Netz, ausgaenge: list[str], filt=None):
    """Größte Zeit der letzten Änderung je Ausgang über alle Übergänge alt -> neu.

    Übergang k: alte Belegung = obere Hälfte der Bits von k, neue = untere Hälfte.
    filt(eingang) -> (erlaubte alte Werte, erlaubte neue Werte) schränkt Eingänge ein,
    z. B. c0 fest 0. Rückgabe: {Ausgang: (max. Zeit, Beispielübergang)}.
    """
    e = netz.eingaenge
    m = len(e)
    nbits = 2 * m
    voll = (1 << (1 << nbits)) - 1
    alt = {x: muster(m + j, nbits) for j, x in enumerate(e)}
    neu = {x: muster(j, nbits) for j, x in enumerate(e)}
    gueltig = voll
    if filt:
        for x in e:
            erlaubt = filt(x)
            if erlaubt is None:
                continue
            fa, fn = erlaubt
            gueltig &= (alt[x] ^ voll) if fa == 0 else alt[x]
            gueltig &= (neu[x] ^ voll) if fn == 0 else neu[x]
    tiefe = max(max(v.values(), default=0) for v in netz.laengster_pfad().values())
    _, verlauf = netz.simuliere(alt, neu, tiefe + 2, voll)
    ruhe_neu = netz.statisch(neu, voll)
    ergebnis = {}
    for y in ausgaenge:
        check(f"eingeschwungen {y}", (verlauf[-1][y] ^ ruhe_neu[y]) & gueltig, 0)
        tmax, bsp = 0, None
        for t in range(1, len(verlauf)):
            aend = (verlauf[t][y] ^ verlauf[t - 1][y]) & gueltig
            if aend:
                tmax = t
                k = (aend & -aend).bit_length() - 1
                bsp = ({x: (k >> (m + j)) & 1 for j, x in enumerate(e)}, {x: (k >> j) & 1 for j, x in enumerate(e)})
        ergebnis[y] = (tmax, bsp)
    return ergebnis


# ===========================================================================
# Abschnitt 1: Halbaddierer und Volladdierer
# ===========================================================================
HA = {(a, b): (a ^ b, a & b) for a, b in product((0, 1), repeat=2)}   # (s, c)
check("HA-Tabelle", [HA[k] for k in sorted(HA)], [(0, 0), (1, 0), (1, 0), (0, 1)])
check("HA Gleichung", all(a + b == 2 * c + s for (a, b), (s, c) in HA.items()), True)

VA = {}
for a, b, c in product((0, 1), repeat=3):
    VA[(a, b, c)] = ((a + b + c) % 2, (a + b + c) // 2)              # (s, c_out)
check("VA-Tabelle s", [VA[k][0] for k in sorted(VA)], [0, 1, 1, 0, 1, 0, 0, 1])
check("VA-Tabelle c_out", [VA[k][1] for k in sorted(VA)], [0, 0, 0, 1, 0, 1, 1, 1])
check("VA Folie Beispielzeile 1 1 0", VA[(1, 1, 0)], (0, 1))

# VA aus zwei HA und ODER: gleiche Funktion, beide HA-Überträge nie gleichzeitig 1
v = Netz(["a", "b", "c"])
va_zwei_ha(v, "a", "b", "c", "s", "cout", "")
nie_beide = True
for a, b, c in product((0, 1), repeat=3):
    w = v.statisch({"a": a, "b": b, "c": c})
    check(f"VA aus zwei HA {a}{b}{c}", (w["s"], w["cout"]), VA[(a, b, c)])
    nie_beide &= not (w["g"] and w["t"])
check("Überträge der beiden HA nie gleichzeitig 1 (ODER statt XOR genügt)", nie_beide, True)
check("s = a XOR b XOR c_in", all(VA[(a, b, c)][0] == a ^ b ^ c for a, b, c in VA), True)
check("c_out = (a UND b) ODER (c_in UND (a XOR b))",
      all(VA[(a, b, c)][1] == (a & b) | (c & (a ^ b)) for a, b, c in VA), True)
check("c_out = Mehrheit", all(VA[(a, b, c)][1] == (a & b) | (a & c) | (b & c) for a, b, c in VA), True)
# Laufzeiten im Volladdierer (längste Pfade in t_G)
lp = v.laengster_pfad()
check("VA Laufzeiten 2 HA + ODER", {y: lp[y] for y in ("s", "cout")},
      {"s": {"a": 2, "b": 2, "c": 1}, "cout": {"a": 3, "b": 3, "c": 2}})
v2 = Netz(["a", "b", "c"])
va_zweistufig(v2, "a", "b", "c", "s", "cout", "")
check("VA zweistufig gleiche Funktion",
      all((v2.statisch({"a": a, "b": b, "c": c})["s"], v2.statisch({"a": a, "b": b, "c": c})["cout"]) == VA[(a, b, c)]
          for a, b, c in VA), True)
lp2 = v2.laengster_pfad()
check("VA Laufzeiten zweistufig", {y: lp2[y] for y in ("s", "cout")},
      {"s": {"a": 2, "b": 2, "c": 1}, "cout": {"a": 2, "b": 2, "c": 2}})


# ---------------------------------------------------------------------------
# Minimierung (vollständige Suche, wie Termin 5): Muster '1', '0', '-' je Variable
# ---------------------------------------------------------------------------
def felder(term: str) -> frozenset[int]:
    n = len(term)
    return frozenset(i for i in range(2 ** n) if all(t == "-" or int(t) == b for t, b in zip(term, bits(i, n))))


def primimplikanten(n: int, einsen: set[int]) -> set[str]:
    impl = [t for t in ("".join(x) for x in product("01-", repeat=n)) if felder(t) <= einsen]
    return {t for t in impl if not any(u != t and felder(t) < felder(u) for u in impl)}


def kosten(terme) -> tuple[int, int]:
    return (len(terme), sum(sum(1 for z in t if z != "-") for t in terme))


def minimale_formen(n: int, einsen: set[int]):
    prim = sorted(primimplikanten(n, einsen))
    beste, formen = None, []
    for k in range(1, len(prim) + 1):
        for auswahl in combinations(prim, k):
            if set().union(*(felder(t) for t in auswahl)) == einsen:
                kk = kosten(auswahl)
                if beste is None or kk < beste:
                    beste, formen = kk, [frozenset(auswahl)]
                elif kk == beste:
                    formen.append(frozenset(auswahl))
        if beste is not None and k > beste[0]:
            break
    return beste, set(formen)


S_EINSEN = {i for i in range(8) if VA[bits(i, 3)][0]}
C_EINSEN = {i for i in range(8) if VA[bits(i, 3)][1]}
check("A1 s: Einsen", sorted(S_EINSEN), [1, 2, 4, 7])
check("A1 s: keine zwei Einsen benachbart",
      any(len(felder(t)) > 1 for t in primimplikanten(3, S_EINSEN)), False)
check("A1 s: minimale Form = vier Minterme", minimale_formen(3, S_EINSEN),
      ((4, 12), {frozenset({"001", "010", "100", "111"})}))
check("A1 c_out: minimale Form", minimale_formen(3, C_EINSEN), ((3, 6), {frozenset({"11-", "1-1", "-11"})}))
# Gatterzahlen A1 d: zweistufig 3 UND + 1 ODER für c_out und 2 XOR für s; zwei HA + ODER
check("A1 Gatterzahlen", (3 + 1 + 2, 2 + 2 + 1), (6, 5))

# ===========================================================================
# Abschnitt 2: Ripple-Carry-Addierer, Subtraktion, Laufzeit
# ===========================================================================
r4 = rca(4)
for a, b, c0 in product(range(16), range(16), (0, 1)):
    if summe(r4.statisch(eingabe(4, a, b, c0)), 4) != a + b + c0:
        FEHLER.append(f"RCA 4 Bit falsch für {a} + {b} + {c0}")
        break
w = r4.statisch(eingabe(4, 0b0110, 0b0111, 0))
check("Einstiegsfrage 0110 + 0111", (summe(w, 4), b4(summe(w, 4) & 15), w["c4"]), (13, "1101", 0))
check("Folie Beispiel: Überträge c1..c4", [w[f"c{i}"] for i in range(1, 5)], [0, 1, 1, 0])

# Addier-/Subtrahierwerk: M = 0 addiert, M = 1 rechnet a + NOT b + 1
asu = addsub4()
for a, b, m in product(range(16), range(16), (0, 1)):
    ein = {f"a{i}": (a >> i) & 1 for i in range(4)} | {f"b{i}": (b >> i) & 1 for i in range(4)} | {"M": m}
    w = asu.statisch(ein)
    s = sum(w[f"s{i}"] << i for i in range(4))
    sa = a - 16 * (a >> 3)
    sb = b - 16 * (b >> 3)
    exakt = sa + sb if m == 0 else sa - sb
    soll_s = (a + b) % 16 if m == 0 else (a - b) % 16
    soll_c = int(a + b > 15) if m == 0 else int(a >= b)
    soll_v = int(not -8 <= exakt <= 7)
    if (s, w["c4"], w["V"]) != (soll_s, soll_c, soll_v):
        FEHLER.append(f"Addier-/Subtrahierwerk falsch für a={a}, b={b}, M={m}")
        break


def rechne(a: int, b: int, m: int) -> tuple[str, int, int]:
    ein = {f"a{i}": (a >> i) & 1 for i in range(4)} | {f"b{i}": (b >> i) & 1 for i in range(4)} | {"M": m}
    w = asu.statisch(ein)
    return b4(sum(w[f"s{i}"] << i for i in range(4))), w["c4"], w["V"]


# Übungsblatt A4 (von Hand): Ergebnis, C, V
check("A4 (i) 0101 - 0011", rechne(0b0101, 0b0011, 1), ("0010", 1, 0))
check("A4 (ii) 0011 - 0101", rechne(0b0011, 0b0101, 1), ("1110", 0, 0))
check("A4 (iii) 0110 + 0011", rechne(0b0110, 0b0011, 0), ("1001", 0, 1))
check("A4 (iii) c3 und c4", (lambda w: (w["c3"], w["c4"]))(rca(4).statisch(eingabe(4, 6, 3, 0))), (1, 0))
check("A4 (ii) Zweierkomplement 1110 = -2", 0b1110 - 16, 3 - 5)
check("A4 (iv) 1000 - 0001", rechne(0b1000, 0b0001, 1), ("0111", 1, 1))


def ueberträge(a: int, b: int, m: int) -> list[int]:
    ein = {f"a{i}": (a >> i) & 1 for i in range(4)} | {f"b{i}": (b >> i) & 1 for i in range(4)} | {"M": m}
    w = asu.statisch(ein)
    return [w[f"c{i}"] for i in range(1, 5)]


check("A4 Überträge c1..c4", [ueberträge(0b0101, 0b0011, 1), ueberträge(0b0011, 0b0101, 1),
                              ueberträge(0b0110, 0b0011, 0), ueberträge(0b1000, 0b0001, 1)],
      [[1, 0, 1, 1], [1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 0, 1]])
check("A4 b) A - B + 16 (5 Bit): oberstes Bit = C", all(
    ((a - b + 16) >> 4, format((a - b + 16) & 15, "04b")) == (rechne(a, b, 1)[1], rechne(a, b, 1)[0])
    for a in range(16) for b in range(16)), True)

# Laufzeit: längster Pfad und tatsächliche größte Einschwingzeit
for n in range(1, 5):
    netz = rca(n)
    lp = netz.laengster_pfad()
    check(f"RCA {n} Bit: längster Pfad zu c{n}", max(lp[f"c{n}"].values()), 2 * n + 1)
    check(f"RCA {n} Bit: längster Pfad zu s{n - 1}", max(lp[f"s{n - 1}"].values()), 2 * n)
    ez = einschwingzeiten(netz, [f"c{n}", f"s{n - 1}"])
    check(f"RCA {n} Bit: größte Einschwingzeit c{n}", ez[f"c{n}"][0], 2 * n + 1)
    check(f"RCA {n} Bit: größte Einschwingzeit s{n - 1}", ez[f"s{n - 1}"][0], 2 * n)
    ez0 = einschwingzeiten(netz, [f"c{n}"], filt=lambda x: (0, 0) if x == "c0" else None)
    check(f"RCA {n} Bit mit c0 = 0 fest: größte Einschwingzeit c{n}", ez0[f"c{n}"][0], 2 * n)
    netz2 = rca(n, va_zweistufig)
    check(f"RCA {n} Bit zweistufiger VA: längster Pfad zu c{n}", max(netz2.laengster_pfad()[f"c{n}"].values()), 2 * n)
check("Formel (2n+1) t_G: 4, 8, 16, 64 Bit", [2 * n + 1 for n in (4, 8, 16, 64)], [9, 17, 33, 129])

# Folie „Ungünstigster Fall“: a = 1110, b 0000 -> 0001, c0 = 1: alle Summenbits kippen
_, verl = r4.simuliere(eingabe(4, 0b1110, 0b0000, 1), eingabe(4, 0b1110, 0b0001, 1), 12)


def letzte_aenderung(verlauf, y, start=0):
    t_last = None
    for t in range(1, len(verlauf)):
        if verlauf[t][y] != verlauf[t - 1][y]:
            t_last = t
    if t_last is None and start != verlauf[0][y]:
        t_last = 0
    return t_last


check("Ungünstigster Fall: Änderungszeiten s0..s3, c4",
      [letzte_aenderung(verl, y) for y in ("s0", "s1", "s2", "s3", "c4")], [2, 4, 6, 8, 9])
check("Ungünstigster Fall: Ergebnis", (summe(r4.statisch(eingabe(4, 0b1110, 0, 1)), 4),
                                      summe(verl[-1], 4)), (0b01111, 0b10000))


# Zeitverlauf (Folie WaveDrom): 0000 + 0000 -> 0101 + 0011, c0 = 0
def zeitverlauf(alt: tuple[int, int], neu: tuple[int, int], schritte: int):
    ruhe, verlauf = r4.simuliere(eingabe(4, *alt, 0), eingabe(4, *neu, 0), schritte)
    return [ruhe] + verlauf                # Spalte k = Intervall [k-1, k) in t_G


def aenderungen(spalten, y):
    return [(k - 1, spalten[k][y]) for k in range(1, len(spalten)) if spalten[k][y] != spalten[k - 1][y]]


SP = zeitverlauf((0, 0), (0b0101, 0b0011), 8)    # 10 Spalten: t = -1 .. 8
check("Zeitverlauf c1, c2, c3", [aenderungen(SP, f"c{i}") for i in (1, 2, 3)], [[(2, 1)], [(4, 1)], [(6, 1)]])
check("Zeitverlauf s0..s3", [aenderungen(SP, f"s{i}") for i in range(4)],
      [[], [(2, 1), (3, 0)], [(2, 1), (5, 0)], [(7, 1)]])
check("Zeitverlauf Zwischenwerte s", [b4(summe(SP[k], 4) & 15) for k in range(len(SP))],
      ["0000", "0000", "0000", "0110", "0100", "0100", "0000", "0000", "1000", "1000"])
check("Zeitverlauf 0101 + 0011", 0b0101 + 0b0011, 0b1000)


def wave_bit(spalten, y) -> str:
    out, vorher = "", None
    for sp in spalten:
        z = str(sp[y])
        out += "." if z == vorher else z
        vorher = z
    return out


def wave_bus(spalten, werte) -> tuple[str, list[str]]:
    out, daten, vorher = "", [], None
    for sp in spalten:
        z = werte(sp)
        if z == vorher:
            out += "."
        else:
            out += "="
            daten.append(z)
        vorher = z
    return out, daten


def wavedrom_soll(spalten) -> dict:
    a_w, a_d = wave_bus(spalten, lambda sp: "".join(str(sp[f"a{i}"]) for i in (3, 2, 1, 0)))
    b_w, b_d = wave_bus(spalten, lambda sp: "".join(str(sp[f"b{i}"]) for i in (3, 2, 1, 0)))
    s_w, s_d = wave_bus(spalten, lambda sp: "".join(str(sp[f"s{i}"]) for i in (3, 2, 1, 0)))
    zeilen = {"a": (a_w, a_d), "b": (b_w, b_d), "s": (s_w, s_d)}
    for y in ("c1", "c2", "c3", "s1", "s2", "s3"):
        zeilen[y] = (wave_bit(spalten, y), None)
    return zeilen


def wavedrom_folie() -> dict | None:
    if not FOLIEN.exists():
        FEHLER.append(f"Foliendatei fehlt: {FOLIEN.relative_to(WURZEL)}")
        return None
    m = re.search(r"```\{\.wavedrom[^}]*\}\n(.*?)\n```", FOLIEN.read_text(encoding="utf-8"), re.S)
    if not m:
        FEHLER.append("WaveDrom-Block in den Folien nicht gefunden")
        return None
    daten = json.loads(m.group(1))
    zeilen = {}
    for sig in daten["signal"]:
        if not sig:
            continue
        name = sig["name"].replace("₀", "0").replace("₁", "1").replace("₂", "2").replace("₃", "3")
        name = name.split(" ")[0]
        if "…" in name:                    # Busname wie a₃…a₀
            name = name[0]
        zeilen[name] = (sig["wave"], sig.get("data"))
    return zeilen


wd_soll = wavedrom_soll(SP)
wd_ist = wavedrom_folie()
if wd_ist is not None:
    check("WaveDrom-Zeilen", sorted(wd_ist), sorted(wd_soll))
    for y in wd_soll:
        if y in wd_ist:
            check(f"WaveDrom {y}", wd_ist[y], wd_soll[y])

# Kurzcheck Laufzeit: 8 Bit, 0000 0001 + 0000 0001 aus 0 + 0 ist nach 3 t_G fertig
r8 = rca(8)
_, v8 = r8.simuliere(eingabe(8, 0, 0, 0), eingabe(8, 1, 1, 0), 20)
check("Kurzcheck 8 Bit 1 + 1: fertig nach", max((letzte_aenderung(v8, f"s{i}") or 0) for i in range(8)), 3)
check("Kurzcheck 8 Bit 1 + 1: Ergebnis", summe(v8[-1], 8), 2)
check("Kurzcheck 8 Bit: c8 spätestens", max(r8.laengster_pfad()["c8"].values()), 17)

# Vertiefung Carry-Lookahead: eingesetzte Gleichungen stimmen mit der Kette überein
ok = True
for a, b, c0 in product(range(16), range(16), (0, 1)):
    g = [(a >> i) & (b >> i) & 1 for i in range(4)]
    p_ = [((a >> i) ^ (b >> i)) & 1 for i in range(4)]
    w = r4.statisch(eingabe(4, a, b, c0))
    c2 = g[1] | (p_[1] & g[0]) | (p_[1] & p_[0] & c0)
    c4 = (g[3] | (p_[3] & g[2]) | (p_[3] & p_[2] & g[1]) | (p_[3] & p_[2] & p_[1] & g[0])
          | (p_[3] & p_[2] & p_[1] & p_[0] & c0))
    ok &= (c2, c4) == (w["c2"], w["c4"])
check("Carry-Lookahead c2 und c4", ok, True)

# Übung B d): ODER durch XOR ersetzt -> gleiche Funktion; UND durch ODER ersetzt -> Fehler
vx = Netz(["a", "b", "c"])
vx.g("p", "XOR", "a", "b"); vx.g("g", "UND", "a", "b"); vx.g("s", "XOR", "p", "c")
vx.g("t", "UND", "p", "c"); vx.g("cout", "XOR", "g", "t")
check("Übung B d) XOR statt ODER unauffällig",
      all(vx.statisch({"a": a, "b": b, "c": c})["cout"] == VA[(a, b, c)][1] for a, b, c in VA), True)
vo = Netz(["a", "b", "c"])
vo.g("p", "XOR", "a", "b"); vo.g("g", "ODER", "a", "b"); vo.g("s", "XOR", "p", "c")
vo.g("t", "UND", "p", "c"); vo.g("cout", "ODER", "g", "t")
check("Übung B d) ODER statt UND fällt auf",
      any(vo.statisch({"a": a, "b": b, "c": c})["cout"] != VA[(a, b, c)][1] for a, b, c in VA), True)

# Übungsblatt A5 b: 0000 + 0000 -> 1011 + 0101, c0 = 0
SP5 = zeitverlauf((0, 0), (0b1011, 0b0101), 10)
check("A5b Änderungen c1..c4", [aenderungen(SP5, f"c{i}") for i in range(1, 5)],
      [[(2, 1)], [(4, 1)], [(6, 1)], [(8, 1)]])
check("A5b Änderungen s0..s3", [aenderungen(SP5, f"s{i}") for i in range(4)],
      [[], [(2, 1), (3, 0)], [(2, 1), (5, 0)], [(2, 1), (7, 0)]])
check("A5b Zwischenwerte (c4, s)", [(SP5[k]["c4"], b4(summe(SP5[k], 4) & 15)) for k in (3, 4, 6, 8, 9)],
      [(0, "1110"), (0, "1100"), (0, "1000"), (0, "0000"), (1, "0000")])
check("A5b Endwert", 0b1011 + 0b0101, 0b10000)
# A5 a: 8 Bit
check("A5a 8 Bit zwei HA: c8, s7", (max(rca(8).laengster_pfad()["c8"].values()),
                                     max(rca(8).laengster_pfad()["s7"].values())), (17, 16))
check("A5a 8 Bit zweistufig: c8, s7", (max(rca(8, va_zweistufig).laengster_pfad()["c8"].values()),
                                        max(rca(8, va_zweistufig).laengster_pfad()["s7"].values())), (16, 15))
check("A5a 16 Bit zwei HA: c16", max(rca(16).laengster_pfad()["c16"].values()), 33)

# A5 c: Addier- und Subtrahierwerk (XOR vor jedem b-Eingang, M an c0, V = c4 XOR c3):
# längster Pfad und größte Einschwingzeit über alle 2^9 x 2^9 Eingangswechsel
lp_as = asu.laengster_pfad()
check("A5c Addier-/Subtrahierwerk: längste Pfade c4, s3, V",
      (max(lp_as["c4"].values()), max(lp_as["s3"].values()), max(lp_as["V"].values())), (10, 9, 11))
check("A5c längster Pfad zu c4 beginnt bei b0 oder M",
      sorted(x for x, v in lp_as["c4"].items() if v == 10), ["M", "b0"])
ez_as = einschwingzeiten(asu, ["c4", "s3", "V"])
check("A5c größte Einschwingzeit c4, s3, V", (ez_as["c4"][0], ez_as["s3"][0], ez_as["V"][0]), (10, 9, 11))
# Beispiel der Lösung: M = 1, a = 1110, b 1111 -> 1110 (b0 fällt): alle Überträge kippen
_, verl_as = asu.simuliere({**{f"a{i}": (0b1110 >> i) & 1 for i in range(4)},
                            **{f"b{i}": (0b1111 >> i) & 1 for i in range(4)}, "M": 1},
                           {**{f"a{i}": (0b1110 >> i) & 1 for i in range(4)},
                            **{f"b{i}": (0b1110 >> i) & 1 for i in range(4)}, "M": 1}, 14)
check("A5c Beispiel: letzte Änderung c4, s3, V",
      tuple(max(t for t in range(1, len(verl_as)) if verl_as[t][y] != verl_as[t - 1][y]) for y in ("c4", "s3", "V")),
      (10, 9, 11))

# Einstiegsfrage 0110 + 0111 aus 0000 + 0000: Einschwingen
SPE = zeitverlauf((0, 0), (0b0110, 0b0111), 9)
check("Einstiegsfrage: Ergebnis stabil ab", max(max((t for t, _ in aenderungen(SPE, y)), default=0)
                                                 for y in ("s0", "s1", "s2", "s3", "c4")), 3)

# ===========================================================================
# Abschnitt 3: Komparatoren
# ===========================================================================
def vergleich(a: int, b: int) -> tuple[int, int, int]:
    return int(a > b), int(a == b), int(a < b)


# 1-Bit-Komparator
for a, b in product((0, 1), repeat=2):
    check(f"1-Bit-Komparator {a}{b}", (a & (1 - b), 1 - (a ^ b), (1 - a) & b), vergleich(a, b))
    check(f"genau ein Ausgang 1 bei {a}{b}", sum(vergleich(a, b)), 1)

# Gleichheit: n XNOR + UND; die XOR-Kette (Parität) ist kein Gleichheitstest
for n in (2, 4):
    ok = all(int(all(not (x ^ y) for x, y in zip(bits(a, n), bits(b, n)))) == int(a == b)
             for a in range(2 ** n) for b in range(2 ** n))
    check(f"Gleichheit {n} Bit mit XNOR und UND", ok, True)
gegen = [(a, b) for a in range(16) for b in range(16)
         if (sum(bits(a, 4)) + sum(bits(b, 4))) % 2 == 0 and a != b]
check("XOR-Kette über a und b meldet Gleichheit für 0011, 0000", (0b0011, 0b0000) in gegen, True)
check("Kurzcheck: XOR-Kette versagt bei zwei Unterschieden", all(
    bin(a ^ b).count("1") % 2 == 0 for a, b in gegen), True)


def g_struktur(a: int, b: int, n: int) -> tuple[int, int, int]:
    """G, E, L aus der ersten ungleichen Stelle von oben (rekursiv)."""
    g, e, l = 0, 1, 0
    for ai, bi in zip(bits(a, n), bits(b, n)):
        gi, ei, li = ai & (1 - bi), 1 - (ai ^ bi), (1 - ai) & bi
        g, l = g | (e & gi), l | (e & li)
        e = e & ei
    return g, e, l


for n in (2, 3, 4):
    check(f"G = G_hoch ODER (E_hoch UND G_rest), {n} Bit",
          all(g_struktur(a, b, n) == vergleich(a, b) for a in range(2 ** n) for b in range(2 ** n)), True)
def g4_formel(a: int, b: int) -> int:
    A, B = bits(a, 4), bits(b, 4)          # Index 0 = a3
    G = [A[k] & (1 - B[k]) for k in range(4)]
    E = [1 - (A[k] ^ B[k]) for k in range(4)]
    return G[0] | (E[0] & G[1]) | (E[0] & E[1] & G[2]) | (E[0] & E[1] & E[2] & G[3])


check("Folie 4-Bit-Formel für G", all(g4_formel(a, b) == int(a > b) for a in range(16) for b in range(16)), True)
check("Folie Dezimal: 4721 > 4712 (erste ungleiche Stelle Zehner)", (4721 > 4712, "4721"[2], "4712"[2]), (True, "2", "1"))
check("Quiz: 1000 > 0111 trotz weniger Einsen", (vergleich(0b1000, 0b0111), sum(bits(8, 4)), sum(bits(7, 4))),
      ((1, 0, 0), 1, 3))


def kaskade(hoch: tuple[int, int, int], tief: tuple[int, int, int]) -> tuple[int, int, int]:
    gh, eh, lh = hoch
    gl, el, ll = tief
    return gh | (eh & gl), eh & el, lh | (eh & ll)


ok = True
for a, b in product(range(256), range(256)):
    tief = kaskade(vergleich(a & 15, b & 15), (0, 1, 0))
    if kaskade(vergleich(a >> 4, b >> 4), tief) != vergleich(a, b):
        ok = False
        break
check("Kaskade 2 x 4 Bit (Kaskadeneingänge 0, 1, 0)", ok, True)
check("Kaskadeneingänge 0, 1, 0 neutral", all(kaskade(vergleich(a, b), (0, 1, 0)) == vergleich(a, b)
                                              for a in range(16) for b in range(16)), True)
# A6 a: 12 Bit aus drei 4-Bit-Blöcken (Stichprobe und alle Kombinationen der Blockvergleiche)
rnd = random.Random(6)
ok = True
for _ in range(20000):
    a, b = rnd.randrange(4096), rnd.randrange(4096)
    r = (0, 1, 0)
    for k in (0, 1, 2):
        r = kaskade(vergleich((a >> 4 * k) & 15, (b >> 4 * k) & 15), r)
    ok &= r == vergleich(a, b)
check("A6a 12 Bit über drei Blöcke", ok, True)
ok = True
for t2, t1, t0 in product([(1, 0, 0), (0, 1, 0), (0, 0, 1)], repeat=3):
    g2, e2, _ = t2
    g1, e1, _ = t1
    g0, e0, _ = t0
    r = kaskade(t2, kaskade(t1, kaskade(t0, (0, 1, 0))))
    ok &= r[0] == g2 | (e2 & g1) | (e2 & e1 & g0) and r[1] == e2 & e1 & e0
check("A6a Gleichungen G = G2 ∨ (E2 ∧ G1) ∨ (E2 ∧ E1 ∧ G0), E = E2 ∧ E1 ∧ E0", ok, True)

# Übungsblatt A3: 2-Bit-Komparator, Variablen a1, a0, b1, b0 (a1 = MSB der Feldnummer)
G2 = {i for i in range(16) if (i >> 2) > (i & 3)}
E2 = {i for i in range(16) if (i >> 2) == (i & 3)}
L2 = {i for i in range(16) if (i >> 2) < (i & 3)}
check("A3 Anzahl Einsen G, E, L", (len(G2), len(E2), len(L2)), (6, 4, 6))
check("A3 G minimal", minimale_formen(4, G2), ((3, 8), {frozenset({"1-0-", "-100", "11-0"})}))
check("A3 L minimal", minimale_formen(4, L2), ((3, 8), {frozenset({"0-1-", "00-1", "-011"})}))
check("A3 E: vier einzelne Felder", minimale_formen(4, E2), ((4, 16), {frozenset({"0000", "0101", "1010", "1111"})}))
check("A3 L = NICHT (G ODER E)", L2, set(range(16)) - G2 - E2)
check("A3 strukturiert G", all(int(i in G2) == g_struktur(i >> 2, i & 3, 2)[0] for i in range(16)), True)
check("A3 Gatterzahl E: zweistufig vs. strukturiert", (4 + 1, 2 + 1), (5, 3))

# A6 b: Vergleich mit Konstanten (4 Bit vorzeichenlos w3..w0)
check("A6b w >= 12", minimale_formen(4, {i for i in range(16) if i >= 12}), ((1, 2), {frozenset({"11--"})}))
check("A6b w >= 10", minimale_formen(4, {i for i in range(16) if i >= 10}),
      ((2, 4), {frozenset({"11--", "1-1-"})}))
check("A6b w >= 10 = w3 ∧ (w2 ∨ w1)", all(int(i >= 10) == bits(i, 4)[0] & (bits(i, 4)[1] | bits(i, 4)[2])
                                          for i in range(16)), True)

check("A6b Gatterzahl allgemeiner Komparator (G_i, E_i, Terme, ODER, E, G ∨ E)", 4 + 4 + 3 + 1 + 1 + 1, 14)
check("A6b 4-Bit-Komparator mit B = 12 bzw. 10 und G ∨ E", [all(int(w >= k) == (g4_formel(w, k) | int(w == k))
                                                              for w in range(16)) for k in (12, 10)], [True, True])

# A6 c und Folie „Vergleich durch Subtraktion“ (vorzeichenlos): C = 1 <=> A >= B, s = 0 <=> A = B
ok = True
for a, b in product(range(16), repeat=2):
    s, c, _ = rechne(a, b, 1)
    ok &= c == int(a >= b) and (s == "0000") == (a == b)
check("Vergleich durch Subtraktion", ok, True)
check("A > B aus C und NOR der s_i: C UND NICHT (alle s = 0)", all(
    int(a > b) == (rechne(a, b, 1)[1] & int(rechne(a, b, 1)[0] != "0000")) for a in range(16) for b in range(16)), True)
check("Folie Subtraktion: 0110 - 0011", rechne(0b0110, 0b0011, 1), ("0011", 1, 0))
check("Folie Subtraktion: 0011 - 0110", rechne(0b0011, 0b0110, 1), ("1101", 0, 0))

# ===========================================================================
# Quiz
# ===========================================================================
check("Quiz 1 s = c_out = 1 nur bei 1, 1, 1", [k for k, v in VA.items() if v == (1, 1)], [(1, 1, 1)])
check("Quiz 1 Distraktoren (s, c_out)", [VA[(1, 1, 0)], VA[(1, 0, 1)], VA[(0, 0, 1)]], [(0, 1), (0, 1), (1, 0)])
check("Quiz 2 8 -> 16 Bit", (2 * 8 + 1, 2 * 16 + 1), (17, 33))
check("Quiz 3 Kaskade oben gleich, unten kleiner", kaskade((0, 1, 0), (0, 0, 1)), (0, 0, 1))
check("Quiz 3 Beispiel 0101 0010 < 0101 0110", (vergleich(0x52, 0x56), kaskade(vergleich(5, 5), kaskade(vergleich(2, 6), (0, 1, 0)))),
      ((0, 0, 1), (0, 0, 1)))
check("Quiz 4 Gleichheit: 4 XNOR + UND richtig, 4 XOR + UND falsch",
      (all(int(a == b) == int(all(not (x ^ y) for x, y in zip(bits(a, 4), bits(b, 4))))
           for a in range(16) for b in range(16)),
       any(int(a == b) != int(all(x ^ y for x, y in zip(bits(a, 4), bits(b, 4))))
           for a in range(16) for b in range(16))), (True, True))
check("Quiz 5 a - b = a + NOT b + 1 (4 Bit)", all((a + (15 - b) + 1) % 16 == (a - b) % 16
                                                  for a in range(16) for b in range(16)), True)
check("Quiz 6 0101 - 0011: C = 1", rechne(0b0101, 0b0011, 1)[1], 1)

if FEHLER:
    print("\n".join(FEHLER))
    sys.exit(1)
print("Termin 6: alle Rechenprüfungen bestanden.")
