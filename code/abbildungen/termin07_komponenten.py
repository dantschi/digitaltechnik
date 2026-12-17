#!/usr/bin/env python3
"""Erzeugt die Abbildungen zu Termin 7 (Kombinatorische Schaltungskomponenten II).

Aufruf aus dem Repository-Stamm (nur Python-Standardbibliothek):

    python3 code/abbildungen/termin07_komponenten.py

Ausgabe nach assets/images/ (Folien: t07_*; Übungsblatt 7: t07_lab_*):

- t07_7seg_e.svg           7-Segment-Anzeige mit den Segmentnamen a–g, Segment e hervorgehoben
- t07_7seg_ziffern.svg     die Ziffern 0–9 in der Kursdarstellung (6 und 9 mit Querstrich, 7 ohne f)
- t07_mux2.svg             2-zu-1-Multiplexer aus zwei UND-Gattern und einem ODER-Gatter
- t07_mux4.svg             4-zu-1-Multiplexer als Baustein
- t07_mux_baum.svg         4-zu-1-Multiplexer aus drei 2-zu-1-Multiplexern
- t07_mux8_mehrheit.svg    Mehrheitsentscheid mit einem 8-zu-1-Multiplexer (Konstanten an den Dateneingängen)
- t07_mux4_mehrheit.svg    Mehrheitsentscheid mit einem 4-zu-1-Multiplexer (c an den Dateneingängen)
- t07_demux4.svg           1-zu-4-Demultiplexer als Baustein
- t07_decoder2.svg         2-zu-4-Decoder aus vier UND-Gattern
- t07_7seg_decoder.svg     BCD-zu-7-Segment-Decoder mit Anzeige, Beispiel Ziffer 3
- t07_kv_segment_e.svg     KV-Diagramm von Segment e mit Don't-Cares
- t07_lab_a2_decoder_en.svg  Musterlösung Aufgabe 2 b: 2-zu-4-Decoder mit Freigabeeingang
- t07_lab_a3_kv.svg        Musterlösung Aufgabe 3: KV-Diagramme von Segment f mit und ohne Don't-Cares
- t07_lab_a5_3zu8.svg      Musterlösung Aufgabe 5 a: 3-zu-8-Decoder aus zwei 2-zu-4-Decodern

Gatterschaltungen verwenden die Schaltzeichen nach IEC 60617 und die Prüfung aus
termin04_gatter.py (Verbindungsliste aus der Geometrie, Simulation über alle
Eingangsbelegungen). Blockschaltbilder prüft check_geometry aus termin06_addierer.py
(orthogonale Leitungen, keine Leitung durch einen Block, Anschlüsse auf dem Blockrand);
ihre Funktion wird zusätzlich als Netzliste über alle Eingangsbelegungen simuliert.
Multiplexer, Demultiplexer und Decoder sind als vereinfachte Blöcke mit dem
Kennzeichen MUX und DEMUX bzw. der Aufschrift Decoder gezeichnet; die Abhängigkeitsnotation der Norm
(etwa „G 0/3“ an den Steuereingängen) ist weggelassen und in den Notizen erläutert.
Die KV-Diagramme prüft das Werkzeug aus termin05_kv.py (zulässige Blöcke, minimale
Kosten). Die Segmentbelegung der Ziffern ist die Kursfestlegung SEGMENTE; die
Darstellung der Ziffern wird aus derselben Tabelle erzeugt.
"""

from __future__ import annotations

import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import termin04_gatter as gt  # noqa: E402  (Gatter, Verbindungsprüfung, Simulation)
import termin05_kv as kv  # noqa: E402  (KV-Diagramme mit Prüfung)
import termin06_addierer as t6  # noqa: E402  (Blockschaltbilder, Beschriftungen)
from termin06_addierer import Box, BlockFig, name, text  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "assets" / "images"

TEXT, LINE, RED = t6.TEXT, t6.LINE, t6.RED
SEG_AUS = "#E8E8ED"       # nicht leuchtendes Segment (nur Orientierung, trägt keine Information allein)
SEG_RAND = "#8E8E93"      # Kontur der Segmente in der beschrifteten Darstellung

# Kursfestlegung: leuchtende Segmente je Ziffer (6 mit a, 7 ohne f, 9 mit d)
SEGMENTE = {0: "abcdef", 1: "bc", 2: "abdeg", 3: "abcdg", 4: "bcfg", 5: "acdfg",
            6: "acdefg", 7: "abc", 8: "abcdefg", 9: "abcdfg"}


def mehrheit(a: int, b: int, c: int) -> int:
    return int(a + b + c >= 2)


# ---------------------------------------------------------------------------
# 7-Segment-Anzeige
# ---------------------------------------------------------------------------
def segment_polygone(x0: float, y0: float, w: float, h: float, t: float, g: float = 3.0) -> dict[str, str]:
    """Sechseckige Segmente einer Ziffer im Rechteck (x0, y0, w, h) mit Segmentdicke t."""
    L, R = x0 + t / 2, x0 + w - t / 2
    T, M, B = y0 + t / 2, y0 + h / 2, y0 + h - t / 2

    def waag(y):
        return [(L + g, y), (L + g + t / 2, y - t / 2), (R - g - t / 2, y - t / 2), (R - g, y),
                (R - g - t / 2, y + t / 2), (L + g + t / 2, y + t / 2)]

    def senk(x, y1, y2):
        return [(x, y1 + g), (x + t / 2, y1 + g + t / 2), (x + t / 2, y2 - g - t / 2), (x, y2 - g),
                (x - t / 2, y2 - g - t / 2), (x - t / 2, y1 + g + t / 2)]

    pts = {"a": waag(T), "g": waag(M), "d": waag(B), "f": senk(L, T, M), "b": senk(R, T, M),
           "e": senk(L, M, B), "c": senk(R, M, B)}
    return {k: " ".join(f"{x:.1f},{y:.1f}" for x, y in v) for k, v in pts.items()}


def ziffer_svg(x0, y0, w, h, t, an: str, farbe_an=TEXT, kontur=False, rot: str = "") -> list[str]:
    out = []
    for s, p in segment_polygone(x0, y0, w, h, t).items():
        fill = RED if s in rot else (farbe_an if s in an else SEG_AUS)
        stroke = f' stroke="{SEG_RAND}" stroke-width="1.5"' if kontur and s not in rot else ""
        out.append(f'<polygon points="{p}" fill="{fill}"{stroke}/>')
    return out


def svg_datei(width, height, title, desc, body) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img">\n<title>{title}</title>\n<desc>{desc}</desc>\n'
            f'{t6.BLOCK_STYLE}\n<rect x="0" y="0" width="{width}" height="{height}" fill="#FFFFFF"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def sieben_segment_e() -> str:
    w, h, t, x0, y0 = 170, 300, 26, 95, 40
    body = ziffer_svg(x0, y0, w, h, t, an="", kontur=True, rot="e")
    L, R = x0 + t / 2, x0 + w - t / 2
    T, M, B = y0 + t / 2, y0 + h / 2, y0 + h - t / 2
    lab = [("a", (L + R) / 2, T - 22, "middle"), ("b", R + 30, (T + M) / 2 + 8, "start"),
           ("c", R + 30, (M + B) / 2 + 8, "start"), ("d", (L + R) / 2, B + 44, "middle"),
           ("e", L - 30, (M + B) / 2 + 8, "end"), ("f", L - 30, (T + M) / 2 + 8, "end"),
           ("g", (L + R) / 2, M - 24, "middle")]
    for s, x, y, anc in lab:
        body.append(text(x, y, s, 26, anchor=anc, cls="val" if s == "e" else None))
    return svg_datei(360, 400, "7-Segment-Anzeige mit Segmentnamen",
                     "Eine Ziffer aus sieben länglichen Segmenten: a oben, b oben rechts, c unten rechts, d unten, "
                     "e unten links, f oben links, g in der Mitte. Segment e unten links ist rot hervorgehoben.", body)


def ziffern() -> str:
    w, h, t, gap = 72, 130, 15, 46
    body = []
    for z in range(10):
        x0 = 30 + z * (w + gap)
        body += ziffer_svg(x0, 24, w, h, t, an=SEGMENTE[z])
        body.append(text(x0 + w / 2, 196, str(z), 26))
        body.append(text(x0 + w / 2, 226, format(z, "04b"), 18, weight="normal", cls="sec"))
    beschr = "; ".join(f"{z}: {', '.join(SEGMENTE[z])}" for z in range(10))
    return svg_datei(30 + 10 * w + 9 * gap + 30, 244, "Die Ziffern 0 bis 9 auf der 7-Segment-Anzeige",
                     "Zehn Ziffern nebeneinander; leuchtende Segmente dunkel, dunkle Segmente hellgrau. Unter jeder "
                     "Ziffer ihr Wert und ihr BCD-Code. Leuchtende Segmente je Ziffer: " + beschr + ".", body)


# ---------------------------------------------------------------------------
# Gatterschaltungen
# ---------------------------------------------------------------------------
term = t6.term


def mux2() -> gt.Figure:
    f = gt.Figure(640, 280, "2-zu-1-Multiplexer aus Gattern",
                  "Schaltung mit den Eingängen d0, s und d1 links. Ein oberes UND-Gatter verknüpft d0 mit s, wobei "
                  "der Eingang für s einen Negationskreis trägt; ein unteres UND-Gatter verknüpft s mit d1. Ein "
                  "ODER-Gatter fasst beide Ausgänge zum Ausgang y zusammen. Die Leitung s verzweigt an einem Punkt "
                  "zu beiden UND-Gattern.")
    u0 = gt.Gate("U0", 280, 40, "&", ["d0", "s"], neg_in=(1,))
    u1 = gt.Gate("U1", 280, 160, "&", ["s", "d1"])
    o = gt.Gate("O", 440, 110, "≥1", ["p", "q"])
    f.gates += [u0, u1, o]
    term(f, "d0", 60, 60)
    term(f, "s", 60, 140)
    term(f, "d1", 60, 220)
    term(f, "y", 560, 150, False)
    f.wire((60, 60), u0.in_pin(0))
    f.wire((60, 140), (190, 140))
    f.wire((190, 140), (190, u0.in_pin(1)[1]), u0.in_pin(1))
    f.wire((190, 140), (190, 180), u1.in_pin(0))
    f.dot(190, 140)
    f.wire((60, 220), u1.in_pin(1))
    f.wire(u0.out_pin, (390, 80), (390, 130), o.in_pin(0))
    f.wire(u1.out_pin, (390, 200), (390, 170), o.in_pin(1))
    f.wire(o.out_pin, (560, 150))
    f.labels += [text(48, 68, name("d", "0"), anchor="end"), text(48, 148, "s", anchor="end"),
                 text(48, 228, name("d", "1"), anchor="end"), text(572, 158, "y", anchor="start")]
    f.expect = {"y": lambda e: e["d1"] if e["s"] else e["d0"]}
    return f


def decoder2() -> gt.Figure:
    f = gt.Figure(620, 490, "2-zu-4-Decoder aus Gattern",
                  "Zwei Eingänge x1 und x0 kommen von oben als senkrechte Leitungen. Vier UND-Gatter untereinander "
                  "erhalten jeweils x1 am oberen und x0 am unteren Eingang; Negationskreise an den Eingängen stehen "
                  "dort, wo die Variable im zugehörigen Code 0 ist. Von oben nach unten: y0 mit beiden Eingängen "
                  "negiert (Code 00), y1 mit negiertem x1 (Code 01), y2 mit negiertem x0 (Code 10), y3 ohne "
                  "Negation (Code 11). Punkte markieren die Abzweigungen; die Leitungen von x0 kreuzen die "
                  "senkrechte Leitung von x1 ohne Verbindung.")
    xr1, xr0 = 190, 130
    gates = []
    for k in range(4):
        neg = tuple(i for i, bit in enumerate(((k >> 1) & 1, k & 1)) if bit == 0)
        g = gt.Gate(f"U{k}", 290, 70 + k * 100, "&", ["x1", "x0"], neg_in=neg)
        gates.append(g)
    f.gates += gates
    term(f, "x1", xr1, 42)
    term(f, "x0", xr0, 42)
    last1, last0 = gates[-1].in_pin(0), gates[-1].in_pin(1)
    f.wire((xr1, 42), (xr1, last1[1]), last1)
    f.wire((xr0, 42), (xr0, last0[1]), last0)
    for g in gates[:-1]:
        p1, p0 = g.in_pin(0), g.in_pin(1)
        f.wire((xr1, p1[1]), p1)
        f.dot(xr1, p1[1])
        f.wire((xr0, p0[1]), p0)
        f.dot(xr0, p0[1])
    for k, g in enumerate(gates):
        y = g.out_pin[1]
        term(f, f"y{k}", 430, y, False)
        f.wire(g.out_pin, (430, y))
        f.labels += [text(442, y + 8, name("y", str(k)), anchor="start"),
                     text(482, y + 8, f"(Code {k >> 1}{k & 1})", 19, anchor="start", weight="normal", cls="sec")]
    f.labels += [text(xr1, 32, name("x", "1")), text(xr0, 32, name("x", "0"))]
    f.expect = {f"y{k}": (lambda e, k=k: e["x1"] == bool(k >> 1) and e["x0"] == bool(k & 1)) for k in range(4)}
    return f


def decoder2_en() -> gt.Figure:
    f = gt.Figure(660, 640, "2-zu-4-Decoder mit Freigabeeingang",
                  "Drei Eingänge EN, x1 und x0 kommen von oben als senkrechte Leitungen. Vier UND-Gatter mit je drei "
                  "Eingängen untereinander erhalten EN, x1 und x0; Negationskreise stehen an den Eingängen x1 bzw. x0, "
                  "wenn die Variable im zugehörigen Code 0 ist. Ausgänge von oben nach unten y0 bis y3. Punkte "
                  "markieren die Abzweigungen, Kreuzungen ohne Punkt sind nicht verbunden.")
    xs = {"EN": 210, "x1": 160, "x0": 110}
    gates = []
    for k in range(4):
        neg = tuple(i + 1 for i, bit in enumerate(((k >> 1) & 1, k & 1)) if bit == 0)
        gates.append(gt.Gate(f"U{k}", 300, 70 + k * 140, "&", ["EN", "x1", "x0"], neg_in=neg))
    f.gates += gates
    for j, (n, x) in enumerate(xs.items()):
        term(f, n, x, 46)
        last = gates[-1].in_pin(j)
        f.wire((x, 46), (x, last[1]), last)
        for g in gates[:-1]:
            p = g.in_pin(j)
            f.wire((x, p[1]), p)
            f.dot(x, p[1])
    for k, g in enumerate(gates):
        y = g.out_pin[1]
        term(f, f"y{k}", 450, y, False)
        f.wire(g.out_pin, (450, y))
        f.labels.append(text(462, y + 8, name("y", str(k)), anchor="start"))
    f.labels += [text(xs["EN"], 36, "EN", 20), text(xs["x1"], 36, name("x", "1")), text(xs["x0"], 36, name("x", "0"))]
    f.expect = {f"y{k}": (lambda e, k=k: e["EN"] and e["x1"] == bool(k >> 1) and e["x0"] == bool(k & 1))
                for k in range(4)}
    return f


# ---------------------------------------------------------------------------
# Blockschaltbilder
# ---------------------------------------------------------------------------
def block(f: BlockFig, nm: str, x, y, w, h, kennz: str, size=24) -> Box:
    b = Box(nm, x, y, w, h, [])
    f.boxes.append(b)
    f.labels.append(text(x + w / 2, y + 30, kennz, size))
    return b


def pin_in(f: BlockFig, b: Box, y: float, x_from: float, innen: str = "", aussen: str = "", size=20):
    """Eingang links am Block b in Höhe y mit Leitung von x_from."""
    f.wire((x_from, y), (b.x, y))
    f.pins.append((b.name, (b.x, y)))
    if innen:
        f.labels.append(text(b.x + 10, y + 7, innen, size, anchor="start", weight="normal"))
    if aussen:
        f.labels.append(text(x_from - 10, y + 8, aussen, anchor="end"))


def pin_out(f: BlockFig, b: Box, y: float, x_to: float, innen: str = "", aussen: str = "", size=20):
    f.wire((b.x + b.w, y), (x_to, y))
    f.pins.append((b.name, (b.x + b.w, y)))
    if innen:
        f.labels.append(text(b.x + b.w - 10, y + 7, innen, size, anchor="end", weight="normal"))
    if aussen:
        f.labels.append(text(x_to + 10, y + 8, aussen, anchor="start"))


def pin_unten(f: BlockFig, b: Box, x: float, y_from: float, innen: str = "", aussen: str = "", size=20):
    f.wire((x, y_from), (x, b.y + b.h))
    f.pins.append((b.name, (x, b.y + b.h)))
    if innen:
        f.labels.append(text(x, b.y + b.h - 10, innen, size, weight="normal"))
    if aussen:
        f.labels.append(text(x, y_from + 26, aussen))


def mux4() -> BlockFig:
    f = BlockFig(540, 400, "4-zu-1-Multiplexer",
                 "Rechteckiger Baustein mit dem Kennzeichen MUX. Links vier Dateneingänge d0 bis d3, innen mit 0 bis 3 "
                 "nummeriert. Unten zwei Steuereingänge s1 und s0, innen mit ihren Stellenwerten 2 und 1 bezeichnet. "
                 "Rechts der Ausgang y.")
    b = block(f, "M", 190, 40, 160, 270, "MUX")
    for i in range(4):
        pin_in(f, b, 100 + 50 * i, 90, str(i), name("d", str(i)))
    pin_unten(f, b, 245, 360, "2", name("s", "1"))
    pin_unten(f, b, 295, 360, "1", name("s", "0"))
    pin_out(f, b, 175, 440, "", "y")
    return f


def mux_baum() -> BlockFig:
    f = BlockFig(760, 500, "4-zu-1-Multiplexer aus drei 2-zu-1-Multiplexern",
                 "Drei Bausteine mit dem Kennzeichen MUX. Links oben ein 2-zu-1-Multiplexer für d0 und d1, links "
                 "unten einer für d2 und d3; beide werden über ihren Steuereingang unten von s0 gesteuert, das an "
                 "einem Punkt verzweigt. Rechts ein dritter 2-zu-1-Multiplexer, der zwischen den Ausgängen der beiden "
                 "ersten wählt; sein Steuereingang ist s1. Sein Ausgang ist y.")
    m1 = block(f, "M1", 200, 30, 120, 140, "MUX", 22)
    m2 = block(f, "M2", 200, 250, 120, 140, "MUX", 22)
    m3 = block(f, "M3", 470, 140, 120, 140, "MUX", 22)
    for b, (i0, i1) in ((m1, (0, 1)), (m2, (2, 3))):
        pin_in(f, b, b.y + 75, 120, "0", name("d", str(i0)))
        pin_in(f, b, b.y + 115, 120, "1", name("d", str(i1)))
    # s0 zu beiden Steuereingängen (unten)
    xs0 = 260
    f.pins += [("M1", (xs0, m1.y + m1.h)), ("M2", (xs0, m2.y + m2.h))]
    f.labels += [text(xs0, m1.y + m1.h - 10, "s", 20, weight="normal"), text(xs0, m2.y + m2.h - 10, "s", 20, weight="normal")]
    f.wire((50, 470), (50, 210), (xs0, 210), (xs0, m1.y + m1.h))
    f.wire((50, 440), (xs0, 440), (xs0, m2.y + m2.h))
    f.dots.append((50, 440))
    f.labels.append(text(50, 494, name("s", "0")))
    # Ausgänge zu M3
    f.wire((m1.x + m1.w, m1.y + 95), (400, m1.y + 95), (400, m3.y + 75), (m3.x, m3.y + 75))
    f.wire((m2.x + m2.w, m2.y + 95), (400, m2.y + 95), (400, m3.y + 115), (m3.x, m3.y + 115))
    f.pins += [("M1", (m1.x + m1.w, m1.y + 95)), ("M2", (m2.x + m2.w, m2.y + 95)),
               ("M3", (m3.x, m3.y + 75)), ("M3", (m3.x, m3.y + 115))]
    f.labels += [text(m3.x + 10, m3.y + 82, "0", 20, anchor="start", weight="normal"),
                 text(m3.x + 10, m3.y + 122, "1", 20, anchor="start", weight="normal")]
    pin_unten(f, m3, 530, 470, "s", name("s", "1"))
    pin_out(f, m3, m3.y + 95, 680, "", "y")
    return f


def mux_mehrheit8() -> BlockFig:
    werte = [mehrheit(*((i >> 2) & 1, (i >> 1) & 1, i & 1)) for i in range(8)]
    f = BlockFig(560, 560, "Mehrheitsentscheid mit einem 8-zu-1-Multiplexer",
                 "Baustein MUX mit acht Dateneingängen 0 bis 7 links und drei Steuereingängen unten, an denen von "
                 "links nach rechts a, b und c liegen (Stellenwerte 4, 2, 1). An den Dateneingängen liegen die festen "
                 "Werte " + ", ".join(map(str, werte)) + ", also die Spalte y der Wahrheitstabelle. Rechts der Ausgang y.")
    b = block(f, "M", 200, 30, 170, 440, "MUX")
    for i in range(8):
        pin_in(f, b, 90 + 48 * i, 120, str(i))
        f.labels.append(text(108, 90 + 48 * i + 8, str(werte[i]), 22, anchor="end", cls="val"))
    for x, n, gew in ((235, "a", "4"), (285, "b", "2"), (335, "c", "1")):
        pin_unten(f, b, x, 520, gew, n)
    pin_out(f, b, 250, 470, "", "y")
    f.labels.append(text(80, 22, "Spalte y", 18, weight="normal", cls="sec"))
    return f


def mux_mehrheit4() -> BlockFig:
    f = BlockFig(560, 420, "Mehrheitsentscheid mit einem 4-zu-1-Multiplexer",
                 "Baustein MUX mit vier Dateneingängen 0 bis 3 links und zwei Steuereingängen unten, an denen a (Stellenwert 2) "
                 "und b (Stellenwert 1) liegen. Dateneingang 0 liegt fest auf 0, Dateneingang 3 fest auf 1. Die "
                 "Dateneingänge 1 und 2 sind beide mit c verbunden, das von links kommt und an einem Punkt verzweigt. "
                 "Rechts der Ausgang y.")
    b = block(f, "M", 230, 40, 160, 270, "MUX")
    ys = [100 + 50 * i for i in range(4)]
    pin_in(f, b, ys[0], 150, "0")
    f.labels.append(text(138, ys[0] + 8, "0", 22, anchor="end", cls="val"))
    f.wire((60, ys[2]), (b.x, ys[2]))
    f.wire((160, ys[2]), (160, ys[1]), (b.x, ys[1]))
    f.dots.append((160, ys[2]))
    f.pins += [("M", (b.x, ys[1])), ("M", (b.x, ys[2]))]
    f.labels += [text(b.x + 10, ys[1] + 7, "1", 20, anchor="start", weight="normal"),
                 text(b.x + 10, ys[2] + 7, "2", 20, anchor="start", weight="normal"),
                 text(48, ys[2] + 8, "c", anchor="end")]
    pin_in(f, b, ys[3], 150, "3")
    f.labels.append(text(138, ys[3] + 8, "1", 22, anchor="end", cls="val"))
    pin_unten(f, b, 285, 370, "2", "a")
    pin_unten(f, b, 335, 370, "1", "b")
    pin_out(f, b, 175, 480, "", "y")
    return f


def demux4() -> BlockFig:
    f = BlockFig(560, 400, "1-zu-4-Demultiplexer",
                 "Rechteckiger Baustein mit dem Kennzeichen DEMUX. Links ein Dateneingang d. Unten zwei Steuereingänge "
                 "s1 und s0 mit den Stellenwerten 2 und 1. Rechts vier Ausgänge y0 bis y3, innen mit 0 bis 3 nummeriert.")
    b = block(f, "D", 200, 40, 160, 270, "DEMUX", 22)
    pin_in(f, b, 175, 100, "", "d")
    for i in range(4):
        pin_out(f, b, 100 + 50 * i, 450, str(i), name("y", str(i)))
    pin_unten(f, b, 255, 360, "2", name("s", "1"))
    pin_unten(f, b, 305, 360, "1", name("s", "0"))
    return f


def sieben_segment_decoder() -> str:
    """Code-Umsetzer BCD → 7 Segmente mit Anzeige, Werte für die Ziffer 3."""
    f = BlockFig(940, 470, "BCD-zu-7-Segment-Decoder mit Anzeige",
                 "Links vier Eingänge x3 bis x0 mit den Werten 0, 0, 1, 1 (BCD-Code der Ziffer 3) in Rot. Sie führen in "
                 "einen Baustein mit der Aufschrift BCD/7-Segment. Rechts verlassen ihn sieben Leitungen a bis g mit "
                 "den Werten 1, 1, 1, 1, 0, 0, 1 und führen zu einer 7-Segment-Anzeige, auf der die Segmente a, b, c, "
                 "d und g leuchten: die Ziffer 3.")
    b = Box("U", 200, 40, 200, 390, [])
    f.boxes.append(b)
    f.labels += [text(285, 230, "BCD /", 24), text(285, 262, "7-Segment", 24)]
    code = (0, 0, 1, 1)
    for k, i in enumerate((3, 2, 1, 0)):
        y = 130 + 70 * k
        pin_in(f, b, y, 90, "", name("x", str(i)))
        f.labels.append(text(150, y - 10, str(code[k]), 22, cls="val"))
    an = SEGMENTE[3]
    disp = Box("A", 640, 40, 260, 390, [])
    f.boxes.append(disp)
    for k, s in enumerate("abcdefg"):
        y = 80 + 52 * k
        f.wire((b.x + b.w, y), (disp.x, y))
        f.pins += [("U", (b.x + b.w, y)), ("A", (disp.x, y))]
        f.labels += [text(b.x + b.w - 12, y + 8, s, 22, anchor="end", weight="normal"),
                     text(disp.x - 14, y - 8, "1" if s in an else "0", 22, anchor="end", cls="val")]
    check = [int(s in an) for s in "abcdefg"]
    assert check == [1, 1, 1, 1, 0, 0, 1]
    t6.check_geometry(f, "t07_7seg_decoder.svg")
    svg = f.render()
    body = ziffer_svg(disp.x + 65, disp.y + 45, 150, 280, 24, an=an)
    return svg.replace("\n</svg>\n", "\n" + "\n".join(body) + "\n</svg>\n")


def decoder_3zu8() -> BlockFig:
    f = BlockFig(760, 640, "3-zu-8-Decoder aus zwei 2-zu-4-Decodern",
                 "Zwei Bausteine mit der Aufschrift Decoder übereinander, jeder mit den Eingängen x1 und x0, einem "
                 "Freigabeeingang EN und vier Ausgängen. Die Eingänge x1 und x0 sind mit beiden Bausteinen verbunden. "
                 "x2 führt direkt auf EN des unteren Bausteins und über ein NICHT-Gatter auf EN des oberen. Der obere "
                 "Baustein liefert die Ausgänge y0 bis y3, der untere y4 bis y7.")
    top = block(f, "D0", 330, 40, 170, 240, "Decoder", 22)
    bot = block(f, "D1", 330, 350, 170, 240, "Decoder", 22)
    for b, off in ((top, 0), (bot, 4)):
        for i in range(4):
            pin_out(f, b, b.y + 80 + 45 * i, 600, str(i), name("y", str(i + off)))
        f.pins += [("D0" if b is top else "D1", (b.x, b.y + 90)), ("D0" if b is top else "D1", (b.x, b.y + 140)),
                   ("D0" if b is top else "D1", (b.x, b.y + 200))]
        f.labels += [text(b.x + 10, b.y + 97, "1", 20, anchor="start", weight="normal"),
                     text(b.x + 10, b.y + 147, "0", 20, anchor="start", weight="normal"),
                     text(b.x + 10, b.y + 207, "EN", 20, anchor="start", weight="normal")]
    # x1 und x0 zu beiden Bausteinen
    for y_top, y_bot, xv, lab in ((top.y + 90, bot.y + 90, 180, "1"), (top.y + 140, bot.y + 140, 140, "0")):
        f.wire((60, y_top), (top.x, y_top))
        f.wire((xv, y_top), (xv, y_bot), (bot.x, y_bot))
        f.dots.append((xv, y_top))
        f.labels.append(text(48, y_top + 8, name("x", lab), anchor="end"))
    # x2: unten direkt, oben über NICHT
    n = gt.Gate("N", 230, top.y + 175, "1", ["x2"], neg_out=True)
    f.gates.append(n)
    f.wire((60, bot.y + 200), (bot.x, bot.y + 200))
    f.wire((100, bot.y + 200), (100, n.in_pin(0)[1]), n.in_pin(0))
    f.dots.append((100, bot.y + 200))
    f.wire(n.out_pin, (n.out_pin[0] + 10, n.out_pin[1]), (n.out_pin[0] + 10, top.y + 200), (top.x, top.y + 200))
    f.labels.append(text(48, bot.y + 208, name("x", "2"), anchor="end"))
    return f


def check_3zu8() -> None:
    def dec(en, x1, x0):
        return [int(en and (2 * x1 + x0) == k) for k in range(4)]
    for x2, x1, x0 in itertools.product((0, 1), repeat=3):
        y = dec(1 - x2, x1, x0) + dec(x2, x1, x0)
        assert y == [int(k == 4 * x2 + 2 * x1 + x0) for k in range(8)], (x2, x1, x0)


def check_mux() -> None:
    def mux2_(s, d0, d1):
        return d1 if s else d0
    for bits in itertools.product((0, 1), repeat=6):
        s1, s0, *d = bits
        assert mux2_(s1, mux2_(s0, d[0], d[1]), mux2_(s0, d[2], d[3])) == d[2 * s1 + s0]
    for a, b, c in itertools.product((0, 1), repeat=3):
        acht = [mehrheit((i >> 2) & 1, (i >> 1) & 1, i & 1) for i in range(8)]
        assert acht[4 * a + 2 * b + c] == mehrheit(a, b, c)
        vier = [0, c, c, 1]
        assert vier[2 * a + b] == mehrheit(a, b, c)
    for d, s1, s0 in itertools.product((0, 1), repeat=3):
        y = [d if 2 * s1 + s0 == k else 0 for k in range(4)]
        assert sum(y) == d and y[2 * s1 + s0] == d


# ---------------------------------------------------------------------------
# KV-Diagramme
# ---------------------------------------------------------------------------
BCD_NAMEN = ("x₃", "x₂", "x₁", "x₀")
PSEUDO = set(range(10, 16))


def segment_einsen(s: str) -> set[int]:
    return {z for z in range(10) if s in SEGMENTE[z]}


def kv_figures() -> list[kv.Figure]:
    kv.SUB_TSPAN = True
    figs = [kv.Figure(
        "t07_kv_segment_e.svg", "KV-Diagramm von Segment e mit Don't-Cares",
        "KV-Diagramm für vier Variablen, Zeilen x3 x2, Spalten x1 x0. Einsen in den Feldern 0, 2, 6 und 8, X in den "
        "Feldern 10 bis 15, sonst Nullen. Zwei Viererblöcke: Die vier Ecken 0, 2, 8 und 10 bilden den Term nicht x2 "
        "und nicht x0; die rechte Spalte mit 2, 6, 14 und 10 bildet den Term x1 und nicht x0. Beide Blöcke nutzen die "
        "X in den Feldern 10 und 14.",
        [kv.KV(4, kv.vals(4, segment_einsen("e"), PSEUDO), [kv.Block(kv.T("-0-0"), 0), kv.Block(kv.T("--10"), 1)],
               final="dnf", title="e", names=BCD_NAMEN, func="e")])]
    f1 = segment_einsen("f")
    figs.append(kv.Figure(
        "t07_lab_a3_kv.svg", "KV-Diagramme von Segment f mit und ohne Don't-Cares",
        "Zwei KV-Diagramme für vier Variablen, Zeilen x3 x2, Spalten x1 x0, mit Einsen in den Feldern 0, 4, 5, 6, 8 und "
        "9. Links mit X in den Feldern 10 bis 15 und vier Blöcken: der Achterblock der unteren beiden Zeilen für x3, "
        "der Viererblock 4, 5, 12, 13 für x2 und nicht x1, der Viererblock 4, 6, 12, 14 für x2 und nicht x0 und der "
        "Viererblock aus der linken Spalte 0, 4, 12, 8 für nicht x1 und nicht x0. Rechts dieselben Einsen ohne X, die "
        "Felder 10 bis 15 sind 0; vier Zweierblöcke: 4, 5 für nicht x3, x2, nicht x1; 4, 6 für nicht x3, x2, nicht "
        "x0; 0, 4 für nicht x3, nicht x1, nicht x0; 8, 9 für x3, nicht x2, nicht x1.",
        [kv.KV(4, kv.vals(4, f1, PSEUDO), [kv.Block(kv.T("1---"), 0), kv.Block(kv.T("-10-"), 1),
                                           kv.Block(kv.T("-1-0"), 2), kv.Block(kv.T("--00"), 3)],
               final="dnf", title="f mit X", names=BCD_NAMEN, func="f", legend="below"),
         kv.KV(4, kv.vals(4, f1), [kv.Block(kv.T("010-"), 0), kv.Block(kv.T("01-0"), 1),
                                   kv.Block(kv.T("0-00"), 2), kv.Block(kv.T("100-"), 3)],
               final="dnf", title="f ohne X", names=BCD_NAMEN, func="f", legend="below")],
        gap=50))
    return figs


# ---------------------------------------------------------------------------
def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    check_mux()
    check_3zu8()
    print("Netzlisten geprüft: Multiplexerbaum (64), Mehrheitsentscheid mit 8:1 und 4:1, Demultiplexer, 3-zu-8-Decoder")
    for fname, svg in (("t07_7seg_e.svg", sieben_segment_e()), ("t07_7seg_ziffern.svg", ziffern()),
                       ("t07_7seg_decoder.svg", sieben_segment_decoder())):
        (OUT / fname).write_text(svg, encoding="utf-8", newline="\n")
        print(f"{fname}: geschrieben")
    for fname, fn in (("t07_mux2.svg", mux2), ("t07_decoder2.svg", decoder2),
                      ("t07_lab_a2_decoder_en.svg", decoder2_en)):
        f = fn()
        gt.check(f, fname)
        (OUT / fname).write_text(f.render(), encoding="utf-8", newline="\n")
        print(f"{fname}: geprüft und geschrieben")
    for fname, f in (("t07_mux4.svg", mux4()), ("t07_mux_baum.svg", mux_baum()),
                     ("t07_mux8_mehrheit.svg", mux_mehrheit8()), ("t07_mux4_mehrheit.svg", mux_mehrheit4()),
                     ("t07_demux4.svg", demux4()), ("t07_lab_a5_3zu8.svg", decoder_3zu8())):
        t6.check_geometry(f, fname)
        (OUT / fname).write_text(f.render(), encoding="utf-8", newline="\n")
        print(f"{fname}: geprüft und geschrieben")
    for fg in kv_figures():
        kv.check(fg)
        (OUT / fg.name).write_text(kv.render(fg), encoding="utf-8", newline="\n")
        print(f"{fg.name}: geprüft und geschrieben")


if __name__ == "__main__":
    sys.exit(main())
