#!/usr/bin/env python3
"""Erzeugt die Abbildungen zu Termin 3 (Fehlererkennung & Boolesche Algebra).

Aufruf aus dem Repository-Stamm (nur Python-Standardbibliothek):

    python3 code/abbildungen/termin03_codes.py

Ausgabe nach assets/images/:

- t03_codescheibe_dual.svg        Codescheibe mit 3 Spuren und 8 Positionen im Dualcode
- t03_codescheibe_gray.svg        dieselbe Scheibe im Gray-Code
- t03_codescheibe_4bit_vorlage.svg  leere Codescheibe mit 4 Spuren und 16 Positionen (Übungsblatt)
- t03_codescheibe_4bit_gray.svg   ausgefüllte 4-Bit-Gray-Codescheibe (Musterlösung)
- t03_hamming_venn.svg            Prüfgruppen des Hamming-(7,4)-Codes als Mengendiagramm
- t03_hamming_wuerfel.svg         3-Bit-Würfel mit den Codewörtern gerader Parität
- t03_schalter.svg                Reihen- und Parallelschaltung zweier Schließer mit Lampe

Modelle und Festlegungen:
- Codescheiben: Position k = 0 … 2^n − 1 im Uhrzeigersinn, Position 0 beginnt oben.
  Innerste Spur = MSB, äußerste Spur = LSB. Ein dunkles Feld bedeutet 1 (Kontakt leitet).
  Gray-Code: g = k XOR (k >> 1) (reflektierter Gray-Code).
- Hamming-(7,4)-Code: Positionen 1 … 7, Prüfbits an den Positionen 1, 2 und 4, gerade Parität;
  das Prüfbit an Position 2^j überwacht alle Positionen, deren Nummer das Bit j enthält.
- Schalter: Schließer nach IEC 60617 (in Ruhelage offen), Lampe als Kreis mit Kreuz.
"""

from __future__ import annotations

import math

from termin01_signale import LIGHT, LINE, OUT, TEXT, svg, text

DARK = LINE          # Feld mit 1 (Kontrast zu Weiß etwa 5,3:1)


def gray(k: int) -> int:
    return k ^ (k >> 1)


# ---------------------------------------------------------------------------
# Codescheiben
# ---------------------------------------------------------------------------
def annulus_sector(cx, cy, r_in, r_out, a0, a1) -> str:
    """Pfad eines Kreisringsegments; Winkel in Grad, 0° = oben, im Uhrzeigersinn."""
    def pt(r, a):
        t = math.radians(a - 90)
        return cx + r * math.cos(t), cy + r * math.sin(t)
    large = 1 if (a1 - a0) > 180 else 0
    x0, y0 = pt(r_out, a0)
    x1, y1 = pt(r_out, a1)
    x2, y2 = pt(r_in, a1)
    x3, y3 = pt(r_in, a0)
    return (f"M {x0:.1f} {y0:.1f} A {r_out} {r_out} 0 {large} 1 {x1:.1f} {y1:.1f} "
            f"L {x2:.1f} {y2:.1f} A {r_in} {r_in} 0 {large} 0 {x3:.1f} {y3:.1f} Z")


def codescheibe(bits: int, code, filled: bool, title: str, desc: str, contacts: bool) -> str:
    n = 2 ** bits
    W, H = 760, 740
    cx, cy = 380, 370
    r0 = 80                       # Innenradius der innersten Spur
    ring = 200 / bits if bits > 3 else 62
    body: list[str] = []
    for k in range(n):
        a0, a1 = k * 360 / n, (k + 1) * 360 / n
        word = code(k)
        for j in range(bits):     # j = 0: innerste Spur (MSB)
            bit = (word >> (bits - 1 - j)) & 1
            r_in, r_out = r0 + j * ring, r0 + (j + 1) * ring
            fill = DARK if (filled and bit) else "#FFFFFF"
            body.append(f'<path d="{annulus_sector(cx, cy, r_in, r_out, a0, a1)}" fill="{fill}" '
                        f'stroke="{LINE}" stroke-width="1.5"/>')
        # Positionsnummer und Codewort außen
        am = math.radians((a0 + a1) / 2 - 90)
        rl = r0 + bits * ring + 34
        body.append(text(cx + rl * math.cos(am), cy + rl * math.sin(am) + 10, str(k), 30, "middle", "600"))
        if filled and bits <= 3:
            rw = rl + 46
            body.append(text(cx + rw * math.cos(am), cy + rw * math.sin(am) + 9,
                             format(word, f"0{bits}b"), 26, "middle"))
    body.append(f'<circle cx="{cx}" cy="{cy}" r="{r0}" fill="#FFFFFF" stroke="{LINE}" stroke-width="1.5"/>')
    body.append(text(cx, cy - 6, "innen: MSB", 20, "middle"))
    body.append(text(cx, cy + 20, "außen: LSB", 20, "middle"))
    if contacts:
        # Abtastlinie zwischen Position 3 und 4 (bei 3-Bit-Scheibe: 180°)
        a = math.radians(4 * 360 / n - 90)
        for j in range(bits):
            r = r0 + (j + 0.5) * ring
            body.append(f'<circle cx="{cx + r * math.cos(a):.1f}" cy="{cy + r * math.sin(a):.1f}" r="7" '
                        f'fill="#FFFFFF" stroke="{TEXT}" stroke-width="2.5"/>')
        x1, y1 = cx + (r0 - 6) * math.cos(a), cy + (r0 - 6) * math.sin(a)
        x2, y2 = cx + (r0 + bits * ring + 6) * math.cos(a), cy + (r0 + bits * ring + 6) * math.sin(a)
        body.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{TEXT}" '
                    f'stroke-width="2" stroke-dasharray="6 4"/>')

    return svg(W, H, body, title, desc)


# ---------------------------------------------------------------------------
# Hamming-(7,4): Mengendiagramm der Prüfgruppen
# ---------------------------------------------------------------------------
def hamming_venn() -> str:
    W, H = 760, 615
    r = 165
    centers = {1: (290, 250), 2: (470, 250), 4: (380, 405)}
    body: list[str] = []
    labels = {1: ("Gruppe von p1", 130, 62), 2: ("Gruppe von p2", 630, 62), 4: ("Gruppe von p4", 380, 600)}
    for p, (x, y) in centers.items():
        body.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{LINE}" stroke-width="2.5"/>')
        lab, lx, ly = labels[p]
        body.append(text(lx, ly, lab, 26, "middle", "600"))
    # Positionen in den Regionen (Position = Summe der Gruppen, die sie enthalten)
    regions = {
        1: (215, 200, "p1"), 2: (545, 200, "p2"), 4: (380, 495, "p4"),
        3: (380, 185, "d1"), 5: (300, 365, "d2"), 6: (460, 365, "d3"), 7: (380, 300, "d4"),
    }
    for pos, (x, y, name) in regions.items():
        is_p = name.startswith("p")
        body.append(f'<rect x="{x - 52}" y="{y - 34}" width="104" height="64" rx="10" '
                    f'fill="{LIGHT if is_p else "#FFFFFF"}" stroke="{LINE}" stroke-width="1.5"/>')
        body.append(text(x, y - 7, f"Pos. {pos}", 21, "middle"))
        body.append(text(x, y + 21, name, 25, "middle", "600"))
    title = "Prüfgruppen des Hamming-(7,4)-Codes"
    desc = ("Drei sich überlappende Kreise für die Prüfgruppen von p1, p2 und p4. Position 3 (d1) liegt in den "
            "Gruppen von p1 und p2, Position 5 (d2) in p1 und p4, Position 6 (d3) in p2 und p4, Position 7 (d4) "
            "in allen drei. Die Prüfbits p1, p2 und p4 an den Positionen 1, 2 und 4 liegen jeweils nur in ihrer "
            "eigenen Gruppe.")
    return svg(W, H, body, title, desc)


# ---------------------------------------------------------------------------
# 3-Bit-Würfel mit Codewörtern gerader Parität
# ---------------------------------------------------------------------------
def hamming_wuerfel() -> str:
    W, H = 760, 660
    # Projektion: x-Achse = Bit 0 (rechts), y-Achse = Bit 1 (nach hinten oben), z = Bit 2 (oben)
    ox, oy = 210, 430
    ex, ey, ez = (300, 0), (140, -110), (0, -270)

    def pos(w):
        b0, b1, b2 = w & 1, (w >> 1) & 1, (w >> 2) & 1
        return (ox + b0 * ex[0] + b1 * ey[0] + b2 * ez[0], oy + b0 * ex[1] + b1 * ey[1] + b2 * ez[1])

    body: list[str] = []
    for w in range(8):
        for bit in range(3):
            v = w | (1 << bit)
            if v != w:
                (x1, y1), (x2, y2) = pos(w), pos(v)
                body.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{LINE}" stroke-width="2.5"/>')
    for w in range(8):
        x, y = pos(w)
        even = bin(w).count("1") % 2 == 0
        if even:
            body.append(f'<circle cx="{x}" cy="{y}" r="38" fill="{TEXT}" stroke="{TEXT}" stroke-width="2.5"/>')
            body.append(text(x, y + 9, format(w, "03b"), 25, "middle", "600", 'style="fill:#FFFFFF"'))
        else:
            body.append(f'<circle cx="{x}" cy="{y}" r="38" fill="#FFFFFF" stroke="{LINE}" stroke-width="2.5" '
                        f'stroke-dasharray="5 4"/>')
            body.append(text(x, y + 9, format(w, "03b"), 25, "middle"))
    body.append(text(20, 566, "gefüllt: Codewort (gerade Anzahl Einsen)", 26, "start"))
    body.append(text(20, 602, "gestrichelt: kein Codewort", 26, "start"))
    body.append(text(20, 638, "Kante: Unterschied in genau einem Bit", 26, "start"))
    title = "3-Bit-Würfel mit den Codewörtern gerader Parität"
    desc = ("Würfel mit den acht 3-Bit-Wörtern an den Ecken; Kanten verbinden Wörter, die sich in einem Bit "
            "unterscheiden. Die Codewörter 000, 011, 101 und 110 mit gerader Anzahl Einsen sind gefüllt, "
            "die übrigen vier Ecken gestrichelt. Zwischen zwei gefüllten Ecken liegen stets mindestens zwei Kanten.")
    return svg(W, H, body, title, desc)


# ---------------------------------------------------------------------------
# Reihen- und Parallelschaltung zweier Schließer mit Lampe (IEC 60617)
# ---------------------------------------------------------------------------
def schliesser(x, y, label) -> list[str]:
    """Schließer in einer waagerechten Leitung von x bis x + 80 (Ruhelage offen)."""
    return [
        f'<line x1="{x}" y1="{y}" x2="{x + 22}" y2="{y}" class="w"/>',
        f'<line x1="{x + 22}" y1="{y}" x2="{x + 58}" y2="{y - 18}" class="w"/>',
        f'<line x1="{x + 58}" y1="{y}" x2="{x + 80}" y2="{y}" class="w"/>',
        f'<line x1="{x + 58}" y1="{y - 8}" x2="{x + 58}" y2="{y}" class="w"/>',
        text(x + 40, y - 30, label, 22, "middle", "600"),
    ]


def lampe(x, y) -> list[str]:
    """Lampe (Kreis mit Kreuz) zentriert bei (x, y) in waagerechter Leitung."""
    r = 18
    d = r / math.sqrt(2)
    return [
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF" class="w"/>',
        f'<line x1="{x - d:.1f}" y1="{y - d:.1f}" x2="{x + d:.1f}" y2="{y + d:.1f}" class="w"/>',
        f'<line x1="{x - d:.1f}" y1="{y + d:.1f}" x2="{x + d:.1f}" y2="{y - d:.1f}" class="w"/>',
        text(x, y + 46, "Lampe y", 19, "middle"),
    ]


def schalter() -> str:
    W, H = 960, 330
    body = ['<style>.w { stroke: #1D1D1F; stroke-width: 2.5; fill: none; }</style>']
    # Reihenschaltung: +U — a — b — Lampe — 0 V
    y = 140
    body.append(text(30, 40, "Reihenschaltung: y = a · b", 22, "start", "600"))
    body.append(text(30, y + 6, "+U", 20, "start"))
    body.append(f'<line x1="66" y1="{y}" x2="90" y2="{y}" class="w"/>')
    body += schliesser(90, y, "a")
    body.append(f'<line x1="170" y1="{y}" x2="190" y2="{y}" class="w"/>')
    body += schliesser(190, y, "b")
    body.append(f'<line x1="270" y1="{y}" x2="322" y2="{y}" class="w"/>')
    body += lampe(340, y)
    body.append(f'<line x1="358" y1="{y}" x2="400" y2="{y}" class="w"/>')
    body.append(text(408, y + 6, "0 V", 20, "start"))
    # Parallelschaltung
    x0 = 520
    body.append(text(x0, 40, "Parallelschaltung: y = a + b", 22, "start", "600"))
    y1, y2 = 120, 220
    body.append(text(x0, (y1 + y2) / 2 + 6, "+U", 20, "start"))
    xs = x0 + 40
    body.append(f'<line x1="{xs}" y1="{(y1 + y2) / 2}" x2="{xs + 20}" y2="{(y1 + y2) / 2}" class="w"/>')
    body.append(f'<line x1="{xs + 20}" y1="{y1}" x2="{xs + 20}" y2="{y2}" class="w"/>')
    body.append(f'<circle cx="{xs + 20}" cy="{(y1 + y2) / 2}" r="4.5" fill="#1D1D1F"/>')
    for yy, lab in ((y1, "a"), (y2, "b")):
        body.append(f'<line x1="{xs + 20}" y1="{yy}" x2="{xs + 40}" y2="{yy}" class="w"/>')
        body += schliesser(xs + 40, yy, lab)
        body.append(f'<line x1="{xs + 120}" y1="{yy}" x2="{xs + 140}" y2="{yy}" class="w"/>')
    body.append(f'<line x1="{xs + 140}" y1="{y1}" x2="{xs + 140}" y2="{y2}" class="w"/>')
    ym = (y1 + y2) / 2
    body.append(f'<circle cx="{xs + 140}" cy="{ym}" r="4.5" fill="#1D1D1F"/>')
    body.append(f'<line x1="{xs + 140}" y1="{ym}" x2="{xs + 182}" y2="{ym}" class="w"/>')
    body += lampe(xs + 200, ym)
    body.append(f'<line x1="{xs + 218}" y1="{ym}" x2="{xs + 260}" y2="{ym}" class="w"/>')
    body.append(text(xs + 268, ym + 6, "0 V", 20, "start"))
    body.append(text(30, H - 20, "Schalter betätigt: 1, nicht betätigt: 0 · Lampe leuchtet: y = 1", 19, "start"))
    title = "Reihen- und Parallelschaltung zweier Schließer"
    desc = ("Links liegen die Schließer a und b in Reihe zwischen +U und der Lampe; die Lampe leuchtet nur, wenn "
            "beide betätigt sind (y = a · b). Rechts liegen a und b parallel; die Lampe leuchtet, wenn mindestens "
            "einer betätigt ist (y = a + b). Die Schalter sind in Ruhelage offen gezeichnet.")
    return svg(W, H, body, title, desc)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    files = {
        "t03_codescheibe_dual.svg": codescheibe(
            3, lambda k: k, True, "Codescheibe im Dualcode",
            "Kreisscheibe mit drei Spuren und acht Positionen 0 bis 7 im Uhrzeigersinn, Position 0 oben. "
            "Dunkle Felder bedeuten 1; innen das MSB, außen das LSB. Die Codewörter sind 000 bis 111 im Dualcode. "
            "Drei Schleifkontakte liegen auf der Grenze zwischen Position 3 (011) und Position 4 (100).", True),
        "t03_codescheibe_gray.svg": codescheibe(
            3, gray, True, "Codescheibe im Gray-Code",
            "Dieselbe Scheibe mit den Codewörtern 000, 001, 011, 010, 110, 111, 101, 100 im Gray-Code. "
            "An jeder Grenze zwischen benachbarten Positionen wechselt genau eine Spur zwischen hell und dunkel, "
            "auch zwischen Position 7 und Position 0.", True),
        "t03_codescheibe_4bit_vorlage.svg": codescheibe(
            4, gray, False, "Leere Codescheibe mit vier Spuren",
            "Kreisscheibe mit vier Spuren und sechzehn Positionen 0 bis 15 im Uhrzeigersinn, Position 0 oben; "
            "innen das MSB, außen das LSB. Alle Felder sind leer.", False),
        "t03_codescheibe_4bit_gray.svg": codescheibe(
            4, gray, True, "Codescheibe im 4-Bit-Gray-Code",
            "Kreisscheibe mit vier Spuren und sechzehn Positionen im 4-Bit-Gray-Code; dunkle Felder bedeuten 1. "
            "Zwischen benachbarten Positionen wechselt jeweils genau eine Spur.", False),
        "t03_hamming_venn.svg": hamming_venn(),
        "t03_hamming_wuerfel.svg": hamming_wuerfel(),
        "t03_schalter.svg": schalter(),
    }
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8", newline="\n")
        print("geschrieben:", OUT / name)


if __name__ == "__main__":
    main()
