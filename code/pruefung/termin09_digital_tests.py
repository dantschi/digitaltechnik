#!/usr/bin/env python3
"""Prüft die Digital-Testfälle aus Übungsblatt 9, Aufgabe 6, mit der Kommandozeile von Digital.

Aufruf aus dem Repository-Stamm, mit dem Ordner einer lokalen Digital-Installation
(Version 0.31, enthält Digital.jar und den Ordner examples):

    python3 code/pruefung/termin09_digital_tests.py /pfad/zu/Digital

Benötigt Java (ab Version 8). Das Skript ist nicht Teil des gemeinsamen Builds, weil
Digital dort nicht installiert ist.

Vorgehen: Das Skript liest die beiden Testfälle aus dem Übungsblatt und führt sie mit
`java -cp Digital.jar CLI test -circ <datei>` aus.
- a) Master-Slave-Flip-Flop aus zwei D-Latches und einem NICHT-Gatter. Jedes D-Latch ist
  wie in code/pruefung/termin08_digital_tests.py aufgebaut: RS-Latch aus der Beispiel-
  schaltung examples/sequential/RS.dig, davor ein NICHT- und zwei UND-Gatter. Master und
  Slave sind über Tunnel (gleicher Netzname) verbunden; der Master erhält den negierten
  Takt. Muss bestehen.
- b) T-Flip-Flop aus dem Bauteil „D-FlipFlop“ (D_FF) und einem XOR-Gatter. Muss bestehen;
  ebenso derselbe Testfall am Bauteil „T-FlipFlop“ (T_FF).
Gegenproben, die scheitern müssen: a) mit dem NICHT-Gatter vor dem Slave (fallende
Flanke); b) mit XNOR statt XOR.
Anschlusslagen (Raster 20, aus den Beispielschaltungen bzw. durch Ausprobieren mit der
Kommandozeile bestimmt): UND und XOR mit zwei Eingängen an (x, y) und (x, y + 40),
Ausgang (x + 60, y + 20), XNOR Ausgang (x + 80, y + 20); NICHT in breiter Form Eingang (x, y), Ausgang (x + 60, y);
D_FF und T_FF Eingang D bzw. T (x, y), C (x, y + 20), Ausgänge Q (x + 60, y),
~Q (x + 60, y + 20); Ein-, Ausgänge und Tunnel am Ort ihres Anschlusses.
"""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape

WURZEL = Path(__file__).resolve().parents[2]
BLATT = WURZEL / "labs" / "lab_09_flipflops_zeitverhalten.qmd"


def element(name: str, x: int, y: int, label: str | None = None, wide=False, netz: str | None = None) -> str:
    attr = ""
    if label:
        attr += f"<entry><string>Label</string><string>{escape(label)}</string></entry>"
    if netz:
        attr += f"<entry><string>NetName</string><string>{escape(netz)}</string></entry>"
    if wide:
        attr += "<entry><string>wideShape</string><boolean>true</boolean></entry>"
    return (f"<visualElement><elementName>{name}</elementName><elementAttributes>{attr}"
            f'</elementAttributes><pos x="{x}" y="{y}"/></visualElement>')


def testfall(text: str, x=600, y=1000) -> str:
    return (f"<visualElement><elementName>Testcase</elementName><elementAttributes><entry>"
            f"<string>Testdata</string><testData><dataString>{escape(text)}\n</dataString></testData>"
            f'</entry></elementAttributes><pos x="{x}" y="{y}"/></visualElement>')


def leitungen(*folgen, dx=0) -> str:
    out = []
    for f in folgen:
        for (x1, y1), (x2, y2) in zip(f, f[1:]):
            out.append(f'<wire><p1 x="{x1 + dx}" y="{y1}"/><p2 x="{x2 + dx}" y="{y2}"/></wire>')
    return "".join(out)


def datei(elemente: str, draehte: str) -> str:
    return ('<?xml version="1.0" encoding="utf-8"?>\n<circuit><version>1</version><attributes/>'
            f"<visualElements>{elemente}</visualElements><wires>{draehte}</wires>"
            "<measurementOrdering/></circuit>\n")


def rs_latch_teile(beispiel: str):
    """NOR-Gatter und Leitungen des RS-Latches aus RS.dig (ohne Ein-, Ausgänge und Testfall)."""
    nors = re.findall(r'<visualElement>\s*<elementName>NOr</elementName>.*?<pos x="(\d+)" y="(\d+)"/>',
                      beispiel, re.S)
    drähte = [tuple(map(int, m)) for m in
              re.findall(r'<p1 x="(\d+)" y="(\d+)"/>\s*<p2 x="(\d+)" y="(\d+)"/>', beispiel)]
    return [(int(x), int(y)) for x, y in nors], drähte


def d_latch_block(beispiel: str, dx: int, d: tuple, c: tuple, q: tuple, qn: tuple | None):
    """D-Latch wie in Termin 8, um dx verschoben. d, c, q, qn: ("In"/"Out", Label) oder ("Tunnel", Netz)."""
    nors, drähte = rs_latch_teile(beispiel)
    el = [element("NOr", x + dx, y) for x, y in nors]
    dr = "".join(f'<wire><p1 x="{x1 + dx}" y="{y1}"/><p2 x="{x2 + dx}" y="{y2}"/></wire>'
                 for x1, y1, x2, y2 in drähte)
    el += [element("And", 1340 + dx, 440), element("And", 1340 + dx, 620), element("Not", 1200 + dx, 440, wide=True)]
    dr += leitungen([(1100, 560), (1300, 560)], [(1300, 560), (1300, 480), (1340, 480)],
                    [(1300, 560), (1300, 620), (1340, 620)], [(1100, 440), (1160, 440)],
                    [(1160, 440), (1160, 660), (1340, 660)], [(1160, 440), (1200, 440)], [(1260, 440), (1340, 440)],
                    dx=dx)
    for (art, name), (x, y) in ((d, (1100, 440)), (c, (1100, 560)), (q, (1640, 480))) + \
            (((qn, (1640, 620)),) if qn else ()):
        if art == "Tunnel":
            el.append(element("Tunnel", x + dx, y, netz=name))
        else:
            el.append(element(art, x + dx, y, label=name))
    return "".join(el), dr


def master_slave(beispiel: str, test: str, fallend=False) -> str:
    """Master (links) und Slave (rechts, um 800 verschoben); Netz qm verbindet beide."""
    mc, sc = (("Tunnel", "c"), ("Tunnel", "cn")) if fallend else (("Tunnel", "cn"), ("Tunnel", "c"))
    e1, d1 = d_latch_block(beispiel, 0, ("In", "D"), mc, ("Tunnel", "qm"), None)
    e2, d2 = d_latch_block(beispiel, 800, ("Tunnel", "qm"), sc, ("Out", "Q"), ("Out", "~Q"))
    takt = (element("In", 900, 900, "C") + element("Tunnel", 960, 900, netz="c")
            + element("Not", 1000, 900, wide=True) + element("Tunnel", 1100, 900, netz="cn"))
    takt_dr = leitungen([(900, 900), (960, 900)], [(960, 900), (1000, 900)], [(1060, 900), (1100, 900)])
    return datei(e1 + e2 + takt + testfall(test), d1 + d2 + takt_dr)


def t_aus_d(test: str, gatter="XOr") -> str:
    """XNOr hat wegen des Negationskreises den Ausgang bei (x + 80, y + 20) statt (x + 60, y + 20)."""
    gx = 340 if gatter == "XOr" else 320
    el = (element("D_FF", 400, 400) + element(gatter, gx, 380) + element("In", gx, 380, "T")
          + element("In", 400, 420, "C") + element("Out", 520, 400, "Q") + testfall(test))
    dr = leitungen([(460, 400), (480, 400)], [(480, 400), (520, 400)],
                   [(480, 400), (480, 500), (gx - 20, 500), (gx - 20, 420), (gx, 420)])
    return datei(el, dr)


def t_bauteil(test: str) -> str:
    el = (element("T_FF", 400, 400) + element("In", 400, 400, "T") + element("In", 400, 420, "C")
          + element("Out", 460, 400, "Q") + testfall(test))
    return datei(el, "")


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
    ordner = Path(sys.argv[1])
    jar = ordner / "Digital.jar"
    beispiel = (ordner / "examples" / "sequential" / "RS.dig").read_text(encoding="utf-8")
    tests = re.findall(r"```text\n(.*?)\n```", BLATT.read_text(encoding="utf-8"), re.S)
    if len(tests) != 2:
        print("Zwei Testfälle im Übungsblatt erwartet")
        return 1
    ta, tb = tests
    faelle = [
        ("a_master_slave", master_slave(beispiel, ta), True),
        ("a_gegenprobe_fallende_flanke", master_slave(beispiel, ta, fallend=True), False),
        ("b_t_aus_d_und_xor", t_aus_d(tb), True),
        ("b_gegenprobe_xnor", t_aus_d(tb, "XNOr"), False),
        ("b_bauteil_t_flipflop", t_bauteil(tb), True),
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
    print("Termin 9: alle Digital-Prüfungen wie erwartet." if not fehler else f"{fehler} Abweichung(en).")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
