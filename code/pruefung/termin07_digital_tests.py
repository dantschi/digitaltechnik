#!/usr/bin/env python3
"""Prüft die Digital-Testfälle aus Übungsblatt 7, Aufgabe 6, mit der Kommandozeile von Digital.

Aufruf aus dem Repository-Stamm, mit dem Ordner einer lokalen Digital-Installation
(Version 0.31, enthält Digital.jar):

    python3 code/pruefung/termin07_digital_tests.py /pfad/zu/Digital

Benötigt Java (ab Version 8). Das Skript ist nicht Teil des gemeinsamen Builds, weil
Digital dort nicht installiert ist.

Vorgehen: Das Skript erzeugt in einem temporären Verzeichnis die Musterlösungen der
Aufgabe 6 als Digital-Schaltungen (.dig) mit den Bauteilen Multiplexer, Splitter,
Konstante, NICHT und ODER, fügt die beiden Testfälle aus dem Übungsblatt unverändert ein
und lässt sie mit `java -cp Digital.jar CLI test -circ <datei>` ausführen; sie müssen
bestehen. Gegenproben, die scheitern müssen:
- a) mit vertauschten Eingängen am Splitter (a an Bit 0),
- a) mit der Voreinstellung des Splitters statt Ausgangsaufteilung 2,
- b) mit einem falsch gewählten Dateneingang (d1 = x1 ODER NICHT x0 statt x1 ODER x0).
Die Anschlusslagen (Raster 20) sind aus den Beispielschaltungen von Digital 0.31
abgeleitet: Gatter mit zwei Eingängen an (x, y) und (x, y + 40), Ausgang (x + 60, y + 20);
NICHT in breiter Form Eingang (x, y), Ausgang (x + 60, y); Multiplexer mit zwei
Auswahlbits Eingänge (x, y + 20 i), Ausgang (x + 40, y + 40), sel (x + 20, y + 80);
Splitter Eingänge (x, y + 20 i), Ausgänge (x + 20, y + 20 j); Ein-, Ausgänge und
Konstanten am Ort ihres Anschlusses.
"""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape

WURZEL = Path(__file__).resolve().parents[2]
BLATT = WURZEL / "labs" / "lab_07_kombinatorische_komponenten_2.qmd"


def element(name: str, x: int, y: int, **attr) -> str:
    eintraege = []
    for k, v in attr.items():
        k = {"Label": "Label", "Selector": "Selector Bits", "In": "Input Splitting", "Out": "Output Splitting",
             "Value": "Value", "wide": "wideShape", "Testdata": "Testdata"}[k]
        if k == "Testdata":
            wert = f"<testData><dataString>{escape(v)}</dataString></testData>"
        elif k == "Selector Bits":
            wert = f"<int>{v}</int>"
        elif k == "Value":
            wert = f"<long>{v}</long>"
        elif k == "wideShape":
            wert = "<boolean>true</boolean>"
        else:
            wert = f"<string>{escape(str(v))}</string>"
        eintraege.append(f"<entry><string>{k}</string>{wert}</entry>")
    return (f"<visualElement><elementName>{name}</elementName><elementAttributes>{''.join(eintraege)}"
            f'</elementAttributes><pos x="{x}" y="{y}"/></visualElement>')


def leitungen(*folgen) -> list[str]:
    out = []
    for f in folgen:
        for (x1, y1), (x2, y2) in zip(f, f[1:]):
            out.append(f'<wire><p1 x="{x1}" y="{y1}"/><p2 x="{x2}" y="{y2}"/></wire>')
    return out


def datei(elemente: list[str], drähte: list[str]) -> str:
    return ('<?xml version="1.0" encoding="utf-8"?>\n<circuit><version>1</version><attributes/>'
            f"<visualElements>{''.join(elemente)}</visualElements><wires>{''.join(drähte)}</wires>"
            "<measurementOrdering/></circuit>\n")


def mux_a(test: str, vertauscht=False, splitter_standard=False) -> str:
    """Aufgabe 1 c) bzw. 6 a): a an Stellenwert 2, b an Stellenwert 1; d = c, 1, 0, NICHT c."""
    bit0, bit1 = ("a", "b") if vertauscht else ("b", "a")
    sp = {} if splitter_standard else {"In": "1,1", "Out": "2"}
    el = [element("In", 100, 180, Label="c"), element("In", 100, 320, Label=bit0), element("In", 100, 340, Label=bit1),
          element("Splitter", 300, 320, **sp), element("Multiplexer", 400, 200, Selector=2),
          element("Const", 380, 220, Value=1), element("Const", 380, 240, Value=0),
          element("Not", 260, 260, wide=True), element("Out", 500, 240, Label="y"),
          element("Testcase", 520, 320, Testdata=test)]
    dr = leitungen([(100, 180), (140, 180)], [(140, 180), (360, 180), (360, 200), (400, 200)],
                   [(140, 180), (140, 260), (260, 260)], [(320, 260), (400, 260)],
                   [(380, 220), (400, 220)], [(380, 240), (400, 240)],
                   [(100, 320), (300, 320)], [(100, 340), (300, 340)],
                   [(320, 320), (420, 320), (420, 280)], [(440, 240), (500, 240)])
    return datei(el, dr)


def mux_b(test: str, fehler=False) -> str:
    """Aufgabe 4 b) bzw. 6 b): x3 an Stellenwert 2, x2 an 1; d0 = x1 ODER NICHT x0, d1 = x1 ODER x0, d2 = d3 = 1.

    fehler: Die Ausgänge der beiden ODER-Gatter sind an d0 und d1 vertauscht.
    """
    el = [element("In", 100, 100, Label="x1"), element("In", 100, 160, Label="x0"),
          element("In", 100, 440, Label="x2"), element("In", 100, 460, Label="x3"),
          element("Not", 180, 160, wide=True), element("Or", 300, 100), element("Or", 300, 200),
          element("Multiplexer", 480, 140, Selector=2), element("Const", 460, 180, Value=1),
          element("Const", 460, 200, Value=1), element("Splitter", 380, 440, In="1,1", Out="2"),
          element("Out", 600, 180, Label="sa"), element("Testcase", 620, 260, Testdata=test)]
    ziel1, ziel2 = (160, 140) if fehler else (140, 160)
    dr = leitungen([(100, 100), (260, 100)], [(260, 100), (300, 100)], [(260, 100), (260, 200), (300, 200)],
                   [(100, 160), (140, 160)], [(140, 160), (180, 160)], [(140, 160), (140, 240), (300, 240)],
                   [(240, 160), (280, 160), (280, 140), (300, 140)],
                   [(360, 120), (440, 120), (440, ziel1), (480, ziel1)],
                   [(360, 220), (420, 220), (420, ziel2), (480, ziel2)],
                   [(460, 180), (480, 180)], [(460, 200), (480, 200)],
                   [(100, 440), (380, 440)], [(100, 460), (380, 460)],
                   [(400, 440), (500, 440), (500, 220)], [(520, 180), (600, 180)])
    return datei(el, dr)


def lauf(jar: Path, inhalt: str, name: str, ordner: Path) -> tuple[bool, str]:
    f = ordner / name
    f.write_text(inhalt, encoding="utf-8")
    r = subprocess.run(["java", "-cp", str(jar), "CLI", "test", "-circ", str(f)], capture_output=True, text=True)
    ausgabe = (r.stdout + r.stderr).strip()
    return r.returncode == 0 and "failed" not in ausgabe.lower() and "error" not in ausgabe.lower(), ausgabe


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    jar = Path(sys.argv[1]) / "Digital.jar"
    tests = re.findall(r"```text\n(.*?)```", BLATT.read_text(encoding="utf-8"), re.S)
    assert len(tests) == 2, "erwartet: zwei Testfälle in Aufgabe 6"
    fehler = []
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        for name, inhalt, soll in (
                ("a6a.dig", mux_a(tests[0]), True),
                ("a6a_vertauscht.dig", mux_a(tests[0], vertauscht=True), False),
                ("a6a_splitter_standard.dig", mux_a(tests[0], splitter_standard=True), False),
                ("a6b.dig", mux_b(tests[1]), True),
                ("a6b_falsch.dig", mux_b(tests[1], fehler=True), False)):
            ok, ausgabe = lauf(jar, inhalt, name, t)
            zeile = ausgabe.splitlines()[-1] if ausgabe else ""
            print(f"{name}: {'bestanden' if ok else 'nicht bestanden'} (erwartet: {'bestanden' if soll else 'scheitert'}) {zeile[:100]}")
            if ok != soll:
                fehler.append(f"{name}: unerwartetes Ergebnis\n{ausgabe}")
    if fehler:
        print("\n".join(fehler))
        return 1
    print("Termin 7: Digital-Testfälle wie erwartet.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
