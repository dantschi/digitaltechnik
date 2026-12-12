#!/usr/bin/env python3
"""Erzeugt die KV-Diagramme und Schaltungen zu Termin 5 (Systematische Vereinfachung).

Aufruf aus dem Repository-Stamm (nur Python-Standardbibliothek):

    python3 code/abbildungen/termin05_kv.py

Ausgabe nach assets/images/ (Folien: t05_*; Übungsblatt 5: t05_lab_*).

Aufbau der KV-Diagramme im Kurs: Die Zeilen tragen die ersten Variablen, die
Spalten die letzten (zwei Variablen: Zeile a, Spalte b; drei: Zeile a, Spalten bc;
vier: Zeilen ab, Spalten cd). Zeilen- und Spaltenbeschriftung folgen dem Gray-Code
00, 01, 11, 10. Die kleine Zahl in jedem Feld ist die Zeilennummer der
Wahrheitstabelle (Belegung als Dualzahl, erste Variable = MSB).

Blöcke werden als abgerundete Rechtecke gezeichnet; Blöcke über den Rand hinweg
sind am Rand offen. Die Blöcke einer Abbildung unterscheiden sich in Farbe und
Linienart (durchgezogen, gestrichelt, gepunktet, strichpunktiert), damit sie auch
in Graustufen unterscheidbar bleiben; eine Legende nennt den zugehörigen Term.

Selbstprüfung (bei jedem Aufruf): Jeder Block muss ein zulässiger Block sein
(2^k Felder, die einem UND- bzw. ODER-Term entsprechen) und darf nur Einsen bzw.
Nullen und Don't-Cares enthalten. Als unzulässig gezeichnete Beispiele müssen
tatsächlich unzulässig sein. Bei Abbildungen mit einer Minimalform werden die
Blöcke gegen die Funktion über alle Felder geprüft und ihre Kosten (Anzahl der
Terme, dann Anzahl der Variablen in allen Termen) mit dem durch vollständiges
Durchprobieren ermittelten Minimum verglichen. Die Gatterschaltung prüft das
Werkzeug aus termin04_gatter.py aus ihrer Geometrie über alle Eingangsbelegungen.
"""

from __future__ import annotations

import itertools
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import termin04_gatter as gt  # noqa: E402  (Gatter, Verbindungsprüfung, Simulation)

OUT = Path(__file__).resolve().parents[2] / "assets" / "images"

TEXT = "#1D1D1F"
LINE = "#656D76"
RED = "#E2001A"

# Linienstile der Blöcke: Farbe und Strichmuster unterscheiden sich gemeinsam
# (Kontrast zu Weiß: Rot 4,9:1, Blau 6,4:1, Schwarz 16,8:1, Braun 5,9:1, Violett 7,6:1).
STYLES = [
    {"color": RED, "dash": None, "width": 3.6},
    {"color": "#1F5FA8", "dash": "10 6", "width": 3.4},
    {"color": TEXT, "dash": "1 6", "width": 3.8, "cap": "round"},
    {"color": "#8A5A00", "dash": "14 5 3 5", "width": 3.4},
    {"color": RED, "dash": "12 4 2 4 2 4", "width": 3.4},
    {"color": "#5E3A8C", "dash": "4 4", "width": 3.6},
]

S = 64            # Kantenlänge eines Felds
HW = 62           # Breite der Zeilenbeschriftung
HH = 52           # Höhe der Spaltenbeschriftung
VARS = "abcd"
GRAY = {1: [0, 1], 2: [0, 1, 3, 2]}

STYLE_CSS = f"""<style>
  text {{ font-family: Inter, 'Segoe UI', sans-serif; fill: {TEXT}; }}
  .grid {{ fill: none; stroke: {LINE}; stroke-width: 1.5; }}
  .frame {{ fill: none; stroke: {LINE}; stroke-width: 2.5; }}
  .idx {{ fill: {LINE}; stroke: #FFFFFF; stroke-width: 4px; stroke-linejoin: round; paint-order: stroke; }}
  .bar {{ stroke: {TEXT}; stroke-width: 1.8; }}
</style>"""


# ---------------------------------------------------------------------------
# Terme und Felder
# ---------------------------------------------------------------------------
def bits(i: int, n: int) -> tuple[int, ...]:
    return tuple((i >> (n - 1 - k)) & 1 for k in range(n))


def cells_of(term: tuple[int, ...]) -> frozenset[int]:
    """Felder eines Terms; term[k] = 1 (Variable 1), 0 (Variable 0), 2 (entfällt)."""
    n = len(term)
    return frozenset(i for i in range(2 ** n) if all(t == 2 or t == b for t, b in zip(term, bits(i, n))))


def all_terms(n: int):
    return list(itertools.product((0, 1, 2), repeat=n))


def literals(term) -> int:
    return sum(1 for t in term if t != 2)


def min_cost(n: int, targets: frozenset[int], allowed: frozenset[int]):
    """Minimale Kosten (Terme, Variablen) einer Überdeckung von targets mit Blöcken in allowed."""
    imp = [t for t in all_terms(n) if cells_of(t) <= allowed and cells_of(t) & targets]
    primes = [t for t in imp if not any(cells_of(t) < cells_of(u) for u in imp)]
    for k in range(len(primes) + 1):
        best = None
        for comb in itertools.combinations(primes, k):
            cov = set().union(*(cells_of(t) for t in comb)) if comb else set()
            if targets <= cov:
                cost = (k, sum(map(literals, comb)))
                best = cost if best is None or cost < best else best
        if best is not None:
            return best, primes
    raise AssertionError("keine Überdeckung")


# ---------------------------------------------------------------------------
# Datenmodell
# ---------------------------------------------------------------------------
@dataclass
class Block:
    term: tuple[int, ...] | None      # Felder als Produktterm (auch bei Nullblöcken)
    style: int = 0
    kind: str = "eins"                 # "eins": UND-Term, "null": ODER-Term, "falsch": unzulässig
    cells: tuple[int, ...] = ()        # nur bei "falsch": Felder (zusammenhängendes Rechteck)
    label: str | None = None           # Legendentext statt des Terms
    level: int | None = None           # Einrückung (0 = außen)
    note: str = ""                     # Zusatz hinter dem Term in der Legende


@dataclass
class KV:
    n: int
    values: dict[int, str] = field(default_factory=dict)   # Feld -> "1", "0", "X"
    blocks: list[Block] = field(default_factory=list)
    final: str | None = None           # "dnf" oder "knf": Blöcke bilden eine Minimalform
    legend: str = "right"              # "right", "below", "none"
    title: str | None = None           # Überschrift über dem Diagramm (z. B. Funktionsname)
    caption: Block | None = None       # Term unter dem Diagramm (ohne Legendenlinie)
    caption_text: str | None = None
    show_index: bool = True
    func: str = "y"                    # Name in der Legende, etwa "y" oder "y₁"
    names: str | tuple = ""            # Variablennamen, erste Variable = MSB (Standard: a, b, c, d);
                                       # als Tupel auch mit Index, etwa ("a₁", "a₀", "b₁", "b₀")

    def __post_init__(self):
        self.names = self.names or VARS[:self.n]
        assert len(self.names) == self.n


@dataclass
class Figure:
    name: str
    title: str
    desc: str
    panels: list[KV]
    gap: int = 48
    cols: int = 0                      # Diagramme je Zeile (0: alle in einer Zeile)
    scale: float = 1.0                 # Darstellungsgröße (width/height) relativ zum viewBox


# ---------------------------------------------------------------------------
# Geometrie
# ---------------------------------------------------------------------------
def dims(n: int) -> tuple[int, int, int, int]:
    rb = n // 2
    cb = n - rb
    return rb, cb, 2 ** rb, 2 ** cb


def pos_of(cell: int, n: int) -> tuple[int, int]:
    rb, cb, nr, nc = dims(n)
    r, c = cell >> cb, cell & (2 ** cb - 1)
    return GRAY[rb].index(r), GRAY[cb].index(c)


def runs(positions: set[int], count: int):
    """Zusammenhängende Abschnitte; am Rand umlaufende Abschnitte sind dort offen."""
    p = sorted(positions)
    if len(p) == count:
        return [(0, count - 1, False, False)]
    segs, start = [], p[0]
    for a, b in zip(p, p[1:]):
        if b != a + 1:
            segs.append((start, a))
            start = b
    segs.append((start, p[-1]))
    if len(segs) == 1:
        return [(segs[0][0], segs[0][1], False, False)]
    assert len(segs) == 2 and segs[0][0] == 0 and segs[1][1] == count - 1, f"kein Block: {positions}"
    return [(segs[0][0], segs[0][1], True, False), (segs[1][0], segs[1][1], False, True)]


def is_valid_block(cells: frozenset[int], n: int) -> bool:
    return any(cells == cells_of(t) for t in all_terms(n))


# ---------------------------------------------------------------------------
# Zeichnen
# ---------------------------------------------------------------------------
# Indizes als Unicode-Zeichen (₀, ₁, ᵢₙ …) sind in manchen Schriften schlecht lesbar (₀ wie „o“).
# Mit SUB_TSPAN = True werden sie als verkleinerte, tiefgestellte Ziffern bzw. Buchstaben gesetzt.
# Voreinstellung False, damit die Abbildungen von Termin 5 unverändert bleiben.
SUB_TSPAN = False
SUBS = {**{chr(0x2080 + d): str(d) for d in range(10)}, "ᵢ": "i", "ₙ": "n", "ₒ": "o", "ᵤ": "u", "ₜ": "t"}


def sub_markup(s: str, size: float) -> str:
    if not SUB_TSPAN or not any(ch in SUBS for ch in s):
        return s
    teile: list[list] = []                 # Abschnitte [tief?, Text]
    for ch in s:
        tief = ch in SUBS
        if teile and teile[-1][0] == tief:
            teile[-1][1] += SUBS.get(ch, ch)
        else:
            teile.append([tief, SUBS.get(ch, ch)])
    dy, out, unten = 0.25 * size, [], False
    for tief, txt in teile:
        if tief:
            out.append(f'<tspan dy="{dy:.1f}" font-size="{0.68 * size:.1f}">{txt}</tspan>')
        elif unten:
            out.append(f'<tspan dy="{-dy:.1f}">{txt}</tspan>')
        else:
            out.append(txt)
        unten = tief
    return "".join(out)


def text(x, y, s, size=20, anchor="middle", weight="normal", cls=None) -> str:
    c = f' class="{cls}"' if cls else ""
    return (f'<text{c} x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{weight}">{sub_markup(s, size)}</text>')


def term_glyphs(block: Block, names: str):
    """Zeichenfolge eines Terms als Liste (Zeichen, negiert)."""
    t = block.term
    n = len(names)
    if block.kind == "null":
        lits = [(names[k], t[k] == 1) for k in range(n) if t[k] != 2]
        if not lits:
            return [("0", False)]
        out = [("(", False)]
        for i, lit in enumerate(lits):
            if i:
                out.append(("∨", False))
            out.append(lit)
        return out + [(")", False)]
    lits = [(names[k], t[k] == 0) for k in range(n) if t[k] != 2]
    if not lits:
        return [("1", False)]
    out = []
    for i, lit in enumerate(lits):
        if i:
            out.append(("∧", False))
        out.append(lit)
    return out


ADV = {"∧": 26, "∨": 26, "(": 9, ")": 9}


def adv(g: str) -> float:
    """Vorschub eines Zeichens; Variablennamen mit Index (etwa „a₁“, „cᵢₙ“) sind breiter."""
    if g in ADV:
        return ADV[g]
    return 13 + 8 * (len(g) - 1)


def glyph_width(glyphs, size=21) -> float:
    k = size / 21
    return sum(adv(g) * k for g, _ in glyphs)


def draw_glyphs(x, y, glyphs, size=21) -> list[str]:
    """Zeichen mit festen Abständen; Überstrich über negierten Variablen (bei Index nur über dem Buchstaben)."""
    out, k = [], size / 21
    for g, neg in glyphs:
        w = adv(g) * k
        if len(g) == 1:
            cx = x + w / 2
            out.append(text(cx, y, g, size, weight="600" if g.isalpha() else "normal"))
        else:
            cx = x + 6.5 * k
            out.append(text(x, y, g, size, anchor="start", weight="600"))
        if neg:
            yb = y - 0.80 * size
            out.append(f'<line class="bar" x1="{cx - 5.2 * k:.1f}" y1="{yb:.1f}" x2="{cx + 5.2 * k:.1f}" y2="{yb:.1f}"/>')
        x += w
    return out


def axis_label(names) -> str:
    """Achsenbeschriftung: einbuchstabige Namen ohne, Namen mit Index mit Abstand."""
    return "".join(names) if all(len(n) == 1 for n in names) else " ".join(names)


def stroke_attrs(style: dict) -> str:
    a = f'fill="none" stroke="{style["color"]}" stroke-width="{style["width"]}"'
    if style.get("dash"):
        a += f' stroke-dasharray="{style["dash"]}"'
    if style.get("cap"):
        a += f' stroke-linecap="{style["cap"]}"'
    return a


def legend_width(kv: KV) -> float:
    if kv.legend != "right" or not kv.blocks:
        return 0
    w = 0
    for b in kv.blocks:
        if b.label:
            tw = 9.5 * len(b.label)
        else:
            tw = glyph_width(term_glyphs(b, kv.names)) + 14 + 9.5 * len(b.note)
        w = max(w, tw)
    return 28 + 46 + 12 + w + 8


def panel_size(kv: KV) -> tuple[float, float]:
    rb, cb, nr, nc = dims(kv.n)
    w = HW + nc * S + legend_width(kv)
    h = HH + nr * S + (34 if kv.title else 0)
    if kv.caption or kv.caption_text:
        w = max(w, HW + nc * S)
        h += 46
    if kv.legend == "below" and kv.blocks:
        h += 14 + 34 * len(kv.blocks)
    return w + 6, h + 6


def draw_panel(kv: KV, ox: float, oy: float, pid: str) -> list[str]:
    rb, cb, nr, nc = dims(kv.n)
    out = []
    if kv.title:
        out.append(text(ox + HW + nc * S / 2, oy + 24, kv.title, 22, weight="600"))
        oy += 34
    gx, gy = ox + HW, oy + HH
    # Kopf mit Diagonale
    out.append(f'<line class="grid" x1="{ox + 4:.1f}" y1="{oy + 4:.1f}" x2="{gx:.1f}" y2="{gy:.1f}"/>')
    out.append(text(gx - 6, oy + 22, axis_label(kv.names[rb:]), 19, anchor="end", weight="600"))
    out.append(text(ox + 6, gy - 6, axis_label(kv.names[:rb]), 19, anchor="start", weight="600"))
    for c in range(nc):
        lab = format(GRAY[cb][c], f"0{cb}b")
        out.append(text(gx + c * S + S / 2, gy - 12, lab, 19))
    for r in range(nr):
        lab = format(GRAY[rb][r], f"0{rb}b")
        out.append(text(gx - 12, gy + r * S + S / 2 + 7, lab, 19, anchor="end"))
    # Raster
    for c in range(1, nc):
        out.append(f'<line class="grid" x1="{gx + c * S:.1f}" y1="{gy:.1f}" x2="{gx + c * S:.1f}" y2="{gy + nr * S:.1f}"/>')
    for r in range(1, nr):
        out.append(f'<line class="grid" x1="{gx:.1f}" y1="{gy + r * S:.1f}" x2="{gx + nc * S:.1f}" y2="{gy + r * S:.1f}"/>')
    out.append(f'<rect class="frame" x="{gx:.1f}" y="{gy:.1f}" width="{nc * S}" height="{nr * S}"/>')
    # Blöcke
    clip = f"clip{pid}"
    out.append(f'<clipPath id="{clip}"><rect x="{gx:.1f}" y="{gy:.1f}" width="{nc * S}" height="{nr * S}"/></clipPath>')
    for i, b in enumerate(kv.blocks):
        st = STYLES[b.style]
        level = i if b.level is None else b.level
        inset = 5 + 4.5 * level
        if b.kind == "falsch":
            cs = set(b.cells)
        else:
            cs = set(cells_of(b.term))
        rows = {pos_of(x, kv.n)[0] for x in cs}
        cols = {pos_of(x, kv.n)[1] for x in cs}
        for r0, r1, open_top, open_bottom in runs(rows, nr):
            for c0, c1, open_left, open_right in runs(cols, nc):
                x0 = gx + c0 * S + inset
                x1 = gx + (c1 + 1) * S - inset
                y0 = gy + r0 * S + inset
                y1 = gy + (r1 + 1) * S - inset
                ext = 40
                if open_left:
                    x0 = gx - ext
                if open_right:
                    x1 = gx + nc * S + ext
                if open_top:
                    y0 = gy - ext
                if open_bottom:
                    y1 = gy + nr * S + ext
                rad = min(15, (x1 - x0) / 2, (y1 - y0) / 2)
                wrap = open_left or open_right or open_top or open_bottom
                cp = f' clip-path="url(#{clip})"' if wrap else ""
                out.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}" '
                           f'rx="{rad:.1f}" {stroke_attrs(st)}{cp}/>')
    # Feldinhalte (nach den Blöcken: die Zellnummer hat einen weißen Rand und bleibt über Blocklinien lesbar)
    for cell in range(2 ** kv.n):
        r, c = pos_of(cell, kv.n)
        x, y = gx + c * S, gy + r * S
        if kv.show_index and not kv.values:
            # Diagramm ohne Funktionswerte: Die Feldnummer ist der Inhalt und steht groß in der Mitte.
            out.append(text(x + S / 2, y + S / 2 + 8, str(cell), 23, cls="idx"))
        elif kv.show_index:
            out.append(text(x + 4, y + 15, str(cell), 14, anchor="start", cls="idx"))
        v = kv.values.get(cell)
        if v:
            out.append(text(x + S / 2 + 2, y + S / 2 + 10, v, 27, weight="600" if v != "0" else "normal"))
    # Legende
    if kv.legend in ("right", "below") and kv.blocks:
        if kv.legend == "right":
            lx, ly = gx + nc * S + 28, gy + 18
        else:
            lx, ly = ox + 8, gy + nr * S + 34
        for b in kv.blocks:
            st = STYLES[b.style]
            out.append(f'<line x1="{lx:.1f}" y1="{ly - 7:.1f}" x2="{lx + 46:.1f}" y2="{ly - 7:.1f}" {stroke_attrs(st)}/>')
            if b.label:
                out.append(text(lx + 58, ly, b.label, 18, anchor="start"))
            else:
                g = term_glyphs(b, kv.names)
                out += draw_glyphs(lx + 58, ly, g)
                if b.note:
                    out.append(text(lx + 72 + glyph_width(g), ly, b.note, 18, anchor="start"))
            ly += 34
    # Beschriftung unter dem Diagramm
    if kv.caption or kv.caption_text:
        cy = gy + nr * S + 36
        if kv.caption:
            g = term_glyphs(kv.caption, kv.names)
            prefix = f"{kv.func} = "
            pw = 9.0 * len(prefix)
            total = pw + glyph_width(g)
            x0 = gx + nc * S / 2 - total / 2
            out.append(text(x0, cy, prefix, 21, anchor="start"))
            out += draw_glyphs(x0 + pw, cy, g)
        else:
            out.append(text(gx + nc * S / 2, cy, kv.caption_text, 19))
    return out


def render(fig: Figure) -> str:
    sizes = [panel_size(p) for p in fig.panels]
    cols = fig.cols or len(sizes)
    rows = [list(range(i, min(i + cols, len(sizes)))) for i in range(0, len(sizes), cols)]
    colw = [max(sizes[i][0] for i in range(c, len(sizes), cols)) for c in range(cols)]
    rowh = [max(sizes[i][1] for i in r) for r in rows]
    width = sum(colw) + fig.gap * (cols - 1) + 12
    height = sum(rowh) + 30 * (len(rows) - 1) + 12
    body = [f'<rect x="0" y="0" width="{width:.0f}" height="{height:.0f}" fill="#FFFFFF"/>']
    y = 6
    for r, h in zip(rows, rowh):
        x = 6
        for c, k in enumerate(r):
            body += draw_panel(fig.panels[k], x, y, f"{fig.name.replace('.', '_')}_{k}")
            x += colw[c] + fig.gap
        y += h + 30
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width * fig.scale:.0f}" '
            f'height="{height * fig.scale:.0f}" viewBox="0 0 {width:.0f} {height:.0f}" role="img">\n<title>{fig.title}</title>\n'
            f"<desc>{fig.desc}</desc>\n{STYLE_CSS}\n" + "\n".join(body) + "\n</svg>\n")


# ---------------------------------------------------------------------------
# Prüfung
# ---------------------------------------------------------------------------
def check(fig: Figure) -> None:
    err = []
    for k, kv in enumerate(fig.panels):
        n = kv.n
        ones = frozenset(c for c, v in kv.values.items() if v == "1")
        zeros = frozenset(c for c, v in kv.values.items() if v == "0")
        dcs = frozenset(c for c, v in kv.values.items() if v == "X")
        complete = len(kv.values) == 2 ** n
        if kv.values and not complete:
            err.append(f"Diagramm {k}: unvollständige Feldbelegung")
        for b in kv.blocks:
            if b.kind == "falsch":
                cs = frozenset(b.cells)
                bad = (not is_valid_block(cs, n)) or (kv.values and (cs & zeros))
                if not bad:
                    err.append(f"Diagramm {k}: als unzulässig gezeichneter Block {sorted(cs)} ist zulässig")
                rows = sorted({pos_of(x, n)[0] for x in cs})
                cols = sorted({pos_of(x, n)[1] for x in cs})
                if len(cs) != len(rows) * len(cols) or rows != list(range(rows[0], rows[-1] + 1)) \
                        or cols != list(range(cols[0], cols[-1] + 1)):
                    err.append(f"Diagramm {k}: unzulässiges Beispiel {sorted(cs)} ist kein Rechteck")
                continue
            cs = cells_of(b.term)
            if not kv.values:
                continue
            good = ones if b.kind == "eins" else zeros
            if not cs <= good | dcs:
                err.append(f"Diagramm {k}: Block {b.term} enthält falsche Werte {sorted(cs - good - dcs)}")
            if not cs & good:
                err.append(f"Diagramm {k}: Block {b.term} enthält nur Don't-Cares")
        if kv.caption and kv.values:
            cs = cells_of(kv.caption.term)
            target = ones if kv.caption.kind == "eins" else zeros
            if not (target <= cs <= target | dcs):
                err.append(f"Diagramm {k}: Beschriftung passt nicht zur Funktion")
        if kv.final:
            target = ones if kv.final == "dnf" else zeros
            kind = "eins" if kv.final == "dnf" else "null"
            blks = [b for b in kv.blocks if b.kind == kind and not b.note]
            cov = set().union(*(cells_of(b.term) for b in blks))
            if not (target <= cov <= target | dcs):
                err.append(f"Diagramm {k}: Blöcke ergeben nicht die Funktion")
            best, primes = min_cost(n, target, target | dcs)
            cost = (len(blks), sum(literals(b.term) for b in blks))
            if cost != best:
                err.append(f"Diagramm {k}: Kosten {cost}, Minimum {best}")
            for b in blks:
                if b.term not in primes:
                    err.append(f"Diagramm {k}: Block {b.term} ist kein Primimplikant")
    if err:
        raise SystemExit(f"{fig.name}:\n  " + "\n  ".join(err))


# ---------------------------------------------------------------------------
# Abbildungen
# ---------------------------------------------------------------------------
def vals(n: int, ones=(), dcs=()) -> dict[int, str]:
    return {i: ("1" if i in ones else "X" if i in dcs else "0") for i in range(2 ** n)}


def T(s: str) -> tuple[int, ...]:
    """Term aus Kurzschreibweise, etwa '1-0-' für a ∧ ¬c (- = entfällt)."""
    return tuple(2 if ch == "-" else int(ch) for ch in s)


MEHRHEIT = {3, 5, 6, 7}
BEISPIEL = {0, 2, 4, 5, 8, 10, 13, 15}           # Hauptbeispiel Abschnitt 2
FALLE = {3, 4, 5, 7, 9, 13, 14, 15}
BCD5 = {5, 6, 7, 8, 9}
PSEUDO = set(range(10, 16))

FIGURES: list[Figure] = []


def fig(name, title, desc, panels, gap=48, cols=0, scale=1.0):
    FIGURES.append(Figure(name, title, desc, panels, gap, cols, scale))


# Abschnitt 1 ---------------------------------------------------------------
fig("t05_kv2.svg", "KV-Diagramm für zwei Variablen",
    "KV-Diagramm mit zwei Zeilen für a gleich 0 und 1 und zwei Spalten für b gleich 0 und 1. Die Felder tragen die "
    "Zeilennummern 0 bis 3 der Wahrheitstabelle. In den Feldern 1 und 3, der rechten Spalte, steht eine 1, in den Feldern "
    "0 und 2 eine 0. Ein Block umfasst die rechte Spalte; die Legende nennt den Term b.",
    [KV(2, vals(2, {1, 3}), [Block(T("-1"))], final="dnf")], scale=1.5)

fig("t05_kv3_leer.svg", "KV-Diagramm für drei Variablen",
    "KV-Diagramm mit zwei Zeilen für a gleich 0 und 1 und vier Spalten für bc in der Reihenfolge 00, 01, 11, 10. Die "
    "Felder tragen die Zeilennummern der Wahrheitstabelle: obere Zeile 0, 1, 3, 2, untere Zeile 4, 5, 7, 6.",
    [KV(3)], scale=1.5)

fig("t05_kv3_mehrheit.svg", "Mehrheitsentscheid im KV-Diagramm",
    "KV-Diagramm für drei Variablen mit Einsen in den Feldern 3, 5, 6 und 7. Drei Zweierblöcke überlappen im Feld 7: "
    "Feld 6 und 7 ergeben a und b, Feld 5 und 7 ergeben a und c, Feld 3 und 7 ergeben b und c.",
    [KV(3, vals(3, MEHRHEIT), [Block(T("11-"), 0), Block(T("1-1"), 1), Block(T("-11"), 2)], final="dnf")],
    scale=1.5)

fig("t05_kv3_einstieg.svg", "Alarmfunktion der Einstiegsfrage im KV-Diagramm",
    "KV-Diagramm für drei Variablen mit Einsen in den Feldern 1, 3, 5 und 7, also in den beiden mittleren Spalten "
    "bc gleich 01 und 11. Ein Viererblock umfasst diese vier Felder; die Legende nennt den Term c.",
    [KV(3, vals(3, {1, 3, 5, 7}), [Block(T("--1"))], final="dnf")], scale=1.35)

fig("t05_kv3_vierer.svg", "Viererblöcke im KV-Diagramm für drei Variablen",
    "Drei KV-Diagramme für drei Variablen nebeneinander. Links umfasst ein Block die untere Zeile, die Felder 4, 5, 7 "
    "und 6; darunter steht y gleich a. In der Mitte umfasst ein Block die Felder 0, 1, 4 und 5 der beiden linken "
    "Spalten; darunter steht y gleich nicht b. Rechts umfasst ein Block die beiden äußeren Spalten bc gleich 00 und 10, "
    "die Felder 0, 4, 2 und 6; er ist am linken und rechten Rand offen gezeichnet; darunter steht y gleich nicht c.",
    [KV(3, vals(3, {4, 5, 6, 7}), [Block(T("1--"))], legend="none", caption=Block(T("1--"))),
     KV(3, vals(3, {0, 1, 4, 5}), [Block(T("-0-"), 1)], legend="none", caption=Block(T("-0-"))),
     KV(3, vals(3, {0, 2, 4, 6}), [Block(T("--0"), 0)], legend="none", caption=Block(T("--0")))], gap=40)

fig("t05_kv3_unzulaessig.svg", "Unzulässige Blöcke",
    "Drei KV-Diagramme für drei Variablen mit unzulässigen Gruppen, gezeichnet als rote Strich-Zweipunkt-Linie. Links umfasst eine Gruppe "
    "die drei Einsen in den Feldern 0, 1 und 3; drei Felder sind keine Zweierpotenz. In der Mitte umfasst eine Gruppe die "
    "Felder 1, 3, 5 und 7, von denen Feld 5 eine 0 enthält. Rechts umfasst eine Gruppe sechs Felder, 1, 3, 2, 5, 7 und 6; "
    "sechs ist keine Zweierpotenz.",
    [KV(3, vals(3, {0, 1, 3}), [Block(None, 4, "falsch", cells=(0, 1, 3))], legend="none",
        caption_text="3 Felder"),
     KV(3, vals(3, {1, 3, 7}), [Block(None, 4, "falsch", cells=(1, 3, 5, 7))], legend="none",
        caption_text="enthält eine 0"),
     KV(3, vals(3, {1, 2, 3, 5, 6, 7}), [Block(None, 4, "falsch", cells=(1, 3, 2, 5, 7, 6))], legend="none",
        caption_text="6 Felder")], gap=40)

# Abschnitt 2 ---------------------------------------------------------------
fig("t05_kv4_leer.svg", "KV-Diagramm für vier Variablen",
    "KV-Diagramm mit vier Zeilen für ab und vier Spalten für cd, beide in der Reihenfolge 00, 01, 11, 10. Die Felder "
    "tragen die Zeilennummern der Wahrheitstabelle: erste Zeile 0, 1, 3, 2; zweite Zeile 4, 5, 7, 6; dritte Zeile 12, 13, "
    "15, 14; vierte Zeile 8, 9, 11, 10.",
    [KV(4)], scale=1.45)

fig("t05_kv4_rand.svg", "Blöcke über den Rand im KV-Diagramm für vier Variablen",
    "KV-Diagramm für vier Variablen ohne Funktionswerte mit drei Beispielblöcken. Rot durchgezogen: die vier Eckfelder "
    "0, 2, 8 und 10, an allen Rändern offen gezeichnet, Term nicht b und nicht d. Blau gestrichelt: die Felder 1, 3, 9 und "
    "11 in der ersten und letzten Zeile, oben und unten offen, Term nicht b und d. Schwarz gepunktet: die acht Felder der "
    "zweiten und dritten Zeile, Term b.",
    [KV(4, {}, [Block(T("-0-0"), 0, level=0), Block(T("-0-1"), 1, level=1), Block(T("-1--"), 2, level=0)])],
    scale=1.45)

PIS_BEISPIEL = [Block(T("-0-0"), 0, level=0), Block(T("11-1"), 1, level=0), Block(T("010-"), 2, level=0),
                Block(T("0-00"), 3, level=2), Block(T("-101"), 4, level=2)]
fig("t05_kv4_beispiel_pi.svg", "Beispiel mit vier Variablen: alle Primimplikanten",
    "KV-Diagramm für vier Variablen mit Einsen in den Feldern 0, 2, 4, 5, 8, 10, 13 und 15. Eingezeichnet sind alle fünf "
    "Primimplikanten: die vier Eckfelder (nicht b und nicht d), die Felder 13 und 15 (a und b und d), die Felder 4 und 5 "
    "(nicht a und b und nicht c), die Felder 0 und 4 (nicht a und nicht c und nicht d) sowie die Felder 5 und 13 "
    "(b und nicht c und d).",
    [KV(4, vals(4, BEISPIEL), PIS_BEISPIEL)], scale=1.3)

fig("t05_kv4_beispiel_min.svg", "Beispiel mit vier Variablen: minimale Auswahl",
    "Dasselbe KV-Diagramm mit nur drei Blöcken: den vier Eckfeldern (nicht b und nicht d), den Feldern 13 und 15 "
    "(a und b und d) und den Feldern 4 und 5 (nicht a und b und nicht c). Zusammen überdecken sie alle acht Einsen.",
    [KV(4, vals(4, BEISPIEL), PIS_BEISPIEL[:3], final="dnf")], scale=0.92)

fig("t05_kv4_falle.svg", "Ein überflüssiger Viererblock",
    "KV-Diagramm für vier Variablen mit Einsen in den Feldern 3, 4, 5, 7, 9, 13, 14 und 15. Vier Zweierblöcke: Felder 4 "
    "und 5, Felder 3 und 7, Felder 15 und 14, Felder 9 und 13. Ein schwarz gepunkteter Viererblock in der Mitte umfasst die "
    "Felder 5, 7, 13 und 15; er ist überflüssig, weil die vier Zweierblöcke seine Felder bereits überdecken.",
    [KV(4, vals(4, FALLE), [Block(T("010-"), 0, level=0), Block(T("0-11"), 1, level=0), Block(T("111-"), 3, level=0),
                             Block(T("1-01"), 4, level=0), Block(T("-1-1"), 2, level=2, note=" überflüssig")],
        final="dnf")], scale=1.45)

fig("t05_kv4_knf.svg", "Beispiel mit vier Variablen: Blöcke aus Nullen",
    "Dasselbe Beispiel wie zuvor, jetzt mit Blöcken aus Nullen. Die Nullen stehen in den Feldern 1, 3, 6, 7, 9, 11, 12 "
    "und 14. Blöcke: die Felder 1, 3, 9 und 11 in der ersten und letzten Zeile (b oder nicht d), die Felder 7 und 6 "
    "(a oder nicht b oder nicht c) und die Felder 12 und 14 (nicht a oder nicht b oder d).",
    [KV(4, vals(4, BEISPIEL), [Block(T("-0-1"), 0, "null", level=0), Block(T("011-"), 1, "null", level=0),
                                Block(T("11-0"), 3, "null", level=0)], final="knf")])

# Abschnitt 3 ---------------------------------------------------------------
fig("t05_kv4_bcd.svg", "BCD-Ziffer mindestens 5 mit Don't-Cares",
    "KV-Diagramm für vier Variablen. Einsen in den Feldern 5, 6, 7, 8 und 9, X in den Feldern 10 bis 15 (Pseudotetraden), "
    "sonst Nullen. Drei Blöcke: die acht Felder der unteren beiden Zeilen (a), die Felder 7, 6, 15 und 14 (b und c) und "
    "die Felder 5, 7, 13 und 15 (b und d).",
    [KV(4, vals(4, BCD5, PSEUDO), [Block(T("1---"), 0, level=0), Block(T("-11-"), 1, level=1),
                                   Block(T("-1-1"), 2, level=2)], final="dnf")])

fig("t05_kv3_buendel_einzeln.svg", "Zwei Ausgänge, einzeln minimiert",
    "Zwei KV-Diagramme für drei Variablen. Links y1, angenommen: Einsen in den Feldern 3, 5, 6, 7 mit den drei Zweierblöcken "
    "a und b, a und c, b und c. Rechts y2, knapp angenommen: Einsen in den Feldern 3, 5 und 6, die nicht benachbart sind; "
    "jedes Feld ist ein eigener Block.",
    [KV(3, vals(3, MEHRHEIT), [Block(T("11-"), 0), Block(T("1-1"), 5), Block(T("-11"), 2)], final="dnf",
        title="y₁: angenommen", legend="below"),
     KV(3, vals(3, {3, 5, 6}), [Block(T("011"), 3), Block(T("101"), 1), Block(T("110"), 4)], final="dnf",
        title="y₂: knapp angenommen", legend="below")], gap=56)

fig("t05_kv3_buendel_gemeinsam.svg", "Zwei Ausgänge, gemeinsam minimiert",
    "Dieselben zwei KV-Diagramme. Links y1 mit den Einzelfeldern 3 und 5 und dem Zweierblock a und b aus den Feldern 6 und "
    "7. Rechts y2 mit den Einzelfeldern 3, 5 und 6. Die Einzelfelder 3 und 5 sind in beiden Diagrammen in derselben "
    "Linienart gezeichnet, weil beide Ausgänge dieselben UND-Terme nutzen.",
    [KV(3, vals(3, MEHRHEIT), [Block(T("011"), 3), Block(T("101"), 1), Block(T("11-"), 0)],
        title="y₁: angenommen", legend="below"),
     KV(3, vals(3, {3, 5, 6}), [Block(T("011"), 3), Block(T("101"), 1), Block(T("110"), 4)],
        title="y₂: knapp angenommen", legend="below")], gap=56)

# Übungsblatt 5 ---------------------------------------------------------------
fig("t05_lab_a1.svg", "Musterlösung Aufgabe 1 a und b",
    "Zwei KV-Diagramme für drei Variablen. Links Aufgabe 1 a: Einsen in den Feldern 0, 1, 4, 5 und 7; Viererblock der "
    "beiden linken Spalten (nicht b) und Zweierblock der Felder 5 und 7 (a und c). Rechts Aufgabe 1 b: Einsen in den "
    "Feldern 0, 2, 3, 4, 6 und 7; Viererblock der beiden äußeren Spalten, am Rand offen (nicht c), und Viererblock der "
    "beiden rechten Spalten (b).",
    [KV(3, vals(3, {0, 1, 4, 5, 7}), [Block(T("-0-"), 0), Block(T("1-1"), 1)], final="dnf", title="a)"),
     KV(3, vals(3, {0, 2, 3, 4, 6, 7}), [Block(T("--0"), 0), Block(T("-1-"), 1)], final="dnf", title="b)")])

fig("t05_lab_a1c.svg", "Musterlösung Aufgabe 1 c",
    "KV-Diagramm für drei Variablen mit Einsen in den Feldern 1, 2, 4 und 7 und Nullen in den übrigen Feldern. Die Einsen "
    "bilden ein Schachbrettmuster: Kein Feld mit einer 1 hat ein benachbartes Feld mit einer 1.",
    [KV(3, vals(3, {1, 2, 4, 7}))])

A2 = {0, 2, 3, 7, 8, 10, 11, 12, 14, 15}
fig("t05_lab_a2_pi.svg", "Musterlösung Aufgabe 2: alle Primimplikanten",
    "KV-Diagramm für vier Variablen mit Einsen in den Feldern 0, 2, 3, 7, 8, 10, 11, 12, 14 und 15. Eingezeichnet sind "
    "alle fünf Primimplikanten, jeweils Viererblöcke: die vier Eckfelder (nicht b und nicht d), die Felder 12, 14, 8 und 10 "
    "(a und nicht d), die Spalte cd gleich 11 (c und d), die Felder 3, 2, 11 und 10 (nicht b und c) und die Felder 15, 14, "
    "11 und 10 (a und c). Die letzten beiden sind überflüssig.",
    [KV(4, vals(4, A2), [Block(T("-0-0"), 0, level=0), Block(T("1--0"), 1, level=1), Block(T("--11"), 2, level=0),
                         Block(T("-01-"), 3, level=2, note=" überflüssig"),
                         Block(T("1-1-"), 4, level=3, note=" überflüssig")], final="dnf")])

fig("t05_lab_a2_knf.svg", "Musterlösung Aufgabe 2 b: Blöcke aus Nullen",
    "Dasselbe KV-Diagramm mit Blöcken aus Nullen. Nullen in den Feldern 1, 4, 5, 6, 9 und 13. Blöcke: die Spalte cd gleich "
    "01 mit den Feldern 1, 5, 13 und 9 (c oder nicht d) und die Felder 4 und 6 (a oder nicht b oder d).",
    [KV(4, vals(4, A2), [Block(T("--01"), 0, "null", level=0), Block(T("01-0"), 1, "null", level=0)], final="knf")])

WUERFEL = {"y₁": ({1, 3, 5}, T("--1")), "y₂": ({2, 3, 4, 5, 6}, None), "y₃": ({4, 5, 6}, T("1--")),
           "y₄": ({6}, T("11-"))}
fig("t05_lab_a3_wuerfel.svg", "Musterlösung Aufgabe 3 a: Würfelanzeige",
    "Vier KV-Diagramme für drei Variablen in zwei Reihen, je eines für y1 bis y4, mit X in den Feldern 0 und 7. y1: Einsen in 1, 3, 5, "
    "Viererblock der mittleren Spalten (c). y2: Einsen in 2, 3, 4, 5, 6; Viererblock der unteren Zeile (a) und Viererblock "
    "der rechten Spalten (b). y3: Einsen in 4, 5, 6; Viererblock der unteren Zeile (a). y4: Eins in 6; Zweierblock der "
    "Felder 7 und 6 (a und b).",
    [KV(3, vals(3, {1, 3, 5}, {0, 7}), [Block(T("--1"), 0)], final="dnf", title="y₁", legend="below"),
     KV(3, vals(3, {2, 3, 4, 5, 6}, {0, 7}), [Block(T("1--"), 0), Block(T("-1-"), 1)], final="dnf", title="y₂",
        legend="below"),
     KV(3, vals(3, {4, 5, 6}, {0, 7}), [Block(T("1--"), 0)], final="dnf", title="y₃", legend="below"),
     KV(3, vals(3, {6}, {0, 7}), [Block(T("11-"), 0)], final="dnf", title="y₄", legend="below")], gap=56, cols=2)

fig("t05_lab_a3_buendel.svg", "Musterlösung Aufgabe 3 b: gemeinsamer Term",
    "Zwei KV-Diagramme für drei Variablen. Links y1 mit Einsen in den Feldern 1, 3, 4, 5, 7: Viererblock der mittleren "
    "Spalten (c) und Einzelfeld 4 (a und nicht b und nicht c). Rechts y2 mit Einsen in den Feldern 2, 3, 4, 6, 7: "
    "Viererblock der rechten Spalten (b) und dasselbe Einzelfeld 4.",
    [KV(3, vals(3, {1, 3, 4, 5, 7}), [Block(T("--1"), 0), Block(T("100"), 1)], title="y₁", legend="below"),
     KV(3, vals(3, {2, 3, 4, 6, 7}), [Block(T("-1-"), 2), Block(T("100"), 1)], title="y₂", legend="below")], gap=56)

MONAT = {1, 3, 5, 7, 8, 10, 12}
fig("t05_lab_a4.svg", "Musterlösung Aufgabe 4: Monate mit 31 Tagen",
    "Zwei KV-Diagramme für vier Variablen mit Einsen in den Feldern 1, 3, 5, 7, 8, 10, 12 und X in den Feldern 0, 13, 14, "
    "15. Links Blöcke aus Einsen: die Felder 1, 3, 5, 7 (nicht a und d) und die Felder 12, 14, 8, 10 (a und nicht d). "
    "Rechts Blöcke aus Nullen: die Felder 0, 2, 4, 6 (a oder d) und die Felder 13, 15, 9, 11 (nicht a oder nicht d).",
    [KV(4, vals(4, MONAT, {0, 13, 14, 15}), [Block(T("0--1"), 0), Block(T("1--0"), 1)], final="dnf",
        title="disjunktiv", legend="below"),
     KV(4, vals(4, MONAT, {0, 13, 14, 15}), [Block(T("0--0"), 0, "null"), Block(T("1--1"), 1, "null")], final="knf",
        title="konjunktiv", legend="below")], gap=56)

fig("t05_lab_a6a.svg", "Musterlösung Aufgabe 6 a: zwei minimale Formen",
    "Zwei KV-Diagramme für drei Variablen mit Einsen in den Feldern 0, 1, 2, 5, 6 und 7. Links die Auswahl: Felder 0 und 1 "
    "(nicht a und nicht b), Felder 5 und 7 (a und c), Felder 2 und 6 (b und nicht c). Rechts die andere Auswahl: Felder 0 "
    "und 2 (nicht a und nicht c), Felder 7 und 6 (a und b), Felder 1 und 5 (nicht b und c).",
    [KV(3, vals(3, {0, 1, 2, 5, 6, 7}), [Block(T("00-"), 0), Block(T("1-1"), 1), Block(T("-10"), 2)], final="dnf",
        title="Auswahl 1", legend="below"),
     KV(3, vals(3, {0, 1, 2, 5, 6, 7}), [Block(T("0-0"), 0), Block(T("11-"), 1), Block(T("-01"), 2)], final="dnf",
        title="Auswahl 2", legend="below")], gap=56)

fig("t05_lab_a6b.svg", "Musterlösung Aufgabe 6 b: Füllstandssteuerung",
    "Zwei KV-Diagramme für die drei Sensoren u, m, o (Zeile u, Spalten mo) mit X in den Feldern 1, 2, 3 und 5. Links die "
    "Pumpe p mit Einsen in den Feldern 0 und 4: Viererblock der Felder 0, 1, 4, 5 (nicht m). Rechts der Alarm w mit einer "
    "Eins in Feld 7: Viererblock der mittleren Spalten (o).",
    [KV(3, vals(3, {0, 4}, {1, 2, 3, 5}), [Block(T("-0-"), 0)], final="dnf", title="Pumpe p", legend="below",
        func="p", names="umo"),
     KV(3, vals(3, {7}, {1, 2, 3, 5}), [Block(T("--1"), 1)], final="dnf", title="Alarm w", legend="below",
        func="w", names="umo")], gap=56)


# ---------------------------------------------------------------------------
# Gatterschaltung der Bündelminimierung (Werkzeug aus termin04_gatter.py)
# ---------------------------------------------------------------------------
def buendel_schaltung() -> gt.Figure:
    f = gt.Figure(980, 660, "Bündel: angenommen und knapp angenommen",
                  "Links laufen sechs senkrechte Signalschienen a, NICHT a, b, NICHT b, c, NICHT c. Vier UND-Gatter "
                  "bilden von oben nach unten a und b, nicht a und b und c, a und nicht b und c sowie a und b und nicht c. "
                  "Das obere ODER-Gatter mit dem Ausgang y1 erhält die Ausgänge der ersten drei UND-Gatter, das untere "
                  "ODER-Gatter mit dem Ausgang y2 die Ausgänge der letzten drei. Die Ausgänge des zweiten und dritten "
                  "UND-Gatters verzweigen an Punkten zu beiden ODER-Gattern; eine Leitung kreuzt dabei ohne Punkt.")
    xs = {"a": 70, "b": 250, "c": 430}
    y_inv = 90
    rails = {}
    for v, x in xs.items():
        inv = gt.Gate(f"N{v}", x + 35, y_inv - 25, "1", [v], neg_out=True)
        f.gates.append(inv)
        rails[(v, True)] = x
        rails[(v, False)] = inv.out_pin[0] + 25
        f.terminals.append(gt.Terminal(v, x, 40, side="top"))
    terms = [("ab", (True, True, None)), ("m3", (False, True, True)), ("m5", (True, False, True)),
             ("m6", (True, True, False))]
    stage = []
    top = 150
    for k, (name, pol) in enumerate(terms):
        ins = [v for v, p in zip("abc", pol) if p is not None]
        g = gt.Gate(f"U{k}", 590, top, "&", ins, pitch=30)
        stage.append((g, [(v, p) for v, p in zip("abc", pol) if p is not None]))
        top += g.height + 35
    f.gates += [g for g, _ in stage]
    last = {}
    for g, lits in stage:
        for i, key in enumerate(lits):
            last[key] = max(last.get(key, 0), g.in_pin(i)[1])
    for v, x in xs.items():
        inv = next(g for g in f.gates if g.name == f"N{v}")
        xr = rails[(v, False)]
        f.wire((x, 40), (x, last[(v, True)]))
        f.dot(x, y_inv)
        f.wire((x, y_inv), inv.in_pin(0))
        f.wire(inv.out_pin, (xr, y_inv), (xr, last[(v, False)]))
        f.labels += gt.var(xr + 8, y_inv + 34, v, neg=True, size=20, anchor="start")
    for g, lits in stage:
        for i, key in enumerate(lits):
            px, py = g.in_pin(i)
            xr = rails[key]
            if abs(py - last[key]) > gt.EPS:
                f.dot(xr, py)
            f.wire((xr, py), (px, py))
    outs = [g.out_pin for g, _ in stage]
    # Eingangsreihenfolge so gewählt, dass sich nur eine Leitung kreuzt:
    # ODER-Gatter y1: a∧b, m3, m5; ODER-Gatter y2: m5, m3, m6.
    o1 = gt.Gate("O1", 800, outs[0][1] - 20, "≥1", ["ab", "m3", "m5"], pitch=30)
    o2 = gt.Gate("O2", 800, outs[3][1] - 80, "≥1", ["m5", "m3", "m6"], pitch=30)
    f.gates += [o1, o2]
    f.wire(outs[0], o1.in_pin(0))
    f.wire(outs[3], o2.in_pin(2))
    # m3 verzweigt bei x = 700 (außen), m5 bei x = 730 (innen)
    for (ox, oy), xb, i1, i2 in ((outs[1], 700, 1, 1), (outs[2], 730, 2, 0)):
        p1, p2 = o1.in_pin(i1), o2.in_pin(i2)
        f.wire((ox, oy), (xb, oy))
        f.wire((xb, oy), (xb, p1[1]), p1)
        f.wire((xb, oy), (xb, p2[1]), p2)
        f.dot(xb, oy)
    f.terminals.append(gt.Terminal("y₁", 920, o1.out_pin[1], is_input=False, side="right"))
    f.terminals.append(gt.Terminal("y₂", 920, o2.out_pin[1], is_input=False, side="right"))
    f.wire(o1.out_pin, (920, o1.out_pin[1]))
    f.wire(o2.out_pin, (920, o2.out_pin[1]))
    f.expect["y₁"] = lambda e: (e["a"] + e["b"] + e["c"]) >= 2
    f.expect["y₂"] = lambda e: (e["a"] + e["b"] + e["c"]) == 2
    return f


# ---------------------------------------------------------------------------
# Würfel (Aufgabe 3): Lage der Augen
# ---------------------------------------------------------------------------
def wuerfel_svg() -> str:
    size, pad, r = 240, 40, 19
    pos = {"y₁": [(0, 0)], "y₂": [(-1, -1), (1, 1)], "y₃": [(1, -1), (-1, 1)], "y₄": [(-1, 0), (1, 0)]}
    cx = cy = pad + size / 2
    d = 72
    body = [f'<rect x="0" y="0" width="{size + 2 * pad}" height="{size + 2 * pad}" fill="#FFFFFF"/>',
            f'<rect x="{pad}" y="{pad}" width="{size}" height="{size}" rx="34" fill="#FFFFFF" stroke="{LINE}" '
            f'stroke-width="3"/>']
    for name, pts in pos.items():
        for px, py in pts:
            x, y = cx + px * d, cy + py * d
            body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#F5F5F7" stroke="{LINE}" stroke-width="2.5"/>')
            body.append(text(x, y + 7, name, 18, weight="600"))
    w = size + 2 * pad
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{w}" viewBox="0 0 {w} {w}" role="img">\n'
            "<title>Lage der sieben Leuchtdioden der Würfelanzeige</title>\n"
            "<desc>Quadratische Würfelfläche mit sieben runden Leuchtdioden. In der Mitte y1. Oben links und unten rechts "
            "je y2. Oben rechts und unten links je y3. Mitte links und Mitte rechts je y4.</desc>\n"
            f"{STYLE_CSS}\n" + "\n".join(body) + "\n</svg>\n")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for fg in FIGURES:
        check(fg)
        (OUT / fg.name).write_text(render(fg), encoding="utf-8", newline="\n")
        print(f"{fg.name}: geprüft und geschrieben")
    f = buendel_schaltung()
    gt.check(f, "t05_buendel_schaltung.svg")
    (OUT / "t05_buendel_schaltung.svg").write_text(f.render(), encoding="utf-8", newline="\n")
    print("t05_buendel_schaltung.svg: geprüft und geschrieben")
    (OUT / "t05_lab_wuerfel.svg").write_text(wuerfel_svg(), encoding="utf-8", newline="\n")
    print("t05_lab_wuerfel.svg: geschrieben")


if __name__ == "__main__":
    sys.exit(main())
