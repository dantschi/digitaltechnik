#!/usr/bin/env python3
"""Erzeugt die Abbildungen zu Termin 6 (Kombinatorische Schaltungskomponenten I).

Aufruf aus dem Repository-Stamm (nur Python-Standardbibliothek):

    python3 code/abbildungen/termin06_addierer.py

Ausgabe nach assets/images/ (Folien: t06_*; Übungsblatt 6: t06_lab_*):

- t06_halbaddierer.svg     Halbaddierer aus XOR und UND
- t06_va_block.svg         Volladdierer als Baustein mit seinen Anschlüssen
- t06_volladdierer.svg     Volladdierer aus zwei Halbaddierern und einem ODER-Gatter
- t06_rca4.svg             4-Bit-Ripple-Carry-Addierer aus vier Volladdierern
- t06_rca4_beispiel.svg    derselbe Addierer mit den Werten von 0110 + 0111
- t06_addsub4.svg          Addier-Subtrahier-Werk mit Steuereingang M und Überlauf V
- t06_komparator1.svg      1-Bit-Komparator mit den Ausgängen G, E, L
- t06_gleichheit4.svg      Gleichheit zweier 4-Bit-Werte aus vier XNOR und einem UND
- t06_kaskade.svg          8-Bit-Komparator aus zwei 4-Bit-Komparatoren mit Kaskadeneingängen
- t06_lab_a1_kv.svg        Musterlösung Aufgabe 1: KV-Diagramme von s und c_out
- t06_lab_a3_kv.svg        Musterlösung Aufgabe 3: KV-Diagramme von G und E (2 Bit)

Gatterschaltungen verwenden die Schaltzeichen nach IEC 60617 und die Prüfung aus
termin04_gatter.py: Aus der Geometrie wird die Verbindungsliste gewonnen und die
Schaltung über alle Eingangsbelegungen simuliert. Blockschaltbilder (Volladdierer,
Komparatoren) werden aus einer Netzliste gezeichnet; geprüft werden orthogonale
Leitungen, keine Leitung durch einen Block, die Lage der Anschlüsse auf dem Blockrand
und die Funktion der Netzliste über alle Eingangsbelegungen (4-Bit-Addierer und
Addier-Subtrahier-Werk: 512 Belegungen, 8-Bit-Vergleich: 65 536). Die KV-Diagramme
prüft das Werkzeug aus termin05_kv.py (zulässige Blöcke, minimale Kosten).
"""

from __future__ import annotations

import itertools
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import termin04_gatter as gt  # noqa: E402  (Gatter, Verbindungsprüfung, Simulation)
import termin05_kv as kv  # noqa: E402  (KV-Diagramme mit Prüfung)

OUT = Path(__file__).resolve().parents[2] / "assets" / "images"

TEXT = "#1D1D1F"
LINE = "#656D76"
RED = "#E2001A"

BLOCK_STYLE = f"""<style>
  text {{ font-family: Inter, 'Segoe UI', sans-serif; fill: {TEXT}; }}
  .blk {{ fill: #FFFFFF; stroke: {LINE}; stroke-width: 2.5; }}
  .gate {{ fill: #FFFFFF; stroke: {LINE}; stroke-width: 2.5; }}
  .neg {{ fill: #FFFFFF; stroke: {LINE}; stroke-width: 2.5; }}
  .wire {{ fill: none; stroke: {LINE}; stroke-width: 2.5; stroke-linejoin: miter; stroke-linecap: square; }}
  .bus {{ fill: none; stroke: {LINE}; stroke-width: 5; }}
  .dot {{ fill: {LINE}; stroke: none; }}
  .grp {{ fill: none; stroke: {LINE}; stroke-width: 1.6; stroke-dasharray: 7 5; }}
  .val {{ fill: {RED}; }}
  .sec {{ fill: {LINE}; }}
</style>"""


# ---------------------------------------------------------------------------
# Beschriftungen mit Index (tiefgestellt über tspan, damit jede Schrift passt)
# ---------------------------------------------------------------------------
def name(base: str, idx: str | None = None, size: float = 22, tail: str = "") -> str:
    """Signalname mit tiefgestelltem Index und optionalem Zusatz (etwa ' = 1')."""
    s = base
    if idx:
        d = size * 0.3
        s += f'<tspan font-size="{size * 0.7:.0f}" dy="{d:.1f}">{idx}</tspan>'
        if tail:
            s += f'<tspan dy="{-d:.1f}">{tail.replace(" ", "\u00a0")}</tspan>'
    else:
        s += tail
    return s


FILL = {"sec": LINE, "val": RED}
XOR = '<tspan font-family="DejaVu Sans, sans-serif" font-size="15">⊕</tspan>' 


def text(x, y, s, size=22, anchor="middle", weight="600", cls=None) -> str:
    # Inline-Stil statt Klasse, damit die Farbe auch in den Gatterabbildungen (anderes Stylesheet) gilt.
    c = f' style="fill: {FILL[cls]}"' if cls else ""
    return (f'<text{c} x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{weight}">{s}</text>')


# ---------------------------------------------------------------------------
# Gatterschaltungen (Prüfung mit termin04_gatter.check)
# ---------------------------------------------------------------------------
def term(fig: gt.Figure, n: str, x: float, y: float, is_input=True) -> None:
    fig.terminals.append(gt.Terminal(n, x, y, is_input=is_input, side="none"))


def halbaddierer() -> gt.Figure:
    f = gt.Figure(560, 270, "Halbaddierer",
                  "Schaltung mit den Eingängen a und b links. a und b führen auf ein XOR-Gatter (Kennzeichen =1), "
                  "dessen Ausgang die Summe s ist, und über Abzweigungen auf ein UND-Gatter (Kennzeichen &amp;), dessen "
                  "Ausgang der Übertrag c ist. Die Abzweigung von a kreuzt die Leitung von b ohne Verbindung.")
    x = gt.Gate("X", 240, 50, "=1", ["a", "b"])
    u = gt.Gate("U", 240, 170, "&", ["a", "b"])
    f.gates += [x, u]
    term(f, "a", 50, 70)
    term(f, "b", 50, 110)
    term(f, "s", 380, 90, False)
    term(f, "c", 380, 210, False)
    f.wire((50, 70), (240, 70))
    f.wire((140, 70), (140, 190), (240, 190))
    f.dot(140, 70)
    f.wire((50, 110), (240, 110))
    f.wire((100, 110), (100, 230), (240, 230))
    f.dot(100, 110)
    f.wire(x.out_pin, (380, 90))
    f.wire(u.out_pin, (380, 210))
    f.labels += [text(40, 78, "a", anchor="end"), text(40, 118, "b", anchor="end"),
                 text(392, 98, "s", anchor="start"), text(392, 218, "c", anchor="start"),
                 text(412, 98, "(Summe)", 20, anchor="start", weight="normal"),
                 text(412, 218, "(Übertrag)", 20, anchor="start", weight="normal")]
    f.expect = {"s": lambda e: e["a"] != e["b"], "c": lambda e: e["a"] and e["b"]}
    return f


def volladdierer() -> gt.Figure:
    f = gt.Figure(860, 430, "Volladdierer aus zwei Halbaddierern",
                  "Schaltung mit den Eingängen c_in, a und b links. Halbaddierer 1, gestrichelt umrahmt, besteht aus "
                  "einem XOR-Gatter für a und b, dessen Ausgang a XOR b ist, und einem UND-Gatter für a und b. "
                  "Halbaddierer 2, ebenfalls gestrichelt umrahmt, verknüpft a XOR b mit c_in: Sein XOR-Gatter liefert "
                  "die Summe s, sein UND-Gatter den Term c_in UND (a XOR b). Ein ODER-Gatter verknüpft diesen Term mit "
                  "a UND b zum Übertrag c_out.")
    x1 = gt.Gate("X1", 220, 60, "=1", ["a", "b"])
    u1 = gt.Gate("U1", 220, 300, "&", ["a", "b"])
    x2 = gt.Gate("X2", 480, 60, "=1", ["cin", "p"])
    u2 = gt.Gate("U2", 480, 220, "&", ["cin", "p"])
    o = gt.Gate("O", 640, 260, "≥1", ["h", "g"])
    f.gates += [x1, u1, x2, u2, o]
    term(f, "cin", 40, 40)
    term(f, "a", 40, 80)
    term(f, "b", 40, 120)
    term(f, "s", 760, 100, False)
    term(f, "cout", 760, 300, False)
    f.wire((40, 80), (220, 80))
    f.wire((140, 80), (140, 320), (220, 320))
    f.dot(140, 80)
    f.wire((40, 120), (220, 120))
    f.wire((100, 120), (100, 360), (220, 360))
    f.dot(100, 120)
    f.wire((40, 40), (440, 40), (440, 240), (480, 240))
    f.wire((440, 80), (480, 80))
    f.dot(440, 80)
    f.wire(x1.out_pin, (400, 100), (400, 280), (480, 280))
    f.wire((400, 120), (480, 120))
    f.dot(400, 120)
    f.wire(u1.out_pin, (600, 340), (600, 320), (640, 320))
    f.wire(u2.out_pin, (580, 260), (580, 280), (640, 280))
    f.wire(x2.out_pin, (760, 100))
    f.wire(o.out_pin, (760, 300))
    f.labels += [
        '<rect class="grp" x="198" y="50" width="104" height="340" rx="10" fill="none" stroke="#656D76" '
        'stroke-width="1.6" stroke-dasharray="7 5"/>',
        '<rect class="grp" x="458" y="52" width="104" height="258" rx="10" fill="none" stroke="#656D76" '
        'stroke-width="1.6" stroke-dasharray="7 5"/>',
        text(250, 416, "Halbaddierer 1", 19, weight="normal"),
        text(510, 34, "Halbaddierer 2", 19, weight="normal"),
        text(340, 92, f"a {XOR} b", 18, weight="normal", cls="sec"),
        text(440, 332, "a ∧ b", 18, weight="normal", cls="sec"),
        text(30, 48, name("c", "in"), anchor="end"),
        text(30, 88, "a", anchor="end"), text(30, 128, "b", anchor="end"),
        text(772, 108, "s", anchor="start"), text(772, 308, name("c", "out"), anchor="start"),
    ]
    f.expect = {"s": lambda e: (e["a"] + e["b"] + e["cin"]) % 2 == 1,
                "cout": lambda e: (e["a"] + e["b"] + e["cin"]) >= 2}
    return f


def komparator1() -> gt.Figure:
    f = gt.Figure(560, 380, "1-Bit-Komparator",
                  "Schaltung mit den Eingängen a und b links und drei Gattern untereinander. Oben ein UND-Gatter mit "
                  "Negationskreis am Eingang b: Ausgang G, a größer b. In der Mitte ein XOR-Gatter mit Negationskreis "
                  "am Ausgang (XNOR): Ausgang E, a gleich b. Unten ein UND-Gatter mit Negationskreis am Eingang a: "
                  "Ausgang L, a kleiner b. Die Abzweigungen von a und b kreuzen sich an zwei Stellen ohne Verbindung.")
    g = gt.Gate("G", 260, 40, "&", ["a", "b"], neg_in=(1,))
    e = gt.Gate("E", 260, 160, "=1", ["a", "b"], neg_out=True)
    l_ = gt.Gate("L", 260, 280, "&", ["a", "b"], neg_in=(0,))
    f.gates += [g, e, l_]
    term(f, "a", 50, 60)
    term(f, "b", 50, 100)
    for n, gate in (("G", g), ("E", e), ("L", l_)):
        term(f, n, 400, gate.out_pin[1], False)
        f.wire(gate.out_pin, (400, gate.out_pin[1]))
    f.wire((50, 60), g.in_pin(0))
    f.wire((150, 60), (150, 300), l_.in_pin(0))
    f.wire((150, 180), e.in_pin(0))
    f.dot(150, 60)
    f.dot(150, 180)
    f.wire((50, 100), g.in_pin(1))
    f.wire((110, 100), (110, 340), l_.in_pin(1))
    f.wire((110, 220), e.in_pin(1))
    f.dot(110, 100)
    f.dot(110, 220)
    f.labels += [text(40, 68, "a", anchor="end"), text(40, 108, "b", anchor="end")]
    for n, gate, rel in (("G", g, "a &gt; b"), ("E", e, "a = b"), ("L", l_, "a &lt; b")):
        y = gate.out_pin[1] + 8
        f.labels += [text(412, y, n, anchor="start"), text(440, y, f"({rel})", 20, anchor="start", weight="normal")]
    f.expect = {"G": lambda v: v["a"] and not v["b"], "E": lambda v: v["a"] == v["b"],
                "L": lambda v: (not v["a"]) and v["b"]}
    return f


def gleichheit4() -> gt.Figure:
    f = gt.Figure(640, 500, "Gleichheit zweier 4-Bit-Werte",
                  "Vier XNOR-Gatter, Kennzeichen =1 mit Negationskreis am Ausgang, untereinander. Jedes vergleicht ein "
                  "Bitpaar: a3 mit b3, a2 mit b2, a1 mit b1, a0 mit b0. Ihre Ausgänge führen auf ein UND-Gatter mit "
                  "vier Eingängen, dessen Ausgang E genau dann 1 ist, wenn alle vier Bitpaare gleich sind.")
    xs = []
    for k, i in enumerate((3, 2, 1, 0)):
        top = 40 + k * 110
        x = gt.Gate(f"X{i}", 220, top, "=1", [f"a{i}", f"b{i}"], neg_out=True)
        xs.append(x)
        f.gates.append(x)
        for j, v in enumerate(("a", "b")):
            px, py = x.in_pin(j)
            term(f, f"{v}{i}", 80, py)
            f.wire((80, py), (px, py))
            f.labels.append(text(70, py + 8, name(v, str(i)), anchor="end"))
    u = gt.Gate("U", 380, 165, "&", ["e3", "e2", "e1", "e0"])
    f.gates.append(u)
    xv = [340, 355, 355, 340]
    for k, x in enumerate(xs):
        ox, oy = x.out_pin
        f.wire((ox, oy), (xv[k], oy), (xv[k], u.in_pin(k)[1]), u.in_pin(k))
    term(f, "E", 500, u.out_pin[1], False)
    f.wire(u.out_pin, (500, u.out_pin[1]))
    f.labels += [text(512, u.out_pin[1] + 8, "E", anchor="start"),
                 text(540, u.out_pin[1] + 8, "(A = B)", 20, anchor="start", weight="normal")]
    f.expect = {"E": lambda v: all(v[f"a{i}"] == v[f"b{i}"] for i in range(4))}
    return f


# ---------------------------------------------------------------------------
# Blockschaltbilder: Zeichnung und Netzliste
# ---------------------------------------------------------------------------
@dataclass
class Box:
    name: str
    x: float
    y: float
    w: float
    h: float
    lines: list[str]                       # Beschriftung im Block (zentriert)
    size: int = 24

    def contains(self, p) -> bool:
        return self.x - gt.EPS <= p[0] <= self.x + self.w + gt.EPS and self.y - gt.EPS <= p[1] <= self.y + self.h + gt.EPS

    def on_edge(self, p) -> bool:
        x, y = p
        on_v = (abs(x - self.x) < gt.EPS or abs(x - self.x - self.w) < gt.EPS) and self.y <= y <= self.y + self.h
        on_h = (abs(y - self.y) < gt.EPS or abs(y - self.y - self.h) < gt.EPS) and self.x <= x <= self.x + self.w
        return on_v or on_h


@dataclass
class BlockFig:
    width: int
    height: int
    title: str
    desc: str
    boxes: list[Box] = field(default_factory=list)
    gates: list[gt.Gate] = field(default_factory=list)
    wires: list[list[tuple[float, float]]] = field(default_factory=list)
    buses: list[list[tuple[float, float]]] = field(default_factory=list)
    dots: list[tuple[float, float]] = field(default_factory=list)
    labels: list[str] = field(default_factory=list)
    pins: list[tuple[str, tuple[float, float]]] = field(default_factory=list)   # (Block, Anschluss)

    def wire(self, *pts):
        self.wires.append([(float(x), float(y)) for x, y in pts])

    def render(self) -> str:
        body = [f'<rect x="0" y="0" width="{self.width}" height="{self.height}" fill="#FFFFFF"/>']
        for w in self.wires:
            body.append(f'<polyline class="wire" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in w)}"/>')
        for w in self.buses:
            body.append(f'<polyline class="bus" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in w)}"/>')
        for b in self.boxes:
            body.append(f'<rect class="blk" x="{b.x:.1f}" y="{b.y:.1f}" width="{b.w:.1f}" height="{b.h:.1f}" rx="6"/>')
            n = len(b.lines)
            for i, s in enumerate(b.lines):
                y = b.y + b.h / 2 + (i - (n - 1) / 2) * (b.size + 6) + b.size * 0.36
                body.append(text(b.x + b.w / 2, y, s, b.size if i == 0 else b.size - 5, weight="600" if i == 0 else "normal"))
        for g in self.gates:
            body += g.svg()
        for x, y in self.dots:
            body.append(f'<circle class="dot" cx="{x:.1f}" cy="{y:.1f}" r="5"/>')
        body += self.labels
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" '
                f'viewBox="0 0 {self.width} {self.height}" role="img">\n<title>{self.title}</title>\n'
                f"<desc>{self.desc}</desc>\n{BLOCK_STYLE}\n" + "\n".join(body) + "\n</svg>\n")


def check_geometry(fig: BlockFig, fname: str) -> None:
    """Orthogonale Leitungen, keine Leitung durch einen Block oder ein Gatter, Anschlüsse auf dem Blockrand."""
    err = []
    rects = [(b.name, b.x, b.y, b.x + b.w, b.y + b.h) for b in fig.boxes]
    for g in fig.gates:
        x0, y0, x1, y1 = g.rect()
        rects.append((g.name, x0 - (2 * gt.R if g.neg_in else 0), y0, x1 + (2 * gt.R if g.neg_out else 0), y1))
    for (n1, *r1), (n2, *r2) in itertools.combinations(rects, 2):
        if r1[0] < r2[2] and r2[0] < r1[2] and r1[1] < r2[3] and r2[1] < r1[3]:
            err.append(f"{n1} und {n2} überlappen")
    for k, w in enumerate(fig.wires + fig.buses):
        for a, b in zip(w, w[1:]):
            if not (abs(a[0] - b[0]) < gt.EPS or abs(a[1] - b[1]) < gt.EPS):
                err.append(f"Leitung {k}: schräges Segment {a}-{b}")
            sx0, sx1 = sorted((a[0], b[0]))
            sy0, sy1 = sorted((a[1], b[1]))
            for n, x0, y0, x1, y1 in rects:
                if sx0 < x1 - 1 and sx1 > x0 + 1 and sy0 < y1 - 1 and sy1 > y0 + 1:
                    err.append(f"Leitung {k} läuft durch {n}")
    boxes = {b.name: b for b in fig.boxes}
    for bn, p in fig.pins:
        if not boxes[bn].on_edge(p):
            err.append(f"Anschluss {p} liegt nicht auf dem Rand von {bn}")
        if not any(p in (w[0], w[-1]) for w in fig.wires + fig.buses):
            err.append(f"An Anschluss {p} von {bn} endet keine Leitung")
    if err:
        raise SystemExit(f"{fname}:\n  " + "\n  ".join(err))


def volladdierer_logik(a: int, b: int, c: int) -> tuple[int, int]:
    """Netzliste des Volladdierers aus zwei Halbaddierern und einem ODER (wie in t06_volladdierer.svg)."""
    p, g = a ^ b, a & b
    s, h = p ^ c, p & c
    return s, g | h


def rca(a: int, b: int, c0: int, n: int = 4) -> tuple[int, list[int]]:
    """Ripple-Carry-Addierer aus n Volladdierern; liefert Summe und Überträge c_0 … c_n."""
    c, s = [c0], 0
    for i in range(n):
        si, ci = volladdierer_logik((a >> i) & 1, (b >> i) & 1, c[-1])
        s |= si << i
        c.append(ci)
    return s, c


def check_rca() -> None:
    for a, b, c0 in itertools.product(range(16), range(16), (0, 1)):
        s, c = rca(a, b, c0)
        assert s + 16 * c[4] == a + b + c0, (a, b, c0)


def signed4(x: int) -> int:
    return x - 16 if x & 8 else x


def check_addsub() -> None:
    for a, b, m in itertools.product(range(16), range(16), (0, 1)):
        bb = b ^ (15 * m)                     # XOR je Bit mit M
        s, c = rca(a, bb, m)
        cc, v = c[4], c[4] ^ c[3]
        if m == 0:
            assert s == (a + b) % 16 and cc == int(a + b >= 16)
            r = signed4(a) + signed4(b)
        else:
            assert s == (a - b) % 16 and cc == int(a >= b)
            r = signed4(a) - signed4(b)
        assert v == int(not -8 <= r <= 7), (a, b, m)


def vergleicher4(a: int, b: int, kg: int, ke: int, kl: int) -> tuple[int, int, int]:
    """4-Bit-Vergleicher mit Kaskadeneingängen: Bei Gleichheit entscheiden die Kaskadeneingänge."""
    eigen_g, eigen_e, eigen_l = int(a > b), int(a == b), int(a < b)
    return eigen_g | (eigen_e & kg), eigen_e & ke, eigen_l | (eigen_e & kl)


def check_kaskade() -> None:
    for a, b in itertools.product(range(256), repeat=2):
        gl, el, ll = vergleicher4(a & 15, b & 15, 0, 1, 0)
        g, e, l_ = vergleicher4(a >> 4, b >> 4, gl, el, ll)
        assert (g, e, l_) == (int(a > b), int(a == b), int(a < b)), (a, b)


# --- Volladdierer als Baustein ----------------------------------------------
def va_block() -> BlockFig:
    f = BlockFig(560, 300, "Volladdierer als Baustein",
                 "Rechteckiger Block mit der Aufschrift VA. Oben führen die Eingänge a und b hinein, rechts der "
                 "Übertragseingang c_in. Links tritt der Übertragsausgang c_out aus, unten die Summe s.")
    b = Box("VA", 200, 90, 160, 120, ["VA"], 30)
    f.boxes.append(b)
    f.wire((245, 30), (245, 90))
    f.wire((315, 30), (315, 90))
    f.wire((440, 150), (360, 150))
    f.wire((200, 150), (120, 150))
    f.wire((280, 210), (280, 270))
    f.pins += [("VA", (245, 90)), ("VA", (315, 90)), ("VA", (360, 150)), ("VA", (200, 150)), ("VA", (280, 210))]
    f.labels += [text(245, 22, "a"), text(315, 22, "b"), text(452, 158, name("c", "in"), anchor="start"),
                 text(108, 158, name("c", "out"), anchor="end"), text(280, 294, "s")]
    return f


# --- 4-Bit-Ripple-Carry-Addierer ---------------------------------------------
def rca_figure(werte: tuple[int, int, int] | None) -> BlockFig:
    if werte:
        a, b, c0 = werte
        s, c = rca(a, b, c0)
        title = "Ripple-Carry-Addierer: 0110 + 0111"
        desc = ("Vier Volladdierer nebeneinander, Stelle 3 links, Stelle 0 rechts, wie bei der schriftlichen Addition. "
                "Oben die Eingänge mit ihren Werten in Rot: a3 = 0, b3 = 0, a2 = 1, b2 = 1, a1 = 1, b1 = 1, a0 = 0, "
                "b0 = 1. Der Übertrag läuft von rechts nach links: c0 = 0, c1 = 0, c2 = 1, c3 = 1, c4 = 0. Unten die "
                "Summenbits s3 = 1, s2 = 1, s1 = 0, s0 = 1, also 1101.")
    else:
        title = "4-Bit-Ripple-Carry-Addierer"
        desc = ("Vier Volladdierer (VA) nebeneinander, Stelle 3 links, Stelle 0 rechts, wie bei der schriftlichen "
                "Addition. Jeder erhält von oben die Bits a_i und b_i und gibt unten das Summenbit s_i aus. Der "
                "Übertrag c0 tritt rechts in Stelle 0 ein; jeder Übertragsausgang führt in den Übertragseingang der "
                "links benachbarten Stelle (c1, c2, c3). Der Übertrag c4 aus Stelle 3 ist das Übertragsflag C.")
    f = BlockFig(1040, 390, title, desc)
    y0, w, h = 150, 130, 110
    ym = y0 + h / 2
    xs = {k: 140 + (3 - k) * 210 for k in range(4)}
    for k in range(4):
        x0 = xs[k]
        f.boxes.append(Box(f"VA{k}", x0, y0, w, h, ["VA"]))
        for name_, dx in (("a", 35), ("b", 95)):
            f.wire((x0 + dx, 70), (x0 + dx, y0))
            f.pins.append((f"VA{k}", (x0 + dx, y0)))
            f.labels.append(text(x0 + dx, 60, name(name_, str(k))))
            if werte:
                bit = ((a if name_ == "a" else b) >> k) & 1
                f.labels.append(text(x0 + dx + 9, 116, str(bit), 22, anchor="start", cls="val"))
        f.wire((x0 + 65, y0 + h), (x0 + 65, 330))
        f.pins.append((f"VA{k}", (x0 + 65, y0 + h)))
        f.labels.append(text(x0 + 65, 358, name("s", str(k))))
        if werte:
            f.labels.append(text(x0 + 74, 302, str((s >> k) & 1), 22, anchor="start", cls="val"))
        # Übertragseingang (rechts) und -ausgang (links)
        f.pins += [(f"VA{k}", (x0 + w, ym)), (f"VA{k}", (x0, ym))]
        if k < 3:
            f.wire((x0, ym), (xs[k + 1] + w, ym))
            xm = (x0 + xs[k + 1] + w) / 2
            f.labels.append(text(xm, ym - 12, name("c", str(k + 1), 21), 21))
            if werte:
                f.labels.append(text(xm, ym + 32, str(c[k + 1]), 22, cls="val"))
    f.wire((xs[0] + w + 70, ym), (xs[0] + w, ym))
    f.labels.append(text(xs[0] + w + 80, ym + 8, name("c", "0"), anchor="start"))
    if werte:
        f.labels.append(text(xs[0] + w + 35, ym + 32, str(c[0]), 22, cls="val"))
    f.wire((xs[3], ym), (30, ym))
    f.labels.append(text(82, ym - 12, name("c", "4", 21, " = C"), 21))
    if werte:
        f.labels.append(text(82, ym + 32, str(c[4]), 22, cls="val"))
    return f


# --- Addier-Subtrahier-Werk --------------------------------------------------
def addsub_figure() -> BlockFig:
    f = BlockFig(1180, 700, "Addier-Subtrahier-Werk mit 4 Bit",
                 "Vier Volladdierer nebeneinander, Stelle 3 links, Stelle 0 rechts. Die Bits a3 bis a0 führen von oben "
                 "direkt in die Volladdierer. Jedes Bit b_i führt zuerst in ein XOR-Gatter, dessen zweiter Eingang der "
                 "Steuereingang M ist; der XOR-Ausgang führt in den b-Eingang des Volladdierers. M kommt von rechts, "
                 "verläuft waagerecht über alle XOR-Gatter und führt außerdem in den Übertragseingang c0 der Stelle 0. "
                 "Die Überträge laufen von rechts nach links. Der Übertrag c4 aus Stelle 3 ist das Übertragsflag C. "
                 "Ein weiteres XOR-Gatter unten links verknüpft c4 und c3 zum Überlaufflag V. Unten treten die "
                 "Summenbits s3 bis s0 aus. Die Leitung M kreuzt die Leitungen der Eingänge ohne Verbindung.")
    y0, w, h = 330, 170, 110
    ym = y0 + h / 2
    xs = {k: 180 + (3 - k) * 230 for k in range(4)}
    ybus = 170
    xm_right = 1120
    for k in range(4):
        x0 = xs[k]
        f.boxes.append(Box(f"VA{k}", x0, y0, w, h, ["VA"]))
        # a_i direkt
        f.wire((x0 + 20, 60), (x0 + 20, y0))
        f.pins.append((f"VA{k}", (x0 + 20, y0)))
        f.labels.append(text(x0 + 20, 50, name("a", str(k))))
        # b_i über XOR mit M
        g = gt.Gate(f"X{k}", x0 + 82, 200, "=1", ["M", f"b{k}"])
        f.gates.append(g)
        f.wire((x0 + 60, 60), (x0 + 60, 260), g.in_pin(1))
        f.labels.append(text(x0 + 60, 50, name("b", str(k))))
        f.wire(g.out_pin, (x0 + 155, 240), (x0 + 155, y0))
        f.pins.append((f"VA{k}", (x0 + 155, y0)))
        # Abgriff von M
        if k == 3:
            f.wire((xm_right, ybus), (x0 + 71, ybus), (x0 + 71, 220), g.in_pin(0))
        else:
            f.wire((x0 + 71, ybus), (x0 + 71, 220), g.in_pin(0))
            f.dots.append((x0 + 71, ybus))
        # Summe
        f.wire((x0 + 85, y0 + h), (x0 + 85, 495))
        f.pins.append((f"VA{k}", (x0 + 85, y0 + h)))
        f.labels.append(text(x0 + 85, 522, name("s", str(k))))
        f.pins += [(f"VA{k}", (x0 + w, ym)), (f"VA{k}", (x0, ym))]
        if k < 3:
            f.wire((x0, ym), (xs[k + 1] + w, ym))
            f.labels.append(text((x0 + xs[k + 1] + w) / 2, ym - 12, name("c", str(k + 1), 21), 21))
    # M auch auf c0
    xb = 1080
    f.wire((xb, ybus), (xb, ym), (xs[0] + w, ym))
    f.dots.append((xb, ybus))
    f.labels += [text(xm_right + 10, ybus + 8, "M", anchor="start"),
                 text(xs[0] + w + 12, ym - 12, name("c", "0", 21), 21, anchor="start")]
    # Übertrag C und Überlauf V
    xc = 120
    f.wire((xs[3], ym), (70, ym))
    f.labels.append(text(60, ym + 8, "C", anchor="end"))
    f.labels.append(text(150, ym - 12, name("c", "4", 21), 21))
    v = gt.Gate("XV", 200, 560, "=1", ["c4", "c3"])
    f.gates.append(v)
    f.wire((xc, ym), (xc, 580), v.in_pin(0))
    f.dots.append((xc, ym))
    xbr = xs[3] - 30 + w + 60
    f.wire((xbr, ym), (xbr, 670), (160, 670), (160, 620), v.in_pin(1))
    f.dots.append((xbr, ym))
    f.wire(v.out_pin, (310, 600))
    f.labels.append(text(322, 608, "V", anchor="start"))
    return f


# --- Kaskadierte Komparatoren --------------------------------------------------
def kaskade_figure() -> BlockFig:
    f = BlockFig(985, 350, "8-Bit-Komparator aus zwei 4-Bit-Komparatoren",
                 "Zwei Blöcke 4-Bit-Komparator nebeneinander. Der rechte vergleicht die niederwertigen Hälften a3 bis "
                 "a0 und b3 bis b0, der linke die höherwertigen a7 bis a4 und b7 bis b4; die Eingänge kommen jeweils "
                 "als 4 Bit breite Leitungen von oben. Jeder Block hat rechts drei Kaskadeneingänge für größer, gleich "
                 "und kleiner und links die Ausgänge G, E, L. Die Ausgänge des rechten Blocks führen in die "
                 "Kaskadeneingänge des linken, beschriftet mit G, E, L und dem Index N für niederwertig. Die Kaskadeneingänge des rechten Blocks liegen fest auf 0, 1 und 0. "
                 "Die Ausgänge des linken Blocks sind das Ergebnis G, E, L des 8-Bit-Komparators.")
    y0, w, h = 130, 190, 190
    ys = [y0 + 50, y0 + 95, y0 + 140]
    xh, xl = 230, 600
    for nm, x0, top in (("H", xh, ("a", "7…4", "b", "7…4")), ("N", xl, ("a", "3…0", "b", "3…0"))):
        f.boxes.append(Box(nm, x0, y0, w, h, []))
        f.labels.append(text(x0 + w / 2, y0 + h - 14, "4-Bit-Komparator", 18, weight="normal"))
        for j, dx in enumerate((55, 135)):
            f.buses.append([(x0 + dx, 55), (x0 + dx, y0)])
            f.pins.append((nm, (x0 + dx, y0)))
            f.labels.append(f'<line x1="{x0 + dx - 9:.1f}" y1="{95:.1f}" x2="{x0 + dx + 9:.1f}" y2="{80:.1f}" '
                            f'stroke="{LINE}" stroke-width="2"/>')
            f.labels.append(text(x0 + dx + 12, 106, "4", 16, anchor="start", weight="normal"))
            base, idx = top[2 * j], top[2 * j + 1]
            f.labels.append(text(x0 + dx, 45, name(base, idx, 20), 20))
        for y, out_n, in_n in zip(ys, ("G", "E", "L"), ("&gt;", "=", "&lt;")):
            f.pins += [(nm, (x0, y)), (nm, (x0 + w, y))]
            f.labels.append(text(x0 + 10, y + 7, out_n, 20, anchor="start"))
            f.labels.append(text(x0 + w - 10, y + 7, in_n, 20, anchor="end"))
    for y, cnst, lab in zip(ys, ("0", "1", "0"), ("G", "E", "L")):
        f.wire((xl, y), (xh + w, y))
        f.labels.append(text((xl + xh + w) / 2, y - 8, name(lab, "N", 19), 19))
        f.wire((xl + w + 50, y), (xl + w, y))
        f.labels.append(text(xl + w + 62, y + 8, cnst, 22, anchor="start"))
        f.wire((xh, y), (140, y))
        f.labels.append(text(130, y + 8, lab, anchor="end"))
    f.labels.append(text(xl + w + 12, y0 + 12, "Kaskadeneingänge", 17, anchor="start", weight="normal", cls="sec"))
    return f


# ---------------------------------------------------------------------------
# KV-Diagramme für die Musterlösungen
# ---------------------------------------------------------------------------
def kv_figures() -> list[kv.Figure]:
    kv.SUB_TSPAN = True                    # Indizes tiefgestellt statt als Unicode-Zeichen (₀ sonst wie „o“)
    figs = []
    va = ("a", "b", "cᵢₙ")
    figs.append(kv.Figure(
        "t06_lab_a1_kv.svg", "KV-Diagramme des Volladdierers",
        "Zwei KV-Diagramme für drei Variablen, Zeile a, Spalten b und c_in. Links die Summe s mit Einsen in den Feldern "
        "1, 2, 4 und 7: Die Einsen bilden ein Schachbrettmuster, keine zwei Einsen sind benachbart. Rechts der Übertrag "
        "c_out mit Einsen in den Feldern 3, 5, 6 und 7 und drei Zweierblöcken, die sich im Feld 7 überlappen: a und b, "
        "a und c_in, b und c_in.",
        [kv.KV(3, kv.vals(3, {1, 2, 4, 7}), [], title="s", names=va, caption_text="keine zwei Einsen benachbart"),
         kv.KV(3, kv.vals(3, {3, 5, 6, 7}), [kv.Block(kv.T("11-"), 0), kv.Block(kv.T("1-1"), 1),
                                              kv.Block(kv.T("-11"), 2)],
               final="dnf", title=name("c", "out", 22), names=va)],
        gap=40))
    cmp_ = ("a₁", "a₀", "b₁", "b₀")
    figs.append(kv.Figure(
        "t06_lab_a3_kv.svg", "KV-Diagramme des 2-Bit-Komparators",
        "Zwei KV-Diagramme für vier Variablen, Zeilen a1 a0, Spalten b1 b0. Links G (A größer B) mit Einsen in den "
        "Feldern 4, 8, 9, 12, 13 und 14 und drei Blöcken: ein Viererblock aus 8, 9, 12, 13 für a1 und nicht b1, ein "
        "Zweierblock aus 4 und 12 für a0 und nicht b1 und nicht b0 und ein Zweierblock aus 12 und 14 für a1 und a0 "
        "und nicht b0. Rechts E (A gleich B) mit Einsen nur in den Feldern 0, 5, 10 und 15 auf der Diagonale; keine "
        "zwei Einsen sind benachbart.",
        [kv.KV(4, kv.vals(4, {4, 8, 9, 12, 13, 14}), [kv.Block(kv.T("1-0-"), 0), kv.Block(kv.T("-100"), 1),
                                                      kv.Block(kv.T("11-0"), 2)],
               final="dnf", title="G", names=cmp_, legend="below"),
         kv.KV(4, kv.vals(4, {0, 5, 10, 15}), [], title="E", names=cmp_, caption_text="keine zwei Einsen benachbart")],
        gap=50))
    return figs


# ---------------------------------------------------------------------------
def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    check_rca()
    check_addsub()
    check_kaskade()
    print("Netzlisten geprüft: 4-Bit-Addierer (512), Addier-Subtrahier-Werk (1024), 8-Bit-Kaskade (65536)")
    for fname, fn in (("t06_halbaddierer.svg", halbaddierer), ("t06_volladdierer.svg", volladdierer),
                      ("t06_komparator1.svg", komparator1), ("t06_gleichheit4.svg", gleichheit4)):
        f = fn()
        gt.check(f, fname)
        (OUT / fname).write_text(f.render(), encoding="utf-8", newline="\n")
        print(f"{fname}: geprüft und geschrieben")
    for fname, f in (("t06_va_block.svg", va_block()), ("t06_rca4.svg", rca_figure(None)),
                     ("t06_rca4_beispiel.svg", rca_figure((0b0110, 0b0111, 0))),
                     ("t06_addsub4.svg", addsub_figure()), ("t06_kaskade.svg", kaskade_figure())):
        check_geometry(f, fname)
        (OUT / fname).write_text(f.render(), encoding="utf-8", newline="\n")
        print(f"{fname}: geprüft und geschrieben")
    for fg in kv_figures():
        kv.check(fg)
        (OUT / fg.name).write_text(kv.render(fg), encoding="utf-8", newline="\n")
        print(f"{fg.name}: geprüft und geschrieben")


if __name__ == "__main__":
    sys.exit(main())
