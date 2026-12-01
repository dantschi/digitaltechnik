#!/usr/bin/env python3
"""Rechenprüfung zu Termin 3 (Fehlererkennung & Boolesche Algebra).

Aufruf aus dem Repository-Stamm (nur Python-Standardbibliothek):

    python3 code/pruefung/termin03_rechenpruefung.py

Prüft die Zahlenwerte und Gleichungen aus Folien, Übungsblatt und Quiz von Termin 3:
Gray-Code (reflektiert), Zwischenwerte beim Drehgeber, Parität, Hamming-Distanzen,
Hamming-Code (7,4) mit Positionen 1 bis 7 von links, Prüfbits an 1, 2, 4 und gerader
Parität, CRC-Division modulo 2 sowie alle Gleichungen der Schaltalgebra über sämtliche
Belegungen. Bei einer Abweichung endet das Skript mit Rückgabewert 1.
"""

from __future__ import annotations

import sys
from itertools import combinations, product

FEHLER: list[str] = []


def check(name: str, ist, soll) -> None:
    if ist != soll:
        FEHLER.append(f"{name}: ist {ist!r}, soll {soll!r}")


# --- Gray-Code ---------------------------------------------------------------
def gray(k: int) -> int:
    return k ^ (k >> 1)


def gray_zu_dual(g: int, n: int) -> int:
    b, vorher = 0, 0
    for i in range(n - 1, -1, -1):
        bit = ((g >> i) & 1) ^ vorher
        b |= bit << i
        vorher = bit
    return b


def fmt(x: int, n: int) -> str:
    return format(x, f"0{n}b")


check("Gray 3 Bit", [fmt(gray(k), 3) for k in range(8)],
      ["000", "001", "011", "010", "110", "111", "101", "100"])
check("Gray 4 Bit", [fmt(gray(k), 4) for k in range(16)],
      ["0000", "0001", "0011", "0010", "0110", "0111", "0101", "0100",
       "1100", "1101", "1111", "1110", "1010", "1011", "1001", "1000"])
for n in (3, 4):
    for k in range(2 ** n):
        check(f"einschrittig {n} Bit, {k}", bin(gray(k) ^ gray((k + 1) % 2 ** n)).count("1"), 1)
check("Dual 6 -> Gray", fmt(gray(6), 4), "0101")
check("Gray 0101 -> Dual", gray_zu_dual(0b0101, 4), 6)
check("Übung A c", fmt(gray(0b1011), 4), "1110")
check("Übung A d", gray_zu_dual(0b1101, 4), 9)
check("Kurzcheck Gray", (gray_zu_dual(0b0110, 4), fmt(gray(5), 4)), (4, "0111"))
check("Aufgabe 4a", gray_zu_dual(0b1011, 4), 13)
check("Aufgabe 4d", [gray_zu_dual(int(w, 2), 4) for w in ("0110", "0111", "0101", "1101", "1100")],
      [4, 5, 6, 9, 8])
check("Aufgabe 7a", gray_zu_dual(0b0111, 4), 5)
# Zwischenwerte beim Übergang 011 -> 100 bzw. 0111 -> 1000 (echte Teilmengen umgeschalteter Bits)
check("Einstieg Zwischenwerte", sorted(0b011 ^ m for m in range(1, 7)), [0, 1, 2, 5, 6, 7])
check("Aufgabe 4b", sorted(7 ^ m for m in range(1, 15)), [0, 1, 2, 3, 4, 5, 6, 9, 10, 11, 12, 13, 14, 15])


# --- Parität und Hamming-Distanz ---------------------------------------------
def einsen(x: int) -> int:
    return bin(x).count("1")


def dist(a: str, b: str) -> int:
    return sum(x != y for x, y in zip(a, b))


check("Parität A (gerade)", einsen(0x41) % 2, 0)
check("Parität C (gerade)", einsen(0x43) % 2, 1)
check("Übung B c, S", einsen(0x53), 4)
check("Aufgabe 7b", einsen(0b10110110), 5)
check("Quiz Parität", einsen(0b01101101), 5)
check("d(1011,1110)", dist("1011", "1110"), 2)
code = ["00000", "01110", "10101", "11011"]
check("Übung B d", min(dist(a, b) for a, b in combinations(code, 2)), 3)
check("BCD dmin", min(dist(fmt(a, 4), fmt(b, 4)) for a, b in combinations(range(10), 2)), 1)
zwei_aus_fuenf = ["".join("1" if i in c else "0" for i in range(5)) for c in combinations(range(5), 2)]
check("2-aus-5 Anzahl", len(zwei_aus_fuenf), 10)
check("2-aus-5 dmin", min(dist(a, b) for a, b in combinations(zwei_aus_fuenf, 2)), 2)
check("Paritätscode dmin", min(dist(a, b) for a, b in combinations(["000", "011", "101", "110"], 2)), 2)


# --- Hamming-Code (7,4) --------------------------------------------------------
def hamming(d: str) -> str:
    d1, d2, d3, d4 = map(int, d)
    p1, p2, p4 = d1 ^ d2 ^ d4, d1 ^ d3 ^ d4, d2 ^ d3 ^ d4
    return "".join(map(str, (p1, p2, d1, p4, d2, d3, d4)))


def syndrom(w: str) -> int:
    s = 0
    for p in (1, 2, 4):
        if sum(int(w[pos - 1]) for pos in range(1, 8) if pos & p) % 2:
            s += p
    return s


def decodiere(w: str) -> tuple[int, str, str]:
    s = syndrom(w)
    c = list(w)
    if s:
        c[s - 1] = "1" if c[s - 1] == "0" else "0"
    k = "".join(c)
    return s, k, k[2] + k[4] + k[5] + k[6]


alle = [hamming("".join(t)) for t in product("01", repeat=4)]
check("Hamming dmin", min(dist(a, b) for a, b in combinations(alle, 2)), 3)
check("Folie Codieren 1011", hamming("1011"), "0110011")
check("Folie Syndrom", decodiere("0110001"), (6, "0110011", "1011"))
check("Folie Doppelfehler", decodiere("1010011"), (3, "1000011", "0011"))
check("Übung B a", hamming("0110"), "1100110")
check("Übung B b", decodiere("0011101"), (5, "0011001", "1001"))
check("Aufgabe 6a", decodiere("1011010"), (0, "1011010", "1010"))
check("Aufgabe 6b", decodiere("0100100"), (7, "0100101", "0101"))
check("Aufgabe 6c", decodiere("0101101"), (4, "0100101", "0101"))
check("Aufgabe 6d gesendet gültig", syndrom("1001100"), 0)
check("Aufgabe 6d", decodiere("1001111"), (1, "0001111", "0111"))
check("Quiz Syndrom p1,p2", 1 + 2, 3)


# --- CRC -------------------------------------------------------------------------
def crc_rest(bits: str, gen: str) -> str:
    m, g = list(map(int, bits)), list(map(int, gen))
    for i in range(len(bits) - len(gen) + 1):
        if m[i]:
            for j, gb in enumerate(g):
                m[i + j] ^= gb
    return "".join(map(str, m[-(len(gen) - 1):]))


check("Folie CRC Rest", crc_rest("1101000", "1011"), "001")
check("Folie CRC Empfang", crc_rest("1101001", "1011"), "000")
check("Aufgabe 10a", crc_rest("1001000", "1011"), "110")
check("Aufgabe 10b", crc_rest("1001110", "1011"), "000")
check("Aufgabe 10c", crc_rest("1011110", "1011"), "110")


# --- Schaltalgebra über alle Belegungen ----------------------------------------
def nicht(x: int) -> int:
    return 1 - x


GLEICHUNGEN = {
    "Kommutativ UND": (2, lambda a, b: a & b, lambda a, b: b & a),
    "Kommutativ ODER": (2, lambda a, b: a | b, lambda a, b: b | a),
    "Distributiv UND": (3, lambda a, b, c: a & (b | c), lambda a, b, c: (a & b) | (a & c)),
    "Distributiv ODER": (3, lambda a, b, c: a | (b & c), lambda a, b, c: (a | b) & (a | c)),
    "Neutral UND": (1, lambda a: a & 1, lambda a: a),
    "Neutral ODER": (1, lambda a: a | 0, lambda a: a),
    "Komplement UND": (1, lambda a: a & nicht(a), lambda a: 0),
    "Komplement ODER": (1, lambda a: a | nicht(a), lambda a: 1),
    "Idempotenz": (1, lambda a: a & a, lambda a: a | a),
    "Dominanz UND": (1, lambda a: a & 0, lambda a: 0),
    "Dominanz ODER": (1, lambda a: a | 1, lambda a: 1),
    "Absorption UND": (2, lambda a, b: a & (a | b), lambda a, b: a),
    "Absorption ODER": (2, lambda a, b: a | (a & b), lambda a, b: a),
    "doppelte Negation": (1, lambda a: nicht(nicht(a)), lambda a: a),
    "ab + a nicht b": (2, lambda a, b: (a & b) | (a & nicht(b)), lambda a, b: a),
    "De Morgan UND": (2, lambda a, b: nicht(a & b), lambda a, b: nicht(a) | nicht(b)),
    "De Morgan ODER": (2, lambda a, b: nicht(a | b), lambda a, b: nicht(a) & nicht(b)),
    "De Morgan 3": (3, lambda a, b, c: nicht(a & b & c), lambda a, b, c: nicht(a) | nicht(b) | nicht(c)),
    "De Morgan zusammengesetzt": (3, lambda a, b, c: nicht((a & b) | nicht(c)),
                                  lambda a, b, c: (nicht(a) | nicht(b)) & c),
    "Übung C a": (2, lambda a, b: a | (nicht(a) & b), lambda a, b: a | b),
    "Übung C c": (2, lambda a, b: (a | b) & (a | nicht(b)), lambda a, b: a),
    "Übung C d1": (2, lambda a, b: nicht(nicht(a) & b), lambda a, b: a | nicht(b)),
    "Übung C d2": (3, lambda a, b, c: nicht((a | b) & nicht(c)), lambda a, b, c: (nicht(a) & nicht(b)) | c),
    "Aufgabe 7c": (3, lambda a, b, c: nicht((a & b) | c), lambda a, b, c: (nicht(a) | nicht(b)) & nicht(c)),
    "Aufgabe 8a": (2, lambda a, b: (a & nicht(b)) | (a & b) | (nicht(a) & b), lambda a, b: a | b),
    "Aufgabe 8b": (2, lambda a, b: (a | nicht(b)) & (a | b) & (nicht(a) | b), lambda a, b: a & b),
    "Aufgabe 8c": (3, lambda a, b, c: (nicht(a) & nicht(b) & c) | (nicht(a) & b & c) | (a & c),
                   lambda a, b, c: c),
    "Aufgabe 8d": (2, lambda a, b: a | nicht(a | b), lambda a, b: a | nicht(b)),
    "Aufgabe 8e": (2, lambda a, b: a & (nicht(a) | b), lambda a, b: a & b),
    "Aufgabe 9a": (4, lambda t, n, p, k: nicht(t & nicht(n) & (p | k)),
                   lambda t, n, p, k: nicht(t) | n | (nicht(p) & nicht(k))),
    "Quiz De Morgan": (3, lambda a, b, c: nicht(a | (nicht(b) & c)), lambda a, b, c: nicht(a) & (b | nicht(c))),
}
for name, (n, links, rechts) in GLEICHUNGEN.items():
    for belegung in product((0, 1), repeat=n):
        check(f"{name} {belegung}", links(*belegung), rechts(*belegung))

# Gegenbeispiele für falsche Umformungen (müssen verschieden sein)
check("Kurzcheck De Morgan falsch", nicht(1 | 0) != (nicht(1) | nicht(0)), True)
check("Klammerfehler De Morgan", nicht((0 & 1) | nicht(0)) != (nicht(0) | (nicht(1) & 0)), True)
check("Aufgabe 9c Gegenbeispiel", (nicht(0) | 0 | (nicht(1) & nicht(1)),
                                   (nicht(0) & 0 & nicht(1)) | nicht(1)), (1, 0))

if FEHLER:
    print("\n".join(FEHLER))
    sys.exit(1)
print("Termin 3: alle Rechenprüfungen bestanden.")
