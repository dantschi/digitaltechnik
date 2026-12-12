#!/usr/bin/env python3
"""Prüft die Digital-Testfälle aus Übungsblatt 6 mit der Kommandozeile von Digital.

Aufruf aus dem Repository-Stamm, mit dem Ordner einer lokalen Digital-Installation
(Version 0.31, enthält Digital.jar und examples/):

    python3 code/pruefung/termin06_digital_tests.py /pfad/zu/Digital

Benötigt Java (ab Version 8). Das Skript ist nicht Teil des gemeinsamen Builds, weil
Digital dort nicht installiert ist.

Vorgehen: Alle ```text-Blöcke des Übungsblatts, deren Kopfzeile zu einer bekannten
Schaltung passt, werden als Testfall in eine Kopie einer Beispielschaltung aus dem
Digital-Ordner geschrieben. In der Kopie werden die Ein- und Ausgänge auf die Namen
des Übungsblatts umbenannt. Digital führt den Testfall mit
`java -cp Digital.jar CLI test -circ <datei>` aus; er muss bestehen. Zur Gegenprobe
werden die letzten beiden Namen der Kopfzeile vertauscht; dann muss der Test scheitern.
Die Beispielschaltungen stehen unter der Lizenz von Digital (GPL) und werden nur in
ein temporäres Verzeichnis kopiert, nicht ins Repository.

Der 2-Bit-Komparator wird an der 4-Bit-Beispielschaltung geprüft, deren obere Bits im
Testfall nicht vorkommen und deshalb auf dem Vorgabewert 0 bleiben.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape

WURZEL = Path(__file__).resolve().parents[2]
BLATT = WURZEL / "labs" / "lab_06_kombinatorische_komponenten_1.qmd"

RCA = {f"A_{k}": f"a{k}" for k in range(4)} | {f"B_{k}": f"b{k}" for k in range(4)} | \
      {f"S_{k}": f"s{k}" for k in range(4)}
# Kopfzeilenanfang -> (Beispielschaltung, eingebettete Schaltungen, Umbenennungen)
SCHALTUNGEN = {
    "a b c s": ("HalfAdder.dig", [], {"A": "a", "B": "b", "C": "c", "S": "s"}),
    "a b cin cout s": ("FullAdder.dig", [],
                       {"A_i": "a", "B_i": "b", "C_{i-1}": "cin", "C_i": "cout", "S_i": "s"}),
    "c0 a3": ("FullAdderRC.dig", ["FullAdder.dig"], RCA | {"C_{-1}": "c0", "C_3": "c4"}),
    "M a3": ("FullAddSub_RC.dig", ["FullAdder.dig"], RCA | {"S": "M", "C_3": "C"}),
    "a1 a0 b1 b0 G E L": ("CompRC.dig", ["CompEN.dig", "Comp.dig"],
                          {"P_3": "x3", "P_2": "x2", "P_1": "a1", "P_0": "a0", "Q_3": "y3", "Q_2": "y2",
                           "Q_1": "b1", "Q_0": "b0", "P&gt;Q": "G", "P=Q": "E", "P&lt;Q": "L"}),
}


def testbloecke(text: str) -> list[str]:
    return [m.group(1) for m in re.finditer(r"```text\n(.*?)```", text, re.S)]


def schaltung_fuer(test: str):
    kopf = test.splitlines()[0].strip()
    for anfang, eintrag in SCHALTUNGEN.items():
        if kopf == anfang or kopf.startswith(anfang + " ") and anfang in ("c0 a3", "M a3"):
            return eintrag
    return None


def vorbereiten(beispiele: Path, ziel: Path, quelle: str, umbenennen: dict, test: str) -> None:
    t = (beispiele / quelle).read_text(encoding="utf-8")
    for alt, neu in umbenennen.items():
        t = t.replace(f"<string>{alt}</string>", f"<string>{neu}</string>")
    t, n = re.subn(r"<dataString>.*?</dataString>", lambda _: f"<dataString>{escape(test)}</dataString>", t,
                   flags=re.S)
    if n != 1:
        raise SystemExit(f"{quelle}: genau ein Testfall erwartet, gefunden {n}")
    ziel.write_text(t, encoding="utf-8")


def ausfuehren(jar: Path, datei: Path) -> tuple[int, str]:
    r = subprocess.run(["java", "-Djava.awt.headless=true", "-cp", str(jar), "CLI", "test", "-circ", str(datei)],
                       capture_output=True, text=True, timeout=600)
    ausgabe = [z for z in (r.stdout + r.stderr).splitlines() if z.strip() and not z.startswith("Picked up")]
    return r.returncode, " | ".join(ausgabe)


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    digital = Path(sys.argv[1]).resolve()
    jar, beispiele = digital / "Digital.jar", digital / "examples" / "combinatorial"
    if not jar.exists() or not beispiele.is_dir():
        print(f"Digital.jar oder examples/combinatorial nicht gefunden in {digital}")
        return 2
    tests = testbloecke(BLATT.read_text(encoding="utf-8"))
    fehler, geprueft = [], 0
    with tempfile.TemporaryDirectory() as tmp:
        arbeit = Path(tmp)
        for i, test in enumerate(tests):
            eintrag = schaltung_fuer(test)
            if eintrag is None:
                fehler.append(f"Testfall {i + 1}: keine passende Schaltung für Kopfzeile {test.splitlines()[0]!r}")
                continue
            quelle, eingebettet, umbenennen = eintrag
            for e in eingebettet:
                shutil.copy(beispiele / e, arbeit / e)
            kopf, rest = test.split("\n", 1)
            namen = kopf.split()
            namen[-2], namen[-1] = namen[-1], namen[-2]
            for art, inhalt, soll in (("Test", test, 0), ("Gegenprobe", " ".join(namen) + "\n" + rest, 1)):
                datei = arbeit / f"t{i + 1}_{art}.dig"
                vorbereiten(beispiele, datei, quelle, umbenennen, inhalt)
                rc, ausgabe = ausfuehren(jar, datei)
                ok = (rc == 0 and "passed" in ausgabe) if soll == 0 else rc != 0
                print(f"Testfall {i + 1} ({test.splitlines()[0][:24]} …) {art}: {'OK' if ok else 'ABWEICHUNG'} – {ausgabe}")
                if not ok:
                    fehler.append(f"Testfall {i + 1} {art}: {ausgabe}")
            geprueft += 1
    if fehler:
        print("\n".join(fehler))
        return 1
    print(f"Termin 6: alle {geprueft} Digital-Testfälle bestanden, Gegenproben gescheitert wie erwartet.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
