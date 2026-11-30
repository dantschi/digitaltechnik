#!/usr/bin/env python3
"""Erzeugt die berechneten Abbildungen zu Termin 1 (Einführung & Zahlensysteme).

Aufruf aus dem Repository-Stamm (nur Python-Standardbibliothek):

    python3 code/abbildungen/termin01_signale.py

Ausgabe nach assets/images/:

- t01_signalarten.svg      Vier Signalarten (zeit-/wertkontinuierlich bzw. -diskret)
- t01_aliasing.svg         9-kHz- und 1-kHz-Kosinus mit gemeinsamen Abtastwerten bei 10 kHz
- t01_quantisierung.svg    Quantisierungskennlinie (3 Bit, Delta = 0,25 V) und Quantisierungsfehler
- t01_pegel.svg            Logikpegel als Spannungsbereiche (schematisch, ohne Datenblattwerte)

Alle Kurven werden aus den unten dokumentierten Gleichungen berechnet. Die
Parameter sind didaktisch gewählte Beispielwerte; die Signalarten- und die
Pegelabbildung sind schematisch mit normierten Achsen.
"""

from __future__ import annotations

import math
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "assets" / "images"

TEXT = "#1D1D1F"     # Haupttext
LINE = "#656D76"     # tragende Linien, Achsen
ACCENT = "#E2001A"   # DHBW-Rot für Abtastwerte und Hervorhebungen
LIGHT = "#F5F5F7"    # Flächen

STYLE = f"""<style>
  text {{ font-family: Inter, 'Segoe UI', sans-serif; fill: {TEXT}; }}
  .axis {{ stroke: {LINE}; stroke-width: 2; fill: none; }}
  .grid {{ stroke: {LINE}; stroke-width: 1.5; stroke-dasharray: 1 6; stroke-linecap: round; fill: none; }}
  .curve {{ stroke: {TEXT}; stroke-width: 2.5; fill: none; }}
  .curve2 {{ stroke: {LINE}; stroke-width: 2.5; fill: none; stroke-dasharray: 10 6; }}
  .stem {{ stroke: {ACCENT}; stroke-width: 2; }}
  .dot {{ fill: {ACCENT}; stroke: {ACCENT}; }}
  .step {{ stroke: {ACCENT}; stroke-width: 2.5; fill: none; }}
  .panel {{ fill: #FFFFFF; stroke: {LINE}; stroke-width: 1.5; }}
</style>"""


def svg(width: int, height: int, body: list[str], title: str, desc: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img">\n'
        f"<title>{title}</title>\n<desc>{desc}</desc>\n{STYLE}\n"
        f'<rect x="0" y="0" width="{width}" height="{height}" fill="#FFFFFF"/>\n'
        + "\n".join(body)
        + "\n</svg>\n"
    )


def polyline(points, cls: str) -> str:
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polyline class="{cls}" points="{pts}"/>'


def text(x, y, s, size=20, anchor="start", weight="normal", extra="") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{weight}" {extra}>{s}</text>')


def sub(base: str, index: str, rest: str = "") -> str:
    """Formelzeichen mit tiefgestelltem Index als SVG-Textfragment (für rsvg und Browser)."""
    gap = ' dx="5"' if rest.startswith(" ") else ""
    return f'{base}<tspan dy="5" font-size="0.72em">{index}</tspan><tspan dy="-5"{gap}>{rest.lstrip()}</tspan>'


def arrow_axes(x0, y0, w, h, xlabel, ylabel) -> list[str]:
    """Achsen mit Pfeilspitzen; (x0, y0) ist der Ursprung unten links."""
    return [
        f'<line class="axis" x1="{x0}" y1="{y0}" x2="{x0 + w}" y2="{y0}"/>',
        f'<polygon points="{x0 + w + 10},{y0} {x0 + w},{y0 - 5} {x0 + w},{y0 + 5}" fill="{LINE}"/>',
        f'<line class="axis" x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 - h}"/>',
        f'<polygon points="{x0},{y0 - h - 10} {x0 - 5},{y0 - h} {x0 + 5},{y0 - h}" fill="{LINE}"/>',
        text(x0 + w + 4, y0 + 26, xlabel, 18, "end"),
        text(x0 + 8, y0 - h - 4, ylabel, 18),
    ]


# ---------------------------------------------------------------------------
# 1) Signalarten: x(t) = 0,5 + 0,3 sin(2 pi t) + 0,12 sin(4 pi t + 0,8), t in [0; 1,2]
#    Abtastung: t_k = k * 0,1; Quantisierung: 8 Stufen im Abstand 1/8 (Rundung).
# ---------------------------------------------------------------------------
def signal(t: float) -> float:
    return 0.5 + 0.3 * math.sin(2 * math.pi * t) + 0.12 * math.sin(4 * math.pi * t + 0.8)


def quant(v: float, delta: float = 0.125) -> float:
    return delta * round(v / delta)


def signalarten() -> str:
    W, H = 1000, 625
    pw, ph = 400, 190           # Plotfläche je Feld
    t_max = 1.2
    body: list[str] = []
    titles = [
        ("zeitkontinuierlich, wertkontinuierlich", "analoges Signal"),
        ("zeitdiskret, wertkontinuierlich", "abgetastetes Signal"),
        ("zeitkontinuierlich, wertdiskret", "quantisiertes Signal"),
        ("zeitdiskret, wertdiskret", "digitales Signal"),
    ]
    origins = [(70, 255), (570, 255), (70, 555), (570, 555)]
    for idx, ((t1, t2), (ox, oy)) in enumerate(zip(titles, origins)):
        body.append(text(ox - 40, oy - ph - 40, f"{idx + 1}) {t2}", 21, weight="600"))
        body.append(text(ox - 40, oy - ph - 16, t1, 17))
        body += arrow_axes(ox, oy, pw, ph - 10, "t", "x")

        def X(t):
            return ox + t / t_max * pw

        def Y(v):
            return oy - v * (ph - 20)

        if idx in (2, 3):  # Quantisierungsstufen andeuten
            for lev in range(1, 8):
                y = Y(lev * 0.125)
                body.append(f'<line class="grid" x1="{ox}" y1="{y:.1f}" x2="{ox + pw}" y2="{y:.1f}"/>')
        ts = [i * t_max / 400 for i in range(401)]
        if idx == 0:
            body.append(polyline([(X(t), Y(signal(t))) for t in ts], "curve"))
        elif idx == 1:
            body.append(polyline([(X(t), Y(signal(t))) for t in ts], "curve2"))
            for k in range(13):
                t = k * 0.1
                body.append(f'<line class="stem" x1="{X(t):.1f}" y1="{oy}" x2="{X(t):.1f}" y2="{Y(signal(t)):.1f}"/>')
                body.append(f'<circle class="dot" cx="{X(t):.1f}" cy="{Y(signal(t)):.1f}" r="5"/>')
        elif idx == 2:
            body.append(polyline([(X(t), Y(signal(t))) for t in ts], "curve2"))
            pts = []
            prev = None
            for t in ts:
                q = quant(signal(t))
                if prev is not None and q != prev:
                    pts.append((X(t), Y(prev)))
                pts.append((X(t), Y(q)))
                prev = q
            body.append(polyline(pts, "step"))
        else:
            body.append(polyline([(X(t), Y(signal(t))) for t in ts], "curve2"))
            for k in range(13):
                t = k * 0.1
                q = quant(signal(t))
                body.append(f'<line class="stem" x1="{X(t):.1f}" y1="{oy}" x2="{X(t):.1f}" y2="{Y(q):.1f}"/>')
                body.append(f'<circle class="dot" cx="{X(t):.1f}" cy="{Y(q):.1f}" r="5"/>')
    body.append(text(W - 10, H - 8, "Schematisch, normierte Achsen; gestrichelt: analoges Ausgangssignal; gepunktet: Quantisierungsstufen", 15, "end"))
    return svg(W, H, body, "Vier Signalarten",
               "Ein Signal als analoger Verlauf, als Folge von Abtastwerten, als stufenförmig quantisierter "
               "Verlauf und als Folge quantisierter Abtastwerte.")


# ---------------------------------------------------------------------------
# 2) Aliasing: x1(t) = cos(2 pi 9 kHz t), x2(t) = cos(2 pi 1 kHz t), f_s = 10 kHz.
#    Bei t_k = k / f_s gilt cos(2 pi 0,9 k) = cos(2 pi 0,1 k): identische Abtastwerte.
# ---------------------------------------------------------------------------
def aliasing() -> str:
    W, H = 1000, 500
    ox, oy, pw, ph = 90, 215, 840, 170   # Nulllinie in der Mitte
    t_max = 2.0   # ms
    body: list[str] = []

    def X(t_ms):
        return ox + t_ms / t_max * pw

    def Y(v):
        return oy - v * ph * 0.95

    body.append(f'<line class="axis" x1="{ox}" y1="{oy}" x2="{ox + pw}" y2="{oy}"/>')
    body.append(f'<polygon points="{ox + pw + 10},{oy} {ox + pw},{oy - 5} {ox + pw},{oy + 5}" fill="{LINE}"/>')
    body.append(f'<line class="axis" x1="{ox}" y1="{Y(-1) + 22:.1f}" x2="{ox}" y2="{oy - ph - 5}"/>')
    body.append(f'<polygon points="{ox},{oy - ph - 15} {ox - 5},{oy - ph - 5} {ox + 5},{oy - ph - 5}" fill="{LINE}"/>')
    for v, lab in ((1, "1"), (0, "0"), (-1, "−1")):
        body.append(f'<line class="axis" x1="{ox - 6}" y1="{Y(v):.1f}" x2="{ox}" y2="{Y(v):.1f}"/>')
        body.append(text(ox - 12, Y(v) + 6, lab, 17, "end"))
    yb = Y(-1) + 22   # Zeitachse unterhalb des Signalbereichs
    body.append(f'<line class="axis" x1="{ox}" y1="{yb:.1f}" x2="{ox + pw}" y2="{yb:.1f}"/>')
    body.append(f'<polygon points="{ox + pw + 10},{yb:.1f} {ox + pw},{yb - 5:.1f} {ox + pw},{yb + 5:.1f}" fill="{LINE}"/>')
    for tm in (0.0, 0.5, 1.0, 1.5, 2.0):
        body.append(f'<line class="axis" x1="{X(tm):.1f}" y1="{yb:.1f}" x2="{X(tm):.1f}" y2="{yb + 6:.1f}"/>')
        body.append(text(X(tm), yb + 26, f"{tm:.1f}".replace(".", ","), 17, "middle"))
    body.append(text(ox + pw + 4, yb + 50, "Zeit t in ms", 18, "end"))
    body.append(text(ox + 10, oy - ph - 12, "x(t) (normiert)", 18))
    ts = [i * t_max / 2000 for i in range(2001)]
    body.append(polyline([(X(t), Y(math.cos(2 * math.pi * 9 * t))) for t in ts], "curve"))
    body.append(polyline([(X(t), Y(math.cos(2 * math.pi * 1 * t))) for t in ts], "curve2"))
    for k in range(21):
        t = k * 0.1
        v = math.cos(2 * math.pi * 9 * t)
        assert abs(v - math.cos(2 * math.pi * 1 * t)) < 1e-9
        body.append(f'<circle class="dot" cx="{X(t):.1f}" cy="{Y(v):.1f}" r="6"/>')
    # Legende
    ly = H - 22
    body.append(f'<line class="curve" x1="90" y1="{ly - 6}" x2="140" y2="{ly - 6}"/>')
    body.append(text(150, ly, "Signal mit 9 kHz", 17))
    body.append(f'<line class="curve2" x1="340" y1="{ly - 6}" x2="390" y2="{ly - 6}"/>')
    body.append(text(400, ly, "Signal mit 1 kHz (Alias)", 17))
    body.append(f'<circle class="dot" cx="650" cy="{ly - 6}" r="6"/>')
    body.append(text(665, ly, f"Abtastwerte bei {sub('f', 's', ' = 10 kHz')}", 17))
    return svg(W, H, body, "Aliasing bei der Abtastung",
               "Ein Kosinus mit 9 kHz und ein Kosinus mit 1 kHz liefern bei Abtastung mit 10 kHz "
               "dieselben Abtastwerte.")


# ---------------------------------------------------------------------------
# 3) Quantisierung: 3 Bit, Delta = 0,25 V, Werte u_q = k * Delta, k = 0 ... 7,
#    Rundung auf den nächstgelegenen Wert; Fehler e = u_q - u im Bereich [-Delta/2; +Delta/2].
# ---------------------------------------------------------------------------
def quantisierung() -> str:
    W, H = 1000, 640
    delta = 0.25
    u_max = 7 * delta + delta / 2     # 1,875 V: oberhalb beginnt die Übersteuerung
    body: list[str] = []
    # oberes Diagramm: Kennlinie
    ox, oy, pw, ph = 110, 360, 700, 310

    def X(u):
        return ox + u / 2.0 * pw

    def Y(v):
        return oy - v / 2.0 * ph

    body += arrow_axes(ox, oy, pw + 20, ph + 10, "u in V", sub("u", "q", " in V"))
    for k in range(8):
        body.append(f'<line class="axis" x1="{ox - 6}" y1="{Y(k * delta):.1f}" x2="{ox}" y2="{Y(k * delta):.1f}"/>')
        body.append(text(ox - 12, Y(k * delta) + 6, f"{k * delta:.2f}".replace(".", ","), 16, "end"))
        body.append(text(ox + pw + 60, Y(k * delta) + 6, format(k, "03b"), 16))
    body.append(text(ox + pw + 60, Y(8 * delta) + 0, "Code", 16, weight="600"))
    for u in (0.5, 1.0, 1.5):
        body.append(f'<line class="axis" x1="{X(u):.1f}" y1="{oy}" x2="{X(u):.1f}" y2="{oy + 6}"/>')
        body.append(text(X(u), oy + 24, f"{u:.1f}".replace(".", ","), 16, "middle"))
    us = [i * u_max / 2000 for i in range(2001)]
    body.append(polyline([(X(u), Y(u)) for u in us], "curve2"))
    pts, prev = [], None
    for u in us:
        q = delta * min(7, round(u / delta))
        if prev is not None and q != prev:
            pts.append((X(u), Y(prev)))
        pts.append((X(u), Y(q)))
        prev = q
    body.append(polyline(pts, "step"))
    # unteres Diagramm: Fehler
    ox2, oy2, ph2 = 110, 545, 70     # Nulllinie

    def Ye(e):
        return oy2 - e / (delta / 2) * ph2

    body.append(f'<line class="axis" x1="{ox2}" y1="{oy2}" x2="{ox2 + pw + 20}" y2="{oy2}"/>')
    body.append(f'<polygon points="{ox2 + pw + 30},{oy2} {ox2 + pw + 20},{oy2 - 5} {ox2 + pw + 20},{oy2 + 5}" fill="{LINE}"/>')
    body.append(f'<line class="axis" x1="{ox2}" y1="{oy2 + ph2 + 10}" x2="{ox2}" y2="{oy2 - ph2 - 20}"/>')
    for e, lab in ((delta / 2, "+125"), (0, "0"), (-delta / 2, "−125")):
        body.append(f'<line class="grid" x1="{ox2}" y1="{Ye(e):.1f}" x2="{ox2 + pw}" y2="{Ye(e):.1f}"/>')
        body.append(text(ox2 - 12, Ye(e) + 6, lab, 16, "end"))
    body.append(text(ox2 + 8, oy2 - ph2 - 26, f"Quantisierungsfehler e = {sub('u', 'q', ' − u in mV')}", 16))
    body.append(text(ox2 + pw + 24, oy2 + 30, "u in V", 18, "end"))
    for u in (0.5, 1.0, 1.5):
        body.append(f'<line class="axis" x1="{X(u):.1f}" y1="{oy2}" x2="{X(u):.1f}" y2="{oy2 + 6}"/>')
    pts, prev = [], None
    for u in us:
        q = delta * min(7, round(u / delta))
        e = q - u
        assert abs(e) <= delta / 2 + 1e-12
        if prev is not None and q != prev:
            pts.append(None)
        pts.append((X(u), Ye(e)))
        prev = q
    seg: list = []
    for p in pts + [None]:
        if p is None:
            if seg:
                body.append(polyline(seg, "curve"))
            seg = []
        else:
            seg.append(p)
    body.append(text(W - 10, H - 8, f"Beispiel: 3 Bit, Stufenbreite Δ = 0,25 V, Rundung; gestrichelt: ideale Gerade {sub('u', 'q', ' = u')}", 15, "end"))
    return svg(W, H, body, "Quantisierungskennlinie und Quantisierungsfehler",
               "Treppenförmige Kennlinie eines 3-Bit-Quantisierers mit Stufenbreite 0,25 V und darunter der "
               "sägezahnförmige Quantisierungsfehler zwischen minus 125 und plus 125 Millivolt.")


# ---------------------------------------------------------------------------
# 4) Logikpegel (schematisch): Bereiche L, undefiniert, H; Beispielsignal mit Störung.
# ---------------------------------------------------------------------------
def pegel() -> str:
    W, H = 1000, 420
    ox, oy, ph = 130, 360, 300
    body: list[str] = []
    bands = [(0.0, 0.3, "L-Bereich", "Zustand 0"), (0.3, 0.7, "undefiniert", ""), (0.7, 1.0, "H-Bereich", "Zustand 1")]

    def Y(v):
        return oy - v * ph

    for lo, hi, lab, state in bands:
        fill = LIGHT if lab != "undefiniert" else "#FFFFFF"
        body.append(f'<rect x="{ox}" y="{Y(hi):.1f}" width="800" height="{(hi - lo) * ph:.1f}" fill="{fill}" '
                    f'stroke="{LINE}" stroke-width="1.5"' + (' stroke-dasharray="6 6"' if lab == "undefiniert" else "") + "/>")
        body.append(text(ox + 555, Y((lo + hi) / 2) + 7, lab + (f" → {state}" if state else ""), 18, "start",
                         weight="600" if state else "normal"))
    body.append(f'<line class="axis" x1="{ox}" y1="{oy}" x2="{ox}" y2="{Y(1.08):.1f}"/>')
    body.append(f'<polygon points="{ox},{Y(1.08) - 10:.1f} {ox - 5},{Y(1.08):.1f} {ox + 5},{Y(1.08):.1f}" fill="{LINE}"/>')
    body.append(text(ox - 12, Y(0) + 6, "0 V", 17, "end"))
    body.append(text(ox - 12, Y(1.0) + 6, sub("U", "B"), 17, "end"))
    body.append(text(ox + 10, Y(1.08) - 4, "Spannung u", 18))
    bits = [0, 1, 1, 0, 1]
    pts = []
    for i, b in enumerate(bits):
        for j in range(41):
            x = ox + 30 + i * 105 + j * 105 / 40
            noise = 0.05 * math.sin(2 * math.pi * (i * 40 + j) / 7.3) + 0.03 * math.sin(2 * math.pi * (i * 40 + j) / 3.1)
            v = (0.12 if b == 0 else 0.88) + noise
            pts.append((x, Y(v)))
    body.append(polyline(pts, "step"))
    for i, b in enumerate(bits):
        body.append(text(ox + 30 + i * 105 + 52, Y(1.0) - 10, str(b), 20, "middle", "600"))
    body.append(text(W - 10, H - 8, f"Schematisch: Bereichsgrenzen hängen von Logikfamilie und Versorgungsspannung {sub('U', 'B', ' ab (Datenblatt)')}", 15, "end"))
    return svg(W, H, body, "Logikpegel als Spannungsbereiche",
               "Ein gestörtes Spannungssignal bleibt innerhalb des L- bzw. H-Bereichs und wird daher als Folge "
               "0 1 1 0 1 erkannt; zwischen beiden Bereichen liegt ein undefinierter Bereich.")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    files = {
        "t01_signalarten.svg": signalarten(),
        "t01_aliasing.svg": aliasing(),
        "t01_quantisierung.svg": quantisierung(),
        "t01_pegel.svg": pegel(),
    }
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8", newline="\n")
        print("geschrieben:", OUT / name)


if __name__ == "__main__":
    main()
