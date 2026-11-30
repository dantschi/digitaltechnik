#!/usr/bin/env python3
"""Erzeugt die Zeitleiste zum historischen Überblick in Termin 1.

Aufruf aus dem Repository-Stamm (nur Python-Standardbibliothek):

    python3 code/abbildungen/termin01_zeitleiste.py

Ausgabe nach assets/images/:

- t01_zeitleiste.svg  Sechs Technologiestufen der Rechentechnik (Mechanik, Relais,
                      Elektronenröhre, Transistor, integrierte Schaltung, Mikroprozessor)
                      mit dem Jahr eines frühen Beispiels; darüber vier Ideen, die die
                      Digitaltechnik prägen.

Die Abbildung ist schematisch und nicht maßstäblich: Die Stufen haben gleiche Breite,
unabhängig von ihrer Dauer. Jahresangaben folgen den Quellen in den Lernnotizen von
Termin 1 (Folien „Mechanische Rechenmaschinen“ bis „Mikroprozessor und Mooresches Gesetz“).
Die Leinwand ist so bemessen, dass die Abbildung auf der Folie etwa im Maßstab 1:1
erscheint und die Schrift auf dem Beamer lesbar bleibt.
"""

from __future__ import annotations

from termin01_signale import LIGHT, LINE, OUT, svg, text

W, H = 960, 480
X0, BOX_W, GAP = 10, 148, 10
BOX_Y, BOX_H = 248, 150
IDEA_W, IDEA_H = 204, 60

STAGES = [
    ("Mechanik", "ab 1623"),
    ("Relais", "ab 1941"),
    ("Elektronen-|röhre", "ab 1942"),
    ("Transistor", "ab 1947"),
    ("Integrierte|Schaltung", "ab 1958"),
    ("Mikro-|prozessor", "ab 1971"),
]

# Ideen: (Index der Stufe, linker Rand, Zeilen, Ebene 0 = oben)
IDEAS = [
    (0, X0, ["1703 Leibniz:", "Dualsystem"], 0),
    (0, X0, ["1854 Boole:", "Algebra der Logik"], 1),
    (1, 224, ["1938 Shannon:", "Schaltalgebra"], 1),
    (4, 618, ["1965 Moore:", "Verdopplungsregel"], 0),
]


def box_x(i: int) -> float:
    return X0 + i * (BOX_W + GAP)


def main() -> None:
    body: list[str] = []
    body.append(text(X0, 26, "Ideen", 22, "start", "600"))
    body.append(text(X0, BOX_Y - 14, "Schalttechnik (nicht maßstäblich)", 22, "start", "600"))
    ay = BOX_Y + BOX_H + 36
    body.append(f'<line x1="{X0}" y1="{ay}" x2="{W - 30}" y2="{ay}" stroke="{LINE}" stroke-width="3"/>')
    body.append(f'<polygon points="{W - 12},{ay} {W - 32},{ay - 10} {W - 32},{ay + 10}" fill="{LINE}"/>')
    body.append(text(W - 34, ay + 34, "Zeit", 22, "end"))
    for i, (title, years) in enumerate(STAGES):
        x = box_x(i)
        cx = x + BOX_W / 2
        body.append(f'<rect x="{x}" y="{BOX_Y}" width="{BOX_W}" height="{BOX_H}" rx="14" '
                    f'fill="#FFFFFF" stroke="{LINE}" stroke-width="2.5"/>')
        lines = title.split("|")
        y = BOX_Y + (44 if len(lines) == 2 else 60)
        for ln in lines:
            body.append(text(cx, y, ln, 23, "middle", "600"))
            y += 30
        body.append(text(cx, BOX_Y + 128, years, 23, "middle"))
        body.append(f'<line x1="{cx}" y1="{BOX_Y + BOX_H}" x2="{cx}" y2="{ay}" stroke="{LINE}" '
                    f'stroke-width="1.5" stroke-dasharray="2 5" stroke-linecap="round"/>')
        body.append(f'<circle cx="{cx}" cy="{ay}" r="7" fill="#FFFFFF" stroke="{LINE}" stroke-width="2.5"/>')
    for i, left, lines, level in IDEAS:
        y0 = 40 + level * 72
        body.append(f'<rect x="{left}" y="{y0}" width="{IDEA_W}" height="{IDEA_H}" rx="10" fill="{LIGHT}" '
                    f'stroke="{LINE}" stroke-width="1.5"/>')
        body.append(text(left + 12, y0 + 25, lines[0], 20, "start", "600"))
        body.append(text(left + 12, y0 + 50, lines[1], 20, "start"))
        if level == max(lv for j, _, _, lv in IDEAS if j == i):
            cx = box_x(i) + BOX_W / 2
            body.append(f'<line x1="{cx}" y1="{y0 + IDEA_H}" x2="{cx}" y2="{BOX_Y - 38}" stroke="{LINE}" '
                        f'stroke-width="1.5" stroke-dasharray="2 5" stroke-linecap="round"/>')
    title = "Zeitleiste der Rechentechnik"
    desc = ("Sechs gleich breite, nicht maßstäbliche Stufen entlang eines Zeitpfeils: Mechanik ab 1623, "
            "Relais ab 1941, Elektronenröhre ab 1942, Transistor ab 1947, integrierte Schaltung ab 1958 "
            "und Mikroprozessor ab 1971. Darüber stehen die Ideen 1703 Leibniz: Dualsystem und "
            "1854 Boole: Algebra der Logik über der Mechanik, 1938 Shannon: Schaltalgebra über den "
            "Relais und 1965 Moore: Verdopplungsregel über der integrierten Schaltung.")
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "t01_zeitleiste.svg"
    path.write_text(svg(W, H, body, title, desc), encoding="utf-8", newline="\n")
    print("geschrieben:", path)


if __name__ == "__main__":
    main()
