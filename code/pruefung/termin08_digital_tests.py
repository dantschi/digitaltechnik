#!/usr/bin/env python3
"""Prüft die Digital-Testfälle aus Übungsblatt 8, Aufgabe 6, mit der Kommandozeile von Digital.

Aufruf aus dem Repository-Stamm, mit dem Ordner einer lokalen Digital-Installation
(Version 0.31, enthält Digital.jar und den Ordner examples):

    python3 code/pruefung/termin08_digital_tests.py /pfad/zu/Digital

Benötigt Java (ab Version 8). Das Skript ist nicht Teil des gemeinsamen Builds, weil
Digital dort nicht installiert ist.

Vorgehen: Das Skript liest die beiden Testfälle aus dem Übungsblatt und führt sie mit
`java -cp Digital.jar CLI test -circ <datei>` aus.
- a) RS-Latch aus zwei NOR-Gattern: Grundlage ist die Beispielschaltung
  examples/sequential/RS.dig von Digital 0.31 (Eingänge R und S, Ausgänge Q und ~Q);
  ersetzt wird nur der Testfall. Muss bestehen.
- b) D-Latch: dieselbe Schaltung, vor R und S ein NICHT-Gatter und zwei UND-Gatter
  (R = C UND NICHT D, S = C UND D). Muss bestehen.
- c) Bauteil „RS-FlipFlop“ (Elementname RS_FF_AS) mit dem Testfall aus a): muss bestehen.
  Derselbe Testfall mit der Zeile 1 1 1 1 statt 1 1 0 0 muss scheitern; damit ist
  belegt, dass das Bauteil bei S = R = 1 beide Ausgänge auf 0 legt (die deutsche
  Dokumentation 0.31, Abschnitt 8.1, nennt abweichend 1, die englische 0).
- Zusätzlich: Das Bauteil „RS-FlipFlop, getaktet“ (RS_FF) ändert seinen Zustand nicht,
  wenn R bei dauerhaft C = 1 aktiv wird (flankengesteuert, Folie „Speicherelemente in
  Digital“).
Gegenproben, die scheitern müssen: a) mit vertauschten Eingängen S und R; b) ohne das
NICHT-Gatter (R = C UND D).
Anschlusslagen (Raster 20, aus den Beispielschaltungen von Digital 0.31 bzw. durch
Ausprobieren mit der Kommandozeile bestimmt): UND mit zwei Eingängen an (x, y) und
(x, y + 40), Ausgang (x + 60, y + 20); NICHT in breiter Form Eingang (x, y), Ausgang
(x + 60, y); RS_FF_AS Eingänge S (x, y), R (x, y + 20), Ausgänge Q (x + 60, y),
~Q (x + 60, y + 20); RS_FF Eingänge S (x, y), C (x, y + 20), R (x, y + 40),
Ausgänge Q (x + 60, y), ~Q (x + 60, y + 20). Ein- und Ausgänge am Ort ihres Anschlusses.
"""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape

WURZEL = Path(__file__).resolve().parents[2]
BLATT = WURZEL / "labs" / "lab_08_speicherelemente.qmd"


def element(name: str, x: int, y: int, label: str | None = None, wide=False) -> str:
    attr = ""
    if label:
        attr += f"<entry><string>Label</string><string>{escape(label)}</string></entry>"
    if wide:
        attr += "<entry><string>wideShape</string><boolean>true</boolean></entry>"
    return (f"<visualElement><elementName>{name}</elementName><elementAttributes>{attr}"
            f'</elementAttributes><pos x="{x}" y="{y}"/></visualElement>')


def testfall(text: str, x=1700, y=700) -> str:
    return (f"<visualElement><elementName>Testcase</elementName><elementAttributes><entry>"
            f"<string>Testdata</string><testData><dataString>{escape(text)}\n</dataString></testData>"
            f'</entry></elementAttributes><pos x="{x}" y="{y}"/></visualElement>')


def leitungen(*folgen) -> str:
    out = []
    for f in folgen:
        for (x1, y1), (x2, y2) in zip(f, f[1:]):
            out.append(f'<wire><p1 x="{x1}" y="{y1}"/><p2 x="{x2}" y="{y2}"/></wire>')
    return "".join(out)


def datei(elemente: str, draehte: str) -> str:
    return ('<?xml version="1.0" encoding="utf-8"?>\n<circuit><version>1</version><attributes/>'
            f"<visualElements>{elemente}</visualElements><wires>{draehte}</wires>"
            "<measurementOrdering/></circuit>\n")


def nor_latch(beispiel: str, test: str, vertauscht=False) -> str:
    """RS.dig von Digital mit eigenem Testfall; vertauscht: Beschriftungen S und R getauscht."""
    s = re.sub(r"<dataString>.*?</dataString>", f"<dataString>{escape(test)}\n</dataString>", beispiel, flags=re.S)
    if vertauscht:
        s = s.replace("<string>R</string>", "<string>TMP</string>").replace("<string>S</string>", "<string>R</string>")
        s = s.replace("<string>TMP</string>", "<string>S</string>")
    return s


def d_latch(beispiel: str, test: str, ohne_nicht=False) -> str:
    """Ersetzt die Eingänge R (1400, 460) und S (1400, 640) des Beispiels durch UND-Gatter."""
    s = re.sub(r"<visualElement>\s*<elementName>In</elementName>.*?</visualElement>", "", beispiel, flags=re.S)
    s = re.sub(r"<visualElement>\s*<elementName>Testcase</elementName>.*?</visualElement>", "", s, flags=re.S)
    neu = [element("And", 1340, 440), element("And", 1340, 620), element("In", 1100, 440, "D"),
           element("In", 1100, 560, "C"), testfall(test)]
    draht = leitungen([(1100, 560), (1300, 560)], [(1300, 560), (1300, 480), (1340, 480)],
                      [(1300, 560), (1300, 620), (1340, 620)],
                      [(1100, 440), (1160, 440)], [(1160, 440), (1160, 660), (1340, 660)])
    if ohne_nicht:
        draht += leitungen([(1160, 440), (1340, 440)])
    else:
        neu.append(element("Not", 1200, 440, wide=True))
        draht += leitungen([(1160, 440), (1200, 440)], [(1260, 440), (1340, 440)])
    s = s.replace("</visualElements>", "".join(neu) + "</visualElements>")
    return s.replace("</wires>", draht + "</wires>")


def rs_bauteil(test: str) -> str:
    x, y = 400, 400
    el = (element("RS_FF_AS", x, y) + element("In", x, y, "S") + element("In", x, y + 20, "R")
          + element("Out", x + 60, y, "Q") + element("Out", x + 60, y + 20, "~Q") + testfall(test, 600, 600))
    return datei(el, "")


def rs_getaktet(test: str) -> str:
    x, y = 400, 400
    el = (element("RS_FF", x, y) + element("In", x, y, "S") + element("In", x, y + 20, "C")
          + element("In", x, y + 40, "R") + element("Out", x + 60, y, "Q") + element("Out", x + 60, y + 20, "~Q")
          + testfall(test, 600, 600))
    return datei(el, "")


def ausfuehren(jar: Path, inhalt: str, verz: Path, name: str) -> tuple[bool, str]:
    pfad = verz / f"{name}.dig"
    pfad.write_text(inhalt, encoding="utf-8")
    r = subprocess.run(["java", "-cp", str(jar), "CLI", "test", "-circ", str(pfad)], capture_output=True, text=True)
    text = "\n".join(l for l in (r.stdout + r.stderr).splitlines() if not l.startswith("Picked up"))
    return ("passed" in text and "failed" not in text), text


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    ordner = Path(sys.argv[1])
    jar = ordner / "Digital.jar"
    beispiel = (ordner / "examples" / "sequential" / "RS.dig").read_text(encoding="utf-8")
    tests = re.findall(r"```text\n(.*?)\n```", BLATT.read_text(encoding="utf-8"), re.S)
    if len(tests) != 2:
        print("Zwei Testfälle im Übungsblatt erwartet")
        return 1
    ta, tb = tests
    ta_falsch = ta.replace("1 1 0 0", "1 1 1 1")
    tc = "C S R Q\n0 0 1 0\n1 0 1 0\n0 1 0 0\n1 1 0 1\n1 0 1 1\n0 0 1 1\n1 0 1 0"
    faelle = [
        ("a_nor_latch", nor_latch(beispiel, ta), True),
        ("a_gegenprobe_vertauscht", nor_latch(beispiel, ta, vertauscht=True), False),
        ("b_d_latch", d_latch(beispiel, tb), True),
        ("b_gegenprobe_ohne_nicht", d_latch(beispiel, tb, ohne_nicht=True), False),
        ("c_rs_flipflop_bauteil", rs_bauteil(ta), True),
        ("c_rs_flipflop_beide_eins", rs_bauteil(ta_falsch), False),
        ("rs_flipflop_getaktet_flanke", rs_getaktet(tc), True),
    ]
    fehler = 0
    with tempfile.TemporaryDirectory() as tmp:
        for name, inhalt, soll in faelle:
            ok, text = ausfuehren(jar, inhalt, Path(tmp), name)
            status = "OK" if ok == soll else "FEHLER"
            fehler += ok != soll
            print(f"{status}: {name}: {'bestanden' if ok else 'gescheitert'} (erwartet: "
                  f"{'bestanden' if soll else 'gescheitert'})")
            if ok != soll:
                print(text)
    print("Termin 8: alle Digital-Prüfungen wie erwartet." if not fehler else f"{fehler} Abweichung(en).")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
