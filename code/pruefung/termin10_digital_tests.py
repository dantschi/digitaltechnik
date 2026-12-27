#!/usr/bin/env python3
"""Prüft die Digital-Testfälle aus Übungsblatt 10 (Aufgaben 3 und 6) mit der Kommandozeile von Digital.

Aufruf aus dem Repository-Stamm, mit dem Ordner einer lokalen Digital-Installation
(Version 0.31, enthält Digital.jar):

    python3 code/pruefung/termin10_digital_tests.py /pfad/zu/Digital

Benötigt Java (ab Version 8). Das Skript ist nicht Teil des gemeinsamen Builds, weil
Digital dort nicht installiert ist.

Vorgehen: Das Skript liest die beiden Testfälle aus dem Übungsblatt, baut Referenz-
schaltungen und führt sie mit `java -cp Digital.jar CLI test -circ <datei>` aus.
- Aufgabe 3: Modulo-6-Zähler aus drei Bauteilen „T-FlipFlop“ (T_FF) mit
  T0 = 1 (Bauteil Const), T1 = Q2 quer UND Q0, T2 = Q0 UND (Q1 ODER Q2). Muss bestehen.
  Gegenprobe, die scheitern muss: Binärzähler mit T2 = Q1 UND Q0.
- Aufgabe 6: Schieberegister mit Ladeeingang aus vier Bauteilen „D-FlipFlop“ (D_FF) und
  vier Multiplexern aus Gattern, d = (NICHT L UND a) ODER (L UND b). Muss bestehen.
  Gegenproben, die scheitern müssen: Multiplexereingänge vertauscht (L = 1 schiebt);
  Schieberichtung umgekehrt (Q4 <- s, Qk <- Qk+1).
Alle Verbindungen laufen über Tunnel (gleicher Netzname): An jedem Anschluss beginnt eine
kurze Leitung, an deren Ende ein Tunnel sitzt. Anschlusslagen (Raster 20, wie in
code/pruefung/termin09_digital_tests.py bestimmt): UND, ODER mit zwei Eingängen an (x, y)
und (x, y + 40), Ausgang (x + 60, y + 20); NICHT in breiter Form Eingang (x, y), Ausgang
(x + 60, y); D_FF und T_FF Eingang D bzw. T (x, y), C (x, y + 20), Ausgänge Q (x + 60, y),
~Q (x + 60, y + 20); Ein-, Ausgänge, Konstante und Tunnel am Ort ihres Anschlusses.
"""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape

WURZEL = Path(__file__).resolve().parents[2]
BLATT = WURZEL / "labs" / "lab_10_register_zaehler.qmd"


class Bau:
    """Schaltung aus Bauteilen, deren Anschlüsse über Tunnel verbunden werden."""

    def __init__(self):
        self.el: list[str] = []
        self.dr: list[str] = []
        self.y = 100

    def _element(self, name, x, y, attr=""):
        self.el.append(f"<visualElement><elementName>{name}</elementName><elementAttributes>{attr}"
                       f'</elementAttributes><pos x="{x}" y="{y}"/></visualElement>')

    def _netz(self, x, y, netz, rechts):
        x2 = x + 20 if rechts else x - 20
        self.dr.append(f'<wire><p1 x="{x}" y="{y}"/><p2 x="{x2}" y="{y}"/></wire>')
        self._element("Tunnel", x2, y, f"<entry><string>NetName</string><string>{escape(netz)}</string></entry>")

    def _platz(self):
        self.y += 120
        return 300, self.y

    def eingang(self, label, netz):
        x, y = self._platz()
        self._element("In", x, y, f"<entry><string>Label</string><string>{escape(label)}</string></entry>")
        self._netz(x, y, netz, True)

    def ausgang(self, label, netz):
        x, y = self._platz()
        self._element("Out", x, y, f"<entry><string>Label</string><string>{escape(label)}</string></entry>")
        self._netz(x, y, netz, False)

    def eins(self, netz):
        x, y = self._platz()
        self._element("Const", x, y)
        self._netz(x, y, netz, True)

    def gatter(self, art, a, b, aus):
        x, y = self._platz()
        self._element(art, x, y)
        self._netz(x, y, a, False)
        self._netz(x, y + 40, b, False)
        self._netz(x + 60, y + 20, aus, True)

    def nicht(self, a, aus):
        x, y = self._platz()
        self._element("Not", x, y, "<entry><string>wideShape</string><boolean>true</boolean></entry>")
        self._netz(x, y, a, False)
        self._netz(x + 60, y, aus, True)

    def ff(self, art, ein, c, q, qn=None):
        x, y = self._platz()
        self._element(art, x, y)
        self._netz(x, y, ein, False)
        self._netz(x, y + 20, c, False)
        self._netz(x + 60, y, q, True)
        if qn:
            self._netz(x + 60, y + 20, qn, True)

    def datei(self, test: str) -> str:
        tc = (f"<visualElement><elementName>Testcase</elementName><elementAttributes><entry>"
              f"<string>Testdata</string><testData><dataString>{escape(test)}\n</dataString></testData>"
              f'</entry></elementAttributes><pos x="1200" y="100"/></visualElement>')
        return ('<?xml version="1.0" encoding="utf-8"?>\n<circuit><version>1</version><attributes/>'
                f"<visualElements>{''.join(self.el)}{tc}</visualElements><wires>{''.join(self.dr)}</wires>"
                "<measurementOrdering/></circuit>\n")


def modulo6(test: str, binaer=False) -> str:
    b = Bau()
    b.eingang("C", "c")
    for k in range(3):
        b.ausgang(f"Q{k}", f"q{k}")
    b.eins("eins")
    b.ff("T_FF", "eins", "c", "q0")
    b.ff("T_FF", "t1", "c", "q1")
    b.ff("T_FF", "t2", "c", "q2", "nq2")
    b.gatter("And", "nq2", "q0", "t1")
    if binaer:
        b.gatter("And", "q1", "q0", "t2")
    else:
        b.gatter("Or", "q1", "q2", "q12")
        b.gatter("And", "q0", "q12", "t2")
    return b.datei(test)


def piso(test: str, vertauscht=False, rueckwaerts=False) -> str:
    b = Bau()
    for n in ("C", "L", "s", "P1", "P2", "P3", "P4"):
        b.eingang(n, n.lower())
    for k in range(1, 5):
        b.ausgang(f"Q{k}", f"q{k}")
    b.nicht("l", "nl")
    for k in range(1, 5):
        if rueckwaerts:
            schieben = "s" if k == 4 else f"q{k + 1}"
        else:
            schieben = "s" if k == 1 else f"q{k - 1}"
        laden = f"p{k}"
        if vertauscht:
            schieben, laden = laden, schieben
        b.gatter("And", schieben, "nl", f"x{k}")
        b.gatter("And", laden, "l", f"y{k}")
        b.gatter("Or", f"x{k}", f"y{k}", f"d{k}")
        b.ff("D_FF", f"d{k}", "c", f"q{k}")
    return b.datei(test)


def ausfuehren(jar: Path, inhalt: str, verz: Path, name: str) -> tuple[bool, str]:
    pfad = verz / f"{name}.dig"
    pfad.write_text(inhalt, encoding="utf-8")
    r = subprocess.run(["java", "-cp", str(jar), "CLI", "test", "-circ", str(pfad), "-verbose"],
                       capture_output=True, text=True)
    text = "\n".join(l for l in (r.stdout + r.stderr).splitlines() if not l.startswith("Picked up"))
    return ("passed" in text and "failed" not in text), text


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    jar = Path(sys.argv[1]) / "Digital.jar"
    tests = re.findall(r"```text\n(.*?)\n```", BLATT.read_text(encoding="utf-8"), re.S)
    if len(tests) != 2:
        print("Zwei Testfälle im Übungsblatt erwartet")
        return 1
    t3, t6 = tests
    faelle = [
        ("a3_modulo6", modulo6(t3), True),
        ("a3_gegenprobe_binaerzaehler", modulo6(t3, binaer=True), False),
        ("a6_piso", piso(t6), True),
        ("a6_gegenprobe_multiplexer_vertauscht", piso(t6, vertauscht=True), False),
        ("a6_gegenprobe_schieberichtung", piso(t6, rueckwaerts=True), False),
    ]
    fehler = 0
    with tempfile.TemporaryDirectory() as tmp:
        for name, inhalt, soll in faelle:
            ok, text = ausfuehren(jar, inhalt, Path(tmp), name)
            fehler += ok != soll
            print(f"{'OK' if ok == soll else 'FEHLER'}: {name}: {'bestanden' if ok else 'gescheitert'} "
                  f"(erwartet: {'bestanden' if soll else 'gescheitert'})")
            if ok != soll or "gegenprobe" in name:
                print("  " + text.replace("\n", "\n  "))
    print("Termin 10: alle Digital-Prüfungen wie erwartet." if not fehler else f"{fehler} Abweichung(en).")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
