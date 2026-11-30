#!/usr/bin/env python3
"""Erzeugt die Zahlenkreis-Abbildungen zu Termin 2 (Binäre Arithmetik & Codes).

Aufruf aus dem Repository-Stamm (nur Python-Standardbibliothek):

    python3 code/abbildungen/termin02_zahlenkreis.py

Ausgabe nach assets/images/:

- t02_zahlenkreis_vorzeichenlos.svg  4-Bit-Codes mit vorzeichenlosen Werten 0 ... 15;
                                      markiert ist die Übertragsgrenze zwischen 1111 und 0000.
- t02_zahlenkreis_zweierkomplement.svg  dieselben Codes mit Zweierkomplement-Werten -8 ... 7;
                                      markiert sind die Überlaufgrenze zwischen 0111 und 1000
                                      und die Übertragsgrenze zwischen 1111 und 0000.

Modell: Wortbreite n = 4, Code k = 0 ... 15 im Uhrzeigersinn, 0000 oben.
Vorzeichenloser Wert: k. Zweierkomplement-Wert: k für k < 8, k - 16 für k >= 8.
Eine Addition von +1 entspricht einem Schritt im Uhrzeigersinn (Rechnung modulo 16).
"""

from __future__ import annotations

import math
from pathlib import Path

from termin01_signale import ACCENT, LIGHT, LINE, OUT, svg, text

N_BITS = 4
CODES = 2 ** N_BITS
CX, CY, R = 500, 360, 220


def angle(k: float) -> float:
    """Winkel in Grad (SVG-Koordinaten): Code 0 oben, Zählrichtung im Uhrzeigersinn."""
    return -90 + k * 360 / CODES


def point(k: float, r: float) -> tuple[float, float]:
    a = math.radians(angle(k))
    return CX + r * math.cos(a), CY + r * math.sin(a)


def signed(k: int) -> int:
    return k - CODES if k >= CODES // 2 else k


def boundary(k_between: float, label: str, strong: bool, lx: float, ly: float, anchor: str) -> list[str]:
    """Radiale Grenzmarke zwischen zwei Codes mit Beschriftung außerhalb und Hinweislinie."""
    x1, y1 = point(k_between, R - 28)
    x2, y2 = point(k_between, R + 28)
    style = f'stroke="{ACCENT}" stroke-width="4"' if strong else f'stroke="{LINE}" stroke-width="3" stroke-dasharray="6 4"'
    hx = lx + (8 if anchor == "start" else -8)
    return [
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {style}/>',
        f'<line x1="{x2:.1f}" y1="{y2:.1f}" x2="{hx:.1f}" y2="{ly - 6:.1f}" stroke="{LINE}" stroke-width="1.5"/>',
        text(lx + (12 if anchor == "start" else -12), ly, label, 18, anchor, "600" if strong else "normal"),
    ]


def zahlenkreis(zweierkomplement: bool) -> str:
    W, H = 1000, 720
    body: list[str] = []
    if zweierkomplement:
        # negative Hälfte (Codes mit MSB = 1) hell hinterlegen
        a0, a1 = math.radians(angle(7.5)), math.radians(angle(15.5))
        r_out, r_in = R + 22, R - 22
        p = (f"M {CX + r_out * math.cos(a0):.1f} {CY + r_out * math.sin(a0):.1f} "
             f"A {r_out} {r_out} 0 0 1 {CX + r_out * math.cos(a1):.1f} {CY + r_out * math.sin(a1):.1f} "
             f"L {CX + r_in * math.cos(a1):.1f} {CY + r_in * math.sin(a1):.1f} "
             f"A {r_in} {r_in} 0 0 0 {CX + r_in * math.cos(a0):.1f} {CY + r_in * math.sin(a0):.1f} Z")
        body.append(f'<path d="{p}" fill="{LIGHT}" stroke="none"/>')
    body.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{LINE}" stroke-width="2.5"/>')
    for k in range(CODES):
        x, y = point(k, R)
        body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="#FFFFFF" stroke="{LINE}" stroke-width="2.5"/>')
        cx, cy = point(k, R + 58)
        body.append(text(cx, cy + 7, format(k, f"0{N_BITS}b"), 20, "middle"))
        vx, vy = point(k, R - 50)
        value = signed(k) if zweierkomplement else k
        label = f"{value:+d}".replace("-", "−") if zweierkomplement and value != 0 else str(value)
        body.append(text(vx, vy + 8, label, 22, "middle", "600"))
    # Zählrichtung (+1 im Uhrzeigersinn) als Bogenpfeil im Inneren
    ra = R - 105
    a_start, a_end = math.radians(angle(0.6)), math.radians(angle(2.4))
    xs, ys = CX + ra * math.cos(a_start), CY + ra * math.sin(a_start)
    xe, ye = CX + ra * math.cos(a_end), CY + ra * math.sin(a_end)
    body.append(f'<path d="M {xs:.1f} {ys:.1f} A {ra} {ra} 0 0 1 {xe:.1f} {ye:.1f}" fill="none" stroke="{LINE}" stroke-width="2.5"/>')
    t = math.radians(angle(2.4) + 90)   # Tangente in Zählrichtung
    ax, ay = math.cos(t), math.sin(t)
    nx, ny = -ay, ax
    tip = (xe + 12 * ax, ye + 12 * ay)
    body.append(f'<polygon points="{tip[0]:.1f},{tip[1]:.1f} {xe + 6 * nx:.1f},{ye + 6 * ny:.1f} {xe - 6 * nx:.1f},{ye - 6 * ny:.1f}" fill="{LINE}"/>')
    body.append(text(CX, CY - 10, "+1: ein Schritt", 18, "middle"))
    body.append(text(CX, CY + 16, "im Uhrzeigersinn", 18, "middle"))
    if zweierkomplement:
        body.append(text(CX, CY + 60, "grau hinterlegt: MSB = 1, negativ", 16, "middle"))
        body += boundary(15.5, "Übertrag (Carry)", False, CX - 170, 40, "end")
        body += boundary(7.5, "Überlauf (Overflow)", True, CX + 170, H - 30, "start")
        title = "Zahlenkreis mit 4 Bit im Zweierkomplement"
        desc = ("Die 16 Codes 0000 bis 1111 liegen im Uhrzeigersinn auf einem Kreis; innen stehen die "
                "Zweierkomplement-Werte von 0 bis +7 und von −8 bis −1. Zwischen 0111 und 1000 ist die "
                "Überlaufgrenze rot markiert, zwischen 1111 und 0000 die Übertragsgrenze gestrichelt.")
    else:
        body += boundary(15.5, "Übertrag (Carry)", True, CX - 170, 40, "end")
        title = "Zahlenkreis mit 4 Bit, vorzeichenlos"
        desc = ("Die 16 Codes 0000 bis 1111 liegen im Uhrzeigersinn auf einem Kreis; innen stehen die "
                "vorzeichenlosen Werte 0 bis 15. Zwischen 1111 und 0000 ist die Übertragsgrenze rot markiert.")
    body.append(text(10, H - 10, "außen: 4-Bit-Code, innen: Wert", 15, "start"))
    return svg(W, H, body, title, desc)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in {
        "t02_zahlenkreis_vorzeichenlos.svg": zahlenkreis(False),
        "t02_zahlenkreis_zweierkomplement.svg": zahlenkreis(True),
    }.items():
        (OUT / name).write_text(content, encoding="utf-8", newline="\n")
        print("geschrieben:", OUT / name)


if __name__ == "__main__":
    main()
