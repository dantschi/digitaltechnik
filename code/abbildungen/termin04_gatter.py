#!/usr/bin/env python3
"""Erzeugt die Gatterschaltungen zu Termin 4 (Logische Funktionen & Normalformen).

Aufruf aus dem Repository-Stamm (nur Python-Standardbibliothek):

    python3 code/abbildungen/termin04_gatter.py

Ausgabe nach assets/images/ (Folien: t04_*; Übungsblatt 4: t04_lab_*):

- t04_grundgatter.svg       NICHT, UND, ODER
- t04_erweiterte_gatter.svg NAND, NOR, XOR, XNOR
- t04_beispiel.svg          Schaltung zu y = (a ∧ ¬b) ∨ (b ∧ c)
- t04_mehrheit_dnf.svg      Mehrheitsentscheid als DNF (UND-ODER, mit Invertern)
- t04_mehrheit_knf.svg      Mehrheitsentscheid als KNF (ODER-UND, mit Invertern)
- t04_mehrheit_nand.svg     minimale disjunktive Form in NAND-NAND-Struktur
- t04_mehrheit_nor.svg      minimale konjunktive Form in NOR-NOR-Struktur
- t04_nand_grund.svg        NICHT, UND, ODER aus NAND-Gattern
- t04_negationskreise.svg   NAND = ODER mit negierten Eingängen, NOR = UND mit negierten Eingängen
- t04_xor_4nand.svg         XOR aus vier NAND-Gattern
- t04_lab_netz.svg          Übungsblatt 4, Aufgabe 1 c: Gatternetz lesen
- t04_lab_tresor.svg        Aufgabe 3: Tresorsteuerung mit UND und ODER
- t04_lab_tresor_nand.svg   Musterlösung Aufgabe 3 b
- t04_lab_tresor_nor.svg    Musterlösung Aufgabe 3 c
- t04_lab_nor_grund.svg     Musterlösung Aufgabe 3 a: NICHT, UND, ODER aus NOR-Gattern
- t04_lab_warnleuchte_nand.svg  Musterlösung Aufgabe 4
- t04_lab_xnor_4nor.svg     Aufgabe 6 a: Schaltung aus vier NOR-Gattern
- t04_lab_treppe3.svg       Musterlösung Aufgabe 6 c: zwei XOR-Gatter in Kette

Schaltzeichen nach IEC 60617 (Rechteckform; Normtext für diesen Kurs nicht im
Volltext eingesehen): & (UND), ≥1 (ODER), =1 (XOR mit zwei Eingängen), 1 (Puffer,
mit Negationskreis NICHT); ein kleiner Kreis am Anschluss bedeutet Negation.
Leitungen sind orthogonal; ein Punkt markiert eine Verbindung, Kreuzungen ohne Punkt
sind nicht verbunden.

Selbstprüfung (bei jedem Aufruf): Aus der Geometrie jeder Abbildung wird die
Verbindungsliste extrahiert (Leitungsenden, Verbindungspunkte, Anschlüsse). Geprüft
werden orthogonale Leitungen, keine Leitung durch ein Gatter, keine überlappenden
Leitungen verschiedener Netze, Punkte genau an Abzweigungen und nie auf Kreuzungen,
genau eine Quelle je Netz sowie die logische Funktion über alle Eingangsbelegungen.
"""

from __future__ import annotations

import itertools
import sys
from dataclasses import dataclass, field
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "assets" / "images"

TEXT = "#1D1D1F"
LINE = "#656D76"

STYLE = f"""<style>
  text {{ font-family: Inter, 'Segoe UI', sans-serif; fill: {TEXT}; }}
  .gate {{ fill: #FFFFFF; stroke: {LINE}; stroke-width: 2.5; }}
  .neg {{ fill: #FFFFFF; stroke: {LINE}; stroke-width: 2.5; }}
  .wire {{ fill: none; stroke: {LINE}; stroke-width: 2.5; stroke-linejoin: miter; stroke-linecap: square; }}
  .dot {{ fill: {LINE}; stroke: none; }}
  .bar {{ stroke: {TEXT}; stroke-width: 2; }}
</style>"""

GW = 60          # Gatterbreite
R = 6            # Radius des Negationskreises
FONT = 22        # Beschriftungen

OPS = {
    "&": lambda v: all(v),
    "≥1": lambda v: any(v),
    "=1": lambda v: sum(v) == 1,   # nur mit zwei Eingängen verwendet (dort = XOR)
    "1": lambda v: v[0],
}


@dataclass
class Gate:
    name: str
    x: float
    top: float
    kind: str
    inputs: list[str]                 # Netznamen (nur für Erwartung/Prüfung, Verbindung kommt aus der Geometrie)
    neg_out: bool = False
    neg_in: tuple[int, ...] = ()
    pitch: float = 40

    @property
    def n(self) -> int:
        return len(self.inputs)

    @property
    def height(self) -> float:
        return max(50.0, 40 + self.pitch * (self.n - 1))

    def in_pin(self, i: int) -> tuple[float, float]:
        y = self.top + self.height / 2 if self.n == 1 else self.top + 20 + self.pitch * i
        x = self.x - (2 * R if i in self.neg_in else 0)
        return (x, y)

    @property
    def out_pin(self) -> tuple[float, float]:
        return (self.x + GW + (2 * R if self.neg_out else 0), self.top + self.height / 2)

    def rect(self) -> tuple[float, float, float, float]:
        return (self.x, self.top, self.x + GW, self.top + self.height)

    def eval(self, vals: list[bool]) -> bool:
        vals = [(not v) if i in self.neg_in else v for i, v in enumerate(vals)]
        if self.kind == "=1":
            assert len(vals) == 2, "=1 im Kurs nur mit zwei Eingängen"
        r = OPS[self.kind](vals)
        return (not r) if self.neg_out else r

    def svg(self) -> list[str]:
        x0, y0, x1, y1 = self.rect()
        label = self.kind.replace("&", "&amp;")
        size = 26 if self.kind in ("&", "1") else 23
        out = [f'<rect class="gate" x="{x0:.1f}" y="{y0:.1f}" width="{GW}" height="{self.height:.1f}"/>',
               f'<text x="{(x0 + x1) / 2:.1f}" y="{(y0 + y1) / 2 + size * 0.36:.1f}" font-size="{size}" '
               f'text-anchor="middle" font-weight="600">{label}</text>']
        if self.neg_out:
            out.append(f'<circle class="neg" cx="{x1 + R:.1f}" cy="{(y0 + y1) / 2:.1f}" r="{R}"/>')
        for i in self.neg_in:
            px, py = self.in_pin(i)
            out.append(f'<circle class="neg" cx="{px + R:.1f}" cy="{py:.1f}" r="{R}"/>')
        return out


@dataclass
class Terminal:
    name: str           # Signalname (Netzquelle bei Eingängen)
    x: float
    y: float
    is_input: bool = True
    neg: bool = False   # Überstrich über dem Namen
    side: str = "left"  # Lage der Beschriftung: left, right, top


@dataclass
class Figure:
    width: int
    height: int
    title: str
    desc: str
    gates: list[Gate] = field(default_factory=list)
    terminals: list[Terminal] = field(default_factory=list)
    wires: list[list[tuple[float, float]]] = field(default_factory=list)
    dots: list[tuple[float, float]] = field(default_factory=list)
    labels: list[str] = field(default_factory=list)
    # erwartete Funktion: Name des Ausgangs -> Funktion der Eingänge (dict)
    expect: dict = field(default_factory=dict)

    def wire(self, *pts):
        self.wires.append([(float(x), float(y)) for x, y in pts])

    def dot(self, x, y):
        self.dots.append((float(x), float(y)))

    def render(self) -> str:
        body = [f'<rect x="0" y="0" width="{self.width}" height="{self.height}" fill="#FFFFFF"/>']
        for w in self.wires:
            pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in w)
            body.append(f'<polyline class="wire" points="{pts}"/>')
        for g in self.gates:
            body += g.svg()
        for x, y in self.dots:
            body.append(f'<circle class="dot" cx="{x:.1f}" cy="{y:.1f}" r="5"/>')
        for t in self.terminals:
            body += signal_label(t)
        body += self.labels
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" '
                f'viewBox="0 0 {self.width} {self.height}" role="img">\n<title>{self.title}</title>\n'
                f"<desc>{self.desc}</desc>\n{STYLE}\n" + "\n".join(body) + "\n</svg>\n")


def text(x, y, s, size=FONT, anchor="middle", weight="normal") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{weight}">{s}</text>')


def var(x, y, s, neg=False, size=FONT, anchor="middle") -> list[str]:
    """Signalname, bei neg mit Überstrich (Breite für einen Kleinbuchstaben geschätzt)."""
    out = [text(x, y, s, size, anchor, "600")]
    if neg:
        w = 0.62 * size * len(s)
        x0 = {"middle": x - w / 2, "start": x, "end": x - w}[anchor]
        yb = y - 0.82 * size
        out.append(f'<line class="bar" x1="{x0:.1f}" y1="{yb:.1f}" x2="{x0 + w:.1f}" y2="{yb:.1f}"/>')
    return out


def signal_label(t: Terminal) -> list[str]:
    if t.side == "none":
        return []
    if t.side == "left":
        return var(t.x - 10, t.y + 8, t.name, t.neg, anchor="end")
    if t.side == "right":
        return var(t.x + 10, t.y + 8, t.name, t.neg, anchor="start")
    return var(t.x, t.y - 10, t.name, t.neg)  # top


# ---------------------------------------------------------------------------
# Geometrische Prüfung und Extraktion der Verbindungsliste
# ---------------------------------------------------------------------------
EPS = 0.01


def on_segment(p, a, b) -> bool:
    (x, y), (x1, y1), (x2, y2) = p, a, b
    if abs(x1 - x2) < EPS:
        return abs(x - x1) < EPS and min(y1, y2) - EPS <= y <= max(y1, y2) + EPS
    return abs(y - y1) < EPS and min(x1, x2) - EPS <= x <= max(x1, x2) + EPS


def segments(w):
    return list(zip(w, w[1:]))


def check(fig: Figure, fname: str, simulate: bool = True):
    """Geometrie und Verbindungsliste prüfen, danach die Funktion über alle Belegungen simulieren.

    Mit simulate=False (Schaltungen mit Rückkopplung, etwa Latches) endet die Prüfung nach der
    Geometrie und gibt die Netzliste zurück: {"inputs": {Name: Netz}, "outputs": {Name: Netz},
    "gates": [(Gatter, [Eingangsnetze], Ausgangsnetz)]}. Die Simulation übernimmt dann der Aufrufer.
    """
    err = []
    # 1. orthogonal, keine Nullsegmente
    for k, w in enumerate(fig.wires):
        for a, b in segments(w):
            if not (abs(a[0] - b[0]) < EPS or abs(a[1] - b[1]) < EPS):
                err.append(f"Leitung {k}: schräges Segment {a}-{b}")
            if abs(a[0] - b[0]) < EPS and abs(a[1] - b[1]) < EPS:
                err.append(f"Leitung {k}: Nullsegment {a}")
    # 2. Gatter überlappen nicht, Leitungen laufen nicht durch Gatter (inkl. Negationskreise)
    rects = []
    for g in fig.gates:
        x0, y0, x1, y1 = g.rect()
        rects.append((g.name, x0, y0, x1 + (2 * R if g.neg_out else 0), y1))
        # Negationskreise an Eingängen als eigene Flächen: Eine Leitung zu einem nicht negierten
        # Eingang desselben Gatters darf daneben bis an den Gatterrand führen.
        for i in g.neg_in:
            px, py = g.in_pin(i)
            rects.append((f"{g.name}.Kreis{i}", px, py - R, x0, py + R))
    for (n1, *r1), (n2, *r2) in itertools.combinations(rects, 2):
        if r1[0] < r2[2] and r2[0] < r1[2] and r1[1] < r2[3] and r2[1] < r1[3]:
            err.append(f"Gatter {n1} und {n2} überlappen")
    for k, w in enumerate(fig.wires):
        for a, b in segments(w):
            for name, x0, y0, x1, y1 in rects:
                # Segment schneidet das Innere (um 1 px verkleinert)?
                sx0, sx1 = sorted((a[0], b[0]))
                sy0, sy1 = sorted((a[1], b[1]))
                if sx0 < x1 - 1 and sx1 > x0 + 1 and sy0 < y1 - 1 and sy1 > y0 + 1:
                    err.append(f"Leitung {k} läuft durch Gatter {name}")
    # 3. Überlappende Segmente verschiedener Leitungen
    for (i, wi), (j, wj) in itertools.combinations(enumerate(fig.wires), 2):
        for a, b in segments(wi):
            for c, d in segments(wj):
                if abs(a[0] - b[0]) < EPS and abs(c[0] - d[0]) < EPS and abs(a[0] - c[0]) < EPS:
                    lo, hi = max(min(a[1], b[1]), min(c[1], d[1])), min(max(a[1], b[1]), max(c[1], d[1]))
                    if hi - lo > EPS:
                        err.append(f"Leitungen {i} und {j} überlappen senkrecht bei x={a[0]}")
                if abs(a[1] - b[1]) < EPS and abs(c[1] - d[1]) < EPS and abs(a[1] - c[1]) < EPS:
                    lo, hi = max(min(a[0], b[0]), min(c[0], d[0])), min(max(a[0], b[0]), max(c[0], d[0]))
                    if hi - lo > EPS:
                        err.append(f"Leitungen {i} und {j} überlappen waagerecht bei y={a[1]}")
    # 4. Verbindungen: Leitungsende auf anderer Leitung -> verbunden
    parent = list(range(len(fig.wires)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    need_dot = set()
    for i, w in enumerate(fig.wires):
        for e in (w[0], w[-1]):
            touching = [j for j, v in enumerate(fig.wires) if j != i and any(on_segment(e, a, b) for a, b in segments(v))]
            for j in touching:
                parent[find(i)] = find(j)
            # Punkt nötig, wenn mehr als zwei Leitungsstücke zusammentreffen
            arms = 1
            for j in touching:
                v = fig.wires[j]
                if e == v[0] or e == v[-1]:
                    arms += 1
                else:
                    arms += 2
            if arms >= 3:
                need_dot.add((round(e[0], 2), round(e[1], 2)))
        # innere Ecken dürfen keine andere Leitung berühren
        for p in w[1:-1]:
            for j, v in enumerate(fig.wires):
                if j != i and any(on_segment(p, a, b) for a, b in segments(v)):
                    if not (p == v[0] or p == v[-1]):
                        err.append(f"Ecke {p} von Leitung {i} liegt auf Leitung {j}")
    have_dot = {(round(x, 2), round(y, 2)) for x, y in fig.dots}
    if need_dot != have_dot:
        err.append(f"Verbindungspunkte fehlen: {sorted(need_dot - have_dot)}; überzählig: {sorted(have_dot - need_dot)}")
    # Kreuzungen (Inneres mit Innerem) dürfen keinen Punkt tragen
    for (i, wi), (j, wj) in itertools.combinations(enumerate(fig.wires), 2):
        for a, b in segments(wi):
            for c, d in segments(wj):
                if abs(a[0] - b[0]) < EPS and abs(c[1] - d[1]) < EPS:
                    p = (a[0], c[1])
                elif abs(a[1] - b[1]) < EPS and abs(c[0] - d[0]) < EPS:
                    p = (c[0], a[1])
                else:
                    continue
                if on_segment(p, a, b) and on_segment(p, c, d) and p not in (a, b, c, d):
                    if (round(p[0], 2), round(p[1], 2)) in have_dot:
                        err.append(f"Punkt auf Kreuzung {p}")
                    if find(i) == find(j):
                        err.append(f"Netz kreuzt sich selbst bei {p}")
    # 5. Anschlüsse den Netzen zuordnen
    def net_at(p):
        hits = {find(i) for i, w in enumerate(fig.wires) if p in (w[0], w[-1])}
        inner = [i for i, w in enumerate(fig.wires) if p not in (w[0], w[-1]) and any(on_segment(p, a, b) for a, b in segments(w))]
        if inner:
            err.append(f"Anschluss {p} liegt im Inneren einer Leitung")
        if len(hits) != 1:
            err.append(f"Anschluss {p}: {len(hits)} Netze")
            return None
        return hits.pop()

    driver = {}
    for t in fig.terminals:
        if t.is_input:
            n = net_at((t.x, t.y))
            driver.setdefault(n, []).append(("in", t.name))
    for g in fig.gates:
        n = net_at(g.out_pin)
        driver.setdefault(n, []).append(("gate", g.name))
    for n, d in driver.items():
        if len(d) != 1:
            err.append(f"Netz mit {len(d)} Quellen: {d}")
    gate_in = {}
    for g in fig.gates:
        gate_in[g.name] = [net_at(g.in_pin(i)) for i in range(g.n)]
    for i in range(len(fig.wires)):
        if find(i) not in driver:
            err.append(f"Leitung {i} ohne Quelle")
    if err:
        raise SystemExit(f"{fname}:\n  " + "\n  ".join(err))
    if not simulate:
        return {"inputs": {t.name: net_at((t.x, t.y)) for t in fig.terminals if t.is_input},
                "outputs": {t.name: net_at((t.x, t.y)) for t in fig.terminals if not t.is_input},
                "gates": [(g, gate_in[g.name], net_at(g.out_pin)) for g in fig.gates]}
    # 6. Simulation über alle Eingangsbelegungen
    ins = [t.name for t in fig.terminals if t.is_input]
    outs = [t for t in fig.terminals if not t.is_input]
    gates = {g.name: g for g in fig.gates}
    for bits in itertools.product([False, True], repeat=len(ins)):
        env = dict(zip(ins, bits))
        val = {}
        for t in fig.terminals:
            if t.is_input:
                val[net_at((t.x, t.y))] = env[t.name]
        pending = list(gates.values())
        while pending:
            progress = False
            for g in list(pending):
                ns = gate_in[g.name]
                if all(n in val for n in ns):
                    val[net_at(g.out_pin)] = g.eval([val[n] for n in ns])
                    pending.remove(g)
                    progress = True
            if not progress:
                raise SystemExit(f"{fname}: Rückkopplung oder offener Eingang")
        for t in outs:
            got = val[net_at((t.x, t.y))]
            want = fig.expect[t.name](env)
            if got != want:
                raise SystemExit(f"{fname}: falscher Wert für {t.name} bei {env}")


# ---------------------------------------------------------------------------
# Hilfsfunktionen für wiederkehrende Strukturen
# ---------------------------------------------------------------------------
def tie_inputs(fig: Figure, g: Gate, src: tuple[float, float], xj: float) -> None:
    """Beide Eingänge eines Gatters verbinden (NICHT aus NAND bzw. NOR)."""
    (x0, y0), (x1, y1) = g.in_pin(0), g.in_pin(1)
    ym = (y0 + y1) / 2
    fig.wire(src, (xj, ym))
    fig.wire((xj, ym), (xj, y0), (x0, y0))
    fig.wire((xj, ym), (xj, y1), (x1, y1))
    fig.dot(xj, ym)


def connect(fig: Figure, a, b, xm: float | None = None) -> None:
    """Orthogonale Verbindung von a nach b mit senkrechtem Stück bei xm."""
    if abs(a[1] - b[1]) < EPS:
        fig.wire(a, b)
    else:
        fig.wire(a, (xm, a[1]), (xm, b[1]), b)


def maj(e) -> bool:
    return (e["a"] + e["b"] + e["c"]) >= 2


# ---------------------------------------------------------------------------
# Abbildungen
# ---------------------------------------------------------------------------
def panel_gates(kinds, title, desc, width) -> Figure:
    """Nebeneinander stehende Einzelgatter mit Namen."""
    fig = Figure(width, 230, title, desc)
    n = len(kinds)
    step = width / n
    for k, (kind, neg, nin, name, eng, fn) in enumerate(kinds):
        cx = step * (k + 0.5)
        gx = cx - GW / 2
        g = Gate(f"G{k}", gx, 40 if nin == 2 else 55, kind, ["a", "b"][:nin], neg_out=neg)
        fig.gates.append(g)
        for i, s in enumerate(["a", "b"][:nin]):
            px, py = g.in_pin(i)
            tx = px - 50
            t = Terminal(f"{s}{k}", tx, py)
            fig.terminals.append(t)
            fig.wire((tx, py), (px, py))
            fig.labels += var(tx - 10, py + 8, s, anchor="end")
        ox, oy = g.out_pin
        t = Terminal(f"y{k}", ox + 45, oy, is_input=False)
        fig.terminals.append(t)
        fig.wire((ox, oy), (ox + 45, oy))
        fig.labels += var(ox + 55, oy + 8, "y", anchor="start")
        fig.labels.append(text(cx, 172, name, 25, weight="600"))
        fig.labels.append(text(cx, 204, eng, 21))
        fig.expect[f"y{k}"] = (lambda fn, k: lambda e: fn(e[f"a{k}"], e.get(f"b{k}", False)))(fn, k)
    # Terminalbeschriftungen werden über labels gesetzt (Namen tragen den Index)
    for t in fig.terminals:
        t.side = "none"
    return fig


def grundgatter() -> Figure:
    return panel_gates(
        [("1", True, 1, "NICHT", "NOT", lambda a, b: not a),
         ("&", False, 2, "UND", "AND", lambda a, b: a and b),
         ("≥1", False, 2, "ODER", "OR", lambda a, b: a or b)],
        "Grundgatter nach IEC 60617",
        "Drei Schaltzeichen nebeneinander: NICHT als Rechteck mit 1 und Negationskreis am Ausgang, "
        "UND als Rechteck mit dem Zeichen &amp;, ODER als Rechteck mit ≥1. Eingänge links (a, b), Ausgang rechts (y).",
        760)


def erweiterte_gatter() -> Figure:
    return panel_gates(
        [("&", True, 2, "NAND", "NICHT-UND", lambda a, b: not (a and b)),
         ("≥1", True, 2, "NOR", "NICHT-ODER", lambda a, b: not (a or b)),
         ("=1", False, 2, "XOR", "Exklusiv-Oder", lambda a, b: a != b),
         ("=1", True, 2, "XNOR", "Äquivalenz", lambda a, b: a == b)],
        "Erweiterte Gatter nach IEC 60617",
        "Vier Schaltzeichen nebeneinander: NAND (&amp; mit Negationskreis am Ausgang), NOR (≥1 mit Negationskreis), "
        "XOR (=1) und XNOR (=1 mit Negationskreis). Eingänge a und b links, Ausgang y rechts.",
        1000)


def beispiel() -> Figure:
    fig = Figure(760, 300, "Schaltung zu y = (a UND NICHT b) ODER (b UND c)",
                 "Eingang a führt auf das obere UND-Gatter. Eingang b verzweigt an einem Verbindungspunkt: "
                 "ein Zweig geht über ein NICHT-Gatter als NICHT b auf das obere UND-Gatter, der andere auf das untere UND-Gatter. "
                 "Eingang c führt auf das untere UND-Gatter. Die Ausgänge beider UND-Gatter führen auf ein ODER-Gatter mit dem Ausgang y.")
    inv = Gate("N", 220, 95, "1", ["b"], neg_out=True)
    g1 = Gate("U1", 380, 40, "&", ["a", "nb"])
    g2 = Gate("U2", 380, 170, "&", ["b", "c"])
    g3 = Gate("O", 560, 105, "≥1", ["p", "q"])
    fig.gates += [inv, g1, g2, g3]
    fig.terminals += [Terminal("a", 60, 60), Terminal("b", 60, 190), Terminal("c", 60, 230),
                      Terminal("y", 690, g3.out_pin[1], is_input=False, side="right")]
    fig.wire((60, 60), g1.in_pin(0))
    # b: Verzweigung
    fig.wire((60, 190), (160, 190))
    fig.dot(160, 190)
    fig.wire((160, 190), g2.in_pin(0))
    fig.wire((160, 190), (160, inv.in_pin(0)[1]), inv.in_pin(0))
    connect(fig, inv.out_pin, g1.in_pin(1), 330)
    fig.wire((60, 230), g2.in_pin(1))
    connect(fig, g1.out_pin, g3.in_pin(0), 500)
    connect(fig, g2.out_pin, g3.in_pin(1), 500)
    fig.wire(g3.out_pin, (690, g3.out_pin[1]))
    fig.labels += var(300, inv.out_pin[1] - 12, "b", neg=True, size=20)
    fig.expect["y"] = lambda e: (e["a"] and not e["b"]) or (e["b"] and e["c"])
    return fig


def zweistufig_kanonisch(first: str, second: str, terms, title, desc, expect) -> Figure:
    """Zweistufige Normalform mit senkrechten Signalschienen a, ā, b, b̄, c, c̄."""
    fig = Figure(980, 660, title, desc)
    rails = {}
    xs = {"a": 70, "b": 250, "c": 430}
    y_inv = 90
    for v, x in xs.items():
        inv = Gate(f"N{v}", x + 35, y_inv - 25, "1", [v], neg_out=True)
        fig.gates.append(inv)
        rails[(v, True)] = x
        rails[(v, False)] = inv.out_pin[0] + 25
        fig.terminals.append(Terminal(v, x, 40, side="top"))
    # Gatter der ersten Stufe
    top0, gap = 150, 125
    stage1 = []
    for k, t in enumerate(terms):
        g = Gate(f"S{k}", 590, top0 + k * gap, first, ["a", "b", "c"], neg_out=False, pitch=30)
        stage1.append(g)
    fig.gates += stage1
    # Endpunkte der Schienen: letzte Abzweigung
    last = {}
    for k, t in enumerate(terms):
        for i, (v, pol) in enumerate(zip("abc", t)):
            last[(v, pol)] = max(last.get((v, pol), 0), stage1[k].in_pin(i)[1])
    for v, x in xs.items():
        inv = next(g for g in fig.gates if g.name == f"N{v}")
        xr = rails[(v, False)]
        # Schiene der unnegierten Variablen
        fig.wire((x, 40), (x, last[(v, True)]))
        fig.dot(x, y_inv)
        fig.wire((x, y_inv), inv.in_pin(0))
        fig.wire(inv.out_pin, (xr, y_inv), (xr, last[(v, False)]))
        fig.labels += var(xr + 8, y_inv + 34, v, neg=True, size=20, anchor="start")
    for k, t in enumerate(terms):
        for i, (v, pol) in enumerate(zip("abc", t)):
            px, py = stage1[k].in_pin(i)
            xr = rails[(v, pol)]
            if abs(py - last[(v, pol)]) > EPS:
                fig.dot(xr, py)
            fig.wire((xr, py), (px, py))
    # zweite Stufe
    ys = [g.out_pin[1] for g in stage1]
    g2 = Gate("Z", 760, (ys[0] + ys[-1]) / 2 - 20 - 45, second, ["p", "q", "r", "s"], pitch=30)
    fig.gates.append(g2)
    xm = [710, 685, 685, 710]
    for k, g in enumerate(stage1):
        connect(fig, g.out_pin, g2.in_pin(k), xm[k])
    fig.terminals.append(Terminal("y", 890, g2.out_pin[1], is_input=False, side="right"))
    fig.wire(g2.out_pin, (890, g2.out_pin[1]))
    fig.expect["y"] = expect
    return fig


def mehrheit_dnf() -> Figure:
    return zweistufig_kanonisch(
        "&", "≥1", [(False, True, True), (True, False, True), (True, True, False), (True, True, True)],
        "Mehrheitsentscheid als DNF in UND-ODER-Struktur",
        "Links laufen sechs senkrechte Signalschienen a, NICHT a, b, NICHT b, c, NICHT c; die negierten Schienen entstehen "
        "über je ein NICHT-Gatter. Vier UND-Gatter mit je drei Eingängen bilden von oben nach unten die Minterme "
        "NICHT a UND b UND c, a UND NICHT b UND c, a UND b UND NICHT c sowie a UND b UND c. Punkte markieren die Abgriffe "
        "an den Schienen, Kreuzungen ohne Punkt sind nicht verbunden. Ein ODER-Gatter mit vier Eingängen fasst die Minterme "
        "zum Ausgang y zusammen.", maj)


def mehrheit_knf() -> Figure:
    return zweistufig_kanonisch(
        "≥1", "&", [(True, True, True), (True, True, False), (True, False, True), (False, True, True)],
        "Mehrheitsentscheid als KNF in ODER-UND-Struktur",
        "Links laufen sechs senkrechte Signalschienen a, NICHT a, b, NICHT b, c, NICHT c. Vier ODER-Gatter mit je drei "
        "Eingängen bilden von oben nach unten die Maxterme a ODER b ODER c, a ODER b ODER NICHT c, a ODER NICHT b ODER c "
        "sowie NICHT a ODER b ODER c. Ein UND-Gatter mit vier Eingängen verknüpft sie zum Ausgang y.", maj)


def mehrheit_minimal(kind: str, title: str, desc: str) -> Figure:
    fig = Figure(760, 400, title, desc)
    xs = {"a": 90, "b": 150, "c": 210}
    g = [Gate("G1", 320, 40, kind, ["a", "b"], neg_out=True),
         Gate("G2", 320, 160, kind, ["a", "c"], neg_out=True),
         Gate("G3", 320, 280, kind, ["b", "c"], neg_out=True)]
    g4 = Gate("G4", 520, 140, kind, ["p", "q", "r"], neg_out=True)
    fig.gates += g + [g4]
    taps = {"a": [g[0].in_pin(0), g[1].in_pin(0)], "b": [g[0].in_pin(1), g[2].in_pin(0)],
            "c": [g[1].in_pin(1), g[2].in_pin(1)]}
    for v, x in xs.items():
        fig.terminals.append(Terminal(v, x, 30, side="top"))
        (p1x, p1y), (p2x, p2y) = taps[v]
        fig.wire((x, 30), (x, p2y), (p2x, p2y))
        fig.dot(x, p1y)
        fig.wire((x, p1y), (p1x, p1y))
    connect(fig, g[0].out_pin, g4.in_pin(0), 460)
    connect(fig, g[1].out_pin, g4.in_pin(1))
    connect(fig, g[2].out_pin, g4.in_pin(2), 460)
    fig.terminals.append(Terminal("y", 680, g4.out_pin[1], is_input=False, side="right"))
    fig.wire(g4.out_pin, (680, g4.out_pin[1]))
    fig.expect["y"] = maj
    return fig


def mehrheit_nand() -> Figure:
    return mehrheit_minimal(
        "&", "Mehrheitsentscheid in NAND-NAND-Struktur",
        "Drei senkrechte Eingangsleitungen a, b, c. Drei NAND-Gatter mit zwei Eingängen verknüpfen a mit b, a mit c "
        "und b mit c. Ihre Ausgänge führen auf ein NAND-Gatter mit drei Eingängen, dessen Ausgang y ist.")


def mehrheit_nor() -> Figure:
    return mehrheit_minimal(
        "≥1", "Mehrheitsentscheid in NOR-NOR-Struktur",
        "Drei senkrechte Eingangsleitungen a, b, c. Drei NOR-Gatter mit zwei Eingängen verknüpfen a mit b, a mit c "
        "und b mit c. Ihre Ausgänge führen auf ein NOR-Gatter mit drei Eingängen, dessen Ausgang y ist.")


def basis_aus(kind: str, title: str, desc: str, gate_name: str) -> Figure:
    """NICHT, UND und ODER aus NAND- (kind '&') bzw. NOR-Gattern (kind '≥1')."""
    fig = Figure(1140, 300, title, desc)
    nand = kind == "&"
    # Panel 1: NICHT
    g = Gate("P1", 130, 80, kind, ["a", "a"], neg_out=True)
    fig.gates.append(g)
    fig.terminals.append(Terminal("a1", 40, 120))
    tie_inputs(fig, g, (40, 120), 100)
    fig.terminals.append(Terminal("y1", 250, 120, is_input=False))
    fig.wire(g.out_pin, (250, 120))
    fig.expect["y1"] = lambda e: not e["a1"]
    # Panel 2: Doppelnegation (UND aus NAND bzw. ODER aus NOR)
    g1 = Gate("P2a", 400, 80, kind, ["a", "b"], neg_out=True)
    g2 = Gate("P2b", 560, 80, kind, ["x", "x"], neg_out=True)
    fig.gates += [g1, g2]
    fig.terminals += [Terminal("a2", 340, 100), Terminal("b2", 340, 140)]
    fig.wire((340, 100), g1.in_pin(0))
    fig.wire((340, 140), g1.in_pin(1))
    tie_inputs(fig, g2, g1.out_pin, 520)
    fig.terminals.append(Terminal("y2", 680, 120, is_input=False))
    fig.wire(g2.out_pin, (680, 120))
    fig.expect["y2"] = (lambda e: e["a2"] and e["b2"]) if nand else (lambda e: e["a2"] or e["b2"])
    # Panel 3: De Morgan (ODER aus NAND bzw. UND aus NOR)
    ia = Gate("P3a", 830, 20, kind, ["a", "a"], neg_out=True)
    ib = Gate("P3b", 830, 140, kind, ["b", "b"], neg_out=True)
    g3 = Gate("P3c", 970, 80, kind, ["p", "q"], neg_out=True)
    fig.gates += [ia, ib, g3]
    fig.terminals += [Terminal("a3", 770, 60), Terminal("b3", 770, 180)]
    tie_inputs(fig, ia, (770, 60), 800)
    tie_inputs(fig, ib, (770, 180), 800)
    connect(fig, ia.out_pin, g3.in_pin(0), 935)
    connect(fig, ib.out_pin, g3.in_pin(1), 935)
    fig.terminals.append(Terminal("y3", 1090, 120, is_input=False))
    fig.wire(g3.out_pin, (1090, 120))
    fig.expect["y3"] = (lambda e: e["a3"] or e["b3"]) if nand else (lambda e: e["a3"] and e["b3"])
    for t in fig.terminals:
        t.side = "none"
        name = t.name[0]
        fig.labels += var(t.x - 10, t.y + 8, name, anchor="end") if t.is_input else var(t.x + 10, t.y + 8, name, anchor="start")
    n1, n2 = ("UND", "ODER") if nand else ("ODER", "UND")
    fig.labels += [text(150, 270, f"NICHT: 1 {gate_name}", 21, weight="600"),
                   text(505, 270, f"{n1}: 2 {gate_name}", 21, weight="600"),
                   text(925, 270, f"{n2}: 3 {gate_name}", 21, weight="600")]
    return fig


def nand_grund() -> Figure:
    return basis_aus(
        "&", "NICHT, UND und ODER aus NAND-Gattern",
        "Links: ein NAND-Gatter mit verbundenen Eingängen wirkt als NICHT. Mitte: ein NAND-Gatter mit nachgeschaltetem "
        "NAND-Gatter als NICHT ergibt UND (2 Gatter). Rechts: a und b werden je mit einem NAND-Gatter negiert und dann "
        "mit einem dritten NAND-Gatter verknüpft; das ergibt ODER (3 Gatter).", "NAND")


def nor_grund() -> Figure:
    return basis_aus(
        "≥1", "NICHT, ODER und UND aus NOR-Gattern",
        "Links: ein NOR-Gatter mit verbundenen Eingängen wirkt als NICHT. Mitte: ein NOR-Gatter mit nachgeschaltetem "
        "NOR-Gatter als NICHT ergibt ODER (2 Gatter). Rechts: a und b werden je mit einem NOR-Gatter negiert und dann "
        "mit einem dritten NOR-Gatter verknüpft; das ergibt UND (3 Gatter).", "NOR")


def negationskreise() -> Figure:
    fig = Figure(760, 330, "Negationskreise verschieben",
                 "Obere Zeile: ein NAND-Gatter ist gleichwertig zu einem ODER-Gatter mit negierten Eingängen. "
                 "Untere Zeile: ein NOR-Gatter ist gleichwertig zu einem UND-Gatter mit negierten Eingängen.")
    rows = [("&", "≥1", 30), ("≥1", "&", 190)]
    for r, (k1, k2, top) in enumerate(rows):
        g1 = Gate(f"L{r}", 130, top, k1, ["a", "b"], neg_out=True)
        g2 = Gate(f"R{r}", 530, top, k2, ["a", "b"], neg_in=(0, 1))
        fig.gates += [g1, g2]
        for side, g, x0 in (("L", g1, 60), ("R", g2, 460)):
            for i, s in enumerate("ab"):
                px, py = g.in_pin(i)
                fig.terminals.append(Terminal(f"{s}{side}{r}", x0, py, side="none"))
                fig.wire((x0, py), (px, py))
                fig.labels += var(x0 - 10, py + 8, s, anchor="end")
            ox, oy = g.out_pin
            fig.terminals.append(Terminal(f"y{side}{r}", ox + 50, oy, is_input=False, side="none"))
            fig.wire((ox, oy), (ox + 50, oy))
            fig.labels += var(ox + 60, oy + 8, "y", anchor="start")
        fig.labels.append(text(355, top + 52, "=", 40, weight="600"))
        nand = k1 == "&"
        fig.expect[f"yL{r}"] = (lambda r, nand: lambda e: (not (e[f"aL{r}"] and e[f"bL{r}"])) if nand
                                else (not (e[f"aL{r}"] or e[f"bL{r}"])))(r, nand)
        fig.expect[f"yR{r}"] = (lambda r, nand: lambda e: (not e[f"aR{r}"] or not e[f"bR{r}"]) if nand
                                else (not e[f"aR{r}"] and not e[f"bR{r}"]))(r, nand)
    fig.labels += [text(160, 150, "NAND", 20), text(560, 150, "ODER mit negierten Eingängen", 20),
                   text(160, 310, "NOR", 20), text(560, 310, "UND mit negierten Eingängen", 20)]
    return fig


def vier_gatter(kind: str, names, title: str, desc: str, expect) -> Figure:
    """Klassische Vier-Gatter-Struktur (XOR aus vier NAND bzw. Dualschaltung aus vier NOR)."""
    fig = Figure(780, 360, title, desc)
    g1 = Gate("G1", 240, 140, kind, ["a", "b"], neg_out=True)
    g2 = Gate("G2", 420, 60, kind, ["a", "x"], neg_out=True)
    g3 = Gate("G3", 420, 240, kind, ["x", "b"], neg_out=True)
    g4 = Gate("G4", 600, 150, kind, ["u", "v"], neg_out=True)
    fig.gates += [g1, g2, g3, g4]
    fig.terminals += [Terminal("a", 60, 80), Terminal("b", 60, 300),
                      Terminal("y", 740, g4.out_pin[1], is_input=False, side="right")]
    fig.wire((60, 80), g2.in_pin(0))
    fig.dot(140, 80)
    fig.wire((140, 80), (140, g1.in_pin(0)[1]), g1.in_pin(0))
    fig.wire((60, 300), g3.in_pin(1))
    fig.dot(170, 300)
    fig.wire((170, 300), (170, g1.in_pin(1)[1]), g1.in_pin(1))
    ox, oy = g1.out_pin
    fig.wire((ox, oy), (360, oy))
    fig.dot(360, oy)
    fig.wire((360, oy), (360, g2.in_pin(1)[1]), g2.in_pin(1))
    fig.wire((360, oy), (360, g3.in_pin(0)[1]), g3.in_pin(0))
    connect(fig, g2.out_pin, g4.in_pin(0), 550)
    connect(fig, g3.out_pin, g4.in_pin(1), 550)
    fig.wire(g4.out_pin, (740, g4.out_pin[1]))
    fig.labels += var(330, oy - 10, names[0], size=20)
    fig.labels += var(520, g2.out_pin[1] - 10, names[1], size=20)
    fig.labels += var(520, g3.out_pin[1] - 10, names[2], size=20)
    for k, g in enumerate((g1, g2, g3, g4), start=1):
        fig.labels.append(text(g.x + GW / 2, g.top - 10, f"G{k}", 18))
    fig.expect["y"] = expect
    return fig


def xor_4nand() -> Figure:
    return vier_gatter(
        "&", ("x", "u", "v"), "XOR aus vier NAND-Gattern",
        "Gatter G1 bildet x = NAND(a, b). G2 verknüpft a mit x zu u, G3 verknüpft x mit b zu v. "
        "G4 verknüpft u und v zum Ausgang y. Alle vier Gatter sind NAND-Gatter mit zwei Eingängen.",
        lambda e: e["a"] != e["b"])


def xnor_4nor() -> Figure:
    return vier_gatter(
        "≥1", ("p", "q", "r"), "Schaltung aus vier NOR-Gattern",
        "Gatter G1 bildet p = NOR(a, b). G2 verknüpft a mit p zu q, G3 verknüpft p mit b zu r. "
        "G4 verknüpft q und r zum Ausgang y. Alle vier Gatter sind NOR-Gatter mit zwei Eingängen.",
        lambda e: e["a"] == e["b"])


def lab_netz() -> Figure:
    fig = Figure(700, 280, "Gatternetz für Aufgabe 1 c",
                 "Eingang a und Eingang b führen auf ein NAND-Gatter mit dem Ausgang p. Eingang b verzweigt außerdem "
                 "zusammen mit Eingang c auf ein XOR-Gatter (=1) mit dem Ausgang q. p und q führen auf ein NAND-Gatter "
                 "mit dem Ausgang y.")
    g1 = Gate("G1", 260, 40, "&", ["a", "b"], neg_out=True)
    g2 = Gate("G2", 260, 160, "=1", ["b", "c"])
    g3 = Gate("G3", 450, 100, "&", ["p", "q"], neg_out=True)
    fig.gates += [g1, g2, g3]
    fig.terminals += [Terminal("a", 60, 60), Terminal("b", 60, 140), Terminal("c", 60, 220),
                      Terminal("y", 600, g3.out_pin[1], is_input=False, side="right")]
    fig.wire((60, 60), g1.in_pin(0))
    fig.wire((60, 140), (160, 140))
    fig.dot(160, 140)
    fig.wire((160, 140), (160, 100), g1.in_pin(1))
    fig.wire((160, 140), (160, 180), g2.in_pin(0))
    fig.wire((60, 220), g2.in_pin(1))
    connect(fig, g1.out_pin, g3.in_pin(0), 400)
    connect(fig, g2.out_pin, g3.in_pin(1), 400)
    fig.wire(g3.out_pin, (600, g3.out_pin[1]))
    fig.labels += var(360, g1.out_pin[1] - 10, "p", size=20)
    fig.labels += var(360, g2.out_pin[1] - 10, "q", size=20)
    fig.expect["y"] = lambda e: (e["a"] and e["b"]) or (e["b"] == e["c"])
    return fig


def lab_tresor() -> Figure:
    fig = Figure(620, 240, "Tresorsteuerung mit UND und ODER",
                 "Eingang d führt direkt auf ein ODER-Gatter. Die Eingänge k und s führen auf ein UND-Gatter, dessen "
                 "Ausgang ebenfalls auf das ODER-Gatter führt. Der Ausgang des ODER-Gatters ist y.")
    g1 = Gate("U", 220, 120, "&", ["k", "s"])
    g2 = Gate("O", 400, 60, "≥1", ["d", "u"])
    fig.gates += [g1, g2]
    fig.terminals += [Terminal("d", 60, 80), Terminal("k", 60, 140), Terminal("s", 60, 180),
                      Terminal("y", 540, g2.out_pin[1], is_input=False, side="right")]
    fig.wire((60, 80), g2.in_pin(0))
    fig.wire((60, 140), g1.in_pin(0))
    fig.wire((60, 180), g1.in_pin(1))
    connect(fig, g1.out_pin, g2.in_pin(1), 340)
    fig.wire(g2.out_pin, (540, g2.out_pin[1]))
    fig.expect["y"] = lambda e: e["d"] or (e["k"] and e["s"])
    return fig


def lab_tresor_nand() -> Figure:
    fig = Figure(640, 280, "Tresorsteuerung aus drei NAND-Gattern",
                 "Ein NAND-Gatter mit verbundenen Eingängen negiert d. Ein zweites NAND-Gatter verknüpft k und s. "
                 "Ein drittes NAND-Gatter verknüpft beide Ergebnisse zum Ausgang y.")
    i = Gate("G1", 180, 40, "&", ["d", "d"], neg_out=True)
    g = Gate("G2", 180, 160, "&", ["k", "s"], neg_out=True)
    o = Gate("G3", 400, 100, "&", ["p", "q"], neg_out=True)
    fig.gates += [i, g, o]
    fig.terminals += [Terminal("d", 60, 80), Terminal("k", 60, 180), Terminal("s", 60, 220),
                      Terminal("y", 560, o.out_pin[1], is_input=False, side="right")]
    tie_inputs(fig, i, (60, 80), 140)
    fig.wire((60, 180), g.in_pin(0))
    fig.wire((60, 220), g.in_pin(1))
    connect(fig, i.out_pin, o.in_pin(0), 330)
    connect(fig, g.out_pin, o.in_pin(1), 330)
    fig.wire(o.out_pin, (560, o.out_pin[1]))
    for k, gg in enumerate((i, g, o), start=1):
        fig.labels.append(text(gg.x + GW / 2, gg.top - 8, f"G{k}", 18))
    fig.expect["y"] = lambda e: e["d"] or (e["k"] and e["s"])
    return fig


def lab_tresor_nor() -> Figure:
    fig = Figure(640, 240, "Tresorsteuerung aus drei NOR-Gattern",
                 "Ein NOR-Gatter verknüpft k und d, ein zweites NOR-Gatter verknüpft d und s; d verzweigt dazu an einem "
                 "Verbindungspunkt. Ein drittes NOR-Gatter verknüpft beide Ergebnisse zum Ausgang y.")
    g1 = Gate("G1", 220, 30, "≥1", ["k", "d"], neg_out=True)
    g2 = Gate("G2", 220, 140, "≥1", ["d", "s"], neg_out=True)
    o = Gate("G3", 420, 85, "≥1", ["p", "q"], neg_out=True)
    fig.gates += [g1, g2, o]
    fig.terminals += [Terminal("k", 60, 50), Terminal("d", 60, 90), Terminal("s", 60, 200),
                      Terminal("y", 580, o.out_pin[1], is_input=False, side="right")]
    fig.wire((60, 50), g1.in_pin(0))
    fig.wire((60, 90), g1.in_pin(1))
    fig.dot(150, 90)
    fig.wire((150, 90), (150, 160), g2.in_pin(0))
    fig.wire((60, 200), g2.in_pin(1))
    connect(fig, g1.out_pin, o.in_pin(0), 350)
    connect(fig, g2.out_pin, o.in_pin(1), 350)
    fig.wire(o.out_pin, (580, o.out_pin[1]))
    for k, gg in enumerate((g1, g2, o), start=1):
        fig.labels.append(text(gg.x + GW / 2, gg.top - 8, f"G{k}", 18))
    fig.expect["y"] = lambda e: e["d"] or (e["k"] and e["s"])
    return fig


def lab_warnleuchte_nand() -> Figure:
    fig = Figure(700, 300, "Warnleuchte aus vier NAND-Gattern",
                 "Ein NAND-Gatter mit verbundenen Eingängen negiert g. Ein NAND-Gatter verknüpft t und v, ein weiteres "
                 "v und NICHT g; v verzweigt dazu an einem Verbindungspunkt. Ein viertes NAND-Gatter verknüpft beide "
                 "Ergebnisse zum Ausgang y.")
    ig = Gate("G1", 170, 180, "&", ["g", "g"], neg_out=True)
    g2 = Gate("G2", 340, 30, "&", ["t", "v"], neg_out=True)
    g3 = Gate("G3", 340, 160, "&", ["v", "ng"], neg_out=True)
    o = Gate("G4", 520, 95, "&", ["p", "q"], neg_out=True)
    fig.gates += [ig, g2, g3, o]
    fig.terminals += [Terminal("t", 60, 50), Terminal("v", 60, 90), Terminal("g", 60, 220),
                      Terminal("y", 660, o.out_pin[1], is_input=False, side="right")]
    fig.wire((60, 50), g2.in_pin(0))
    fig.wire((60, 90), g2.in_pin(1))
    fig.dot(280, 90)
    fig.wire((280, 90), (280, g3.in_pin(0)[1]), g3.in_pin(0))
    tie_inputs(fig, ig, (60, 220), 130)
    fig.wire(ig.out_pin, g3.in_pin(1))
    connect(fig, g2.out_pin, o.in_pin(0), 470)
    connect(fig, g3.out_pin, o.in_pin(1), 470)
    fig.wire(o.out_pin, (660, o.out_pin[1]))
    for k, gg in enumerate((ig, g2, g3, o), start=1):
        fig.labels.append(text(gg.x + GW / 2, gg.top - 8, f"G{k}", 18))
    fig.expect["y"] = lambda e: e["v"] and (e["t"] or not e["g"])
    return fig


def lab_treppe3() -> Figure:
    fig = Figure(620, 240, "Drei Schalter: zwei XOR-Gatter in Kette",
                 "Die Eingänge a und b führen auf ein XOR-Gatter (=1). Dessen Ausgang führt zusammen mit c auf ein "
                 "zweites XOR-Gatter mit dem Ausgang y.")
    g1 = Gate("G1", 200, 40, "=1", ["a", "b"])
    g2 = Gate("G2", 380, 100, "=1", ["p", "c"])
    fig.gates += [g1, g2]
    fig.terminals += [Terminal("a", 60, 60), Terminal("b", 60, 100), Terminal("c", 60, 160),
                      Terminal("y", 540, g2.out_pin[1], is_input=False, side="right")]
    fig.wire((60, 60), g1.in_pin(0))
    fig.wire((60, 100), g1.in_pin(1))
    fig.wire((60, 160), g2.in_pin(1))
    connect(fig, g1.out_pin, g2.in_pin(0), 320)
    fig.wire(g2.out_pin, (540, g2.out_pin[1]))
    fig.expect["y"] = lambda e: (e["a"] + e["b"] + e["c"]) % 2 == 1
    return fig


FIGURES = {
    "t04_grundgatter.svg": grundgatter,
    "t04_erweiterte_gatter.svg": erweiterte_gatter,
    "t04_beispiel.svg": beispiel,
    "t04_mehrheit_dnf.svg": mehrheit_dnf,
    "t04_mehrheit_knf.svg": mehrheit_knf,
    "t04_mehrheit_nand.svg": mehrheit_nand,
    "t04_mehrheit_nor.svg": mehrheit_nor,
    "t04_nand_grund.svg": nand_grund,
    "t04_negationskreise.svg": negationskreise,
    "t04_xor_4nand.svg": xor_4nand,
    "t04_lab_netz.svg": lab_netz,
    "t04_lab_tresor.svg": lab_tresor,
    "t04_lab_tresor_nand.svg": lab_tresor_nand,
    "t04_lab_tresor_nor.svg": lab_tresor_nor,
    "t04_lab_nor_grund.svg": nor_grund,
    "t04_lab_warnleuchte_nand.svg": lab_warnleuchte_nand,
    "t04_lab_xnor_4nor.svg": xnor_4nor,
    "t04_lab_treppe3.svg": lab_treppe3,
}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for fname, make in FIGURES.items():
        fig = make()
        check(fig, fname)
        (OUT / fname).write_text(fig.render(), encoding="utf-8", newline="\n")
        print(f"{fname}: geprüft und geschrieben")


if __name__ == "__main__":
    sys.exit(main())
