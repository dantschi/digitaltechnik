#!/usr/bin/env python3
"""Erzeugt die Abbildungen zu Termin 10 (Register und Zähler).

Aufruf aus dem Repository-Stamm (nur Python-Standardbibliothek):

    python3 code/abbildungen/termin10_register_zaehler.py

Ausgabe nach assets/images/:

- t10_sipo.svg               Schieberegister mit vier D-Flip-Flops (seriell ein, parallel aus)
- t10_piso.svg               Schieberegister mit Ladeeingang: vor jedem D-Flip-Flop ein 2-zu-1-Multiplexer
- t10_asynchronzaehler.svg   3-Bit-Asynchronzähler aus T-Flip-Flops, Q quer an den nächsten Takt (vorwärts)
- t10_lab_rueckwaerts.svg    Übungsblatt: dieselbe Kette mit Q an den nächsten Takt
- t10_synchronzaehler.svg    synchroner 3-Bit-Binärzähler aus T-Flip-Flops und einem UND-Gatter
- t10_mod5.svg               synchroner Modulo-5-Zähler aus D-Flip-Flops mit Rückführschienen
- t10_mod5_kv.svg            KV-Diagramme der Ansteuergleichungen des Modulo-5-Zählers
- t10_lab_mod6_kv.svg        Musterlösung Übungsblatt: KV-Diagramme T2 und T1 des Modulo-6-Zählers
- t10_lab_gray_kv.svg        Musterlösung Übungsblatt: KV-Diagramme D2, D1, D0 des Gray-Code-Zählers

Prüfungen: Blockschaltbilder prüft check_geometry aus termin06_addierer.py (orthogonale
Leitungen, keine Leitung durch einen Block, Anschlüsse auf dem Blockrand). Zusätzlich wird
aus der Geometrie die Verbindungsliste gewonnen (Leitungen sind verbunden, wenn sie sich
an Endpunkten treffen oder ein Endpunkt mit Verbindungspunkt auf einer anderen Leitung
liegt; Kreuzungen ohne Punkt verbinden nicht) und das Schaltwerk simuliert: jedes
Flip-Flop schaltet einen Schritt nach der steigenden Flanke an seinem Takteingang, Gatter
und Multiplexer ohne Laufzeit. Die Ergebnisse werden mit den Zustandsfolgen der
Kursmodelle verglichen. Die KV-Diagramme prüft termin05_kv.py (zulässige Blöcke,
Minimalform). Zeitablaufdiagramme prüft code/pruefung/termin10_rechenpruefung.py.
"""

from __future__ import annotations

import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import termin04_gatter as gt  # noqa: E402
import termin05_kv as kv  # noqa: E402
import termin06_addierer as t6  # noqa: E402
from termin06_addierer import Box, BlockFig, text, name  # noqa: E402
from termin08_speicher import dreieck  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "assets" / "images"
TEXT, LINE = t6.TEXT, t6.LINE
BAR = f"  .bar {{ stroke: {TEXT}; stroke-width: 2; }}\n</style>"
FW, FH = 110, 120          # Flip-Flop-Block


def kreis(x: float, y: float) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="#FFFFFF" stroke="{LINE}" stroke-width="2.5"/>'


def qname(x, y, idx, neg=False, anchor="start", size=22, base="Q") -> list[str]:
    """Signalname mit Index, bei neg mit Überstrich über dem Grundbuchstaben."""
    w_base, w_idx = 0.72 * size, 0.42 * size * len(idx)
    x0 = {"start": x, "end": x - w_base - w_idx, "middle": x - (w_base + w_idx) / 2}[anchor]
    out = [text(x, y, name(base, idx, size), size, anchor=anchor)]
    if neg:
        out.append(f'<line class="bar" x1="{x0 + 1:.1f}" y1="{y - 0.82 * size:.1f}" x2="{x0 + w_base - 1:.1f}" '
                   f'y2="{y - 0.82 * size:.1f}"/>')
    return out


class Schaltung:
    """Zeichnung und Verbindungsliste eines Schaltwerks."""

    def __init__(self, f: BlockFig):
        self.f = f
        self.ffs: list[dict] = []
        self.muxe: list[dict] = []
        self.quellen: dict[str, tuple] = {}

    def ff(self, nm, x, y, typ, qn=False, q=True, w=FW):
        f = self.f
        f.boxes.append(Box(nm, x, y, w, FH, []))
        p = {"in": (x, y + FH / 3), "c": (x, y + 2 * FH / 3)}
        f.labels += [text(x + 10, y + FH / 3 + 7, "1" + typ, 20, anchor="start", weight="normal"),
                     text(x + 26, y + 2 * FH / 3 + 7, "C1", 20, anchor="start", weight="normal"),
                     dreieck(x, y + 2 * FH / 3)]
        f.pins += [(nm, p["in"]), (nm, p["c"])]
        if q:
            p["q"] = (x + w, y + FH / 3)
            f.pins.append((nm, p["q"]))
        if qn:
            p["qn"] = (x + w, y + 2 * FH / 3)
            f.pins.append((nm, p["qn"]))
            f.labels.append(kreis(x + w + 7, y + 2 * FH / 3))
        self.ffs.append({"name": nm, "typ": typ, **p})
        return p

    def mux(self, nm, x, y, w=64, h=130):
        f = self.f
        f.boxes.append(Box(nm, x, y, w, h, []))
        p = {"in0": (x, y + h * 0.28), "in1": (x, y + h * 0.72), "sel": (x + w / 2, y + h), "out": (x + w, y + h / 2)}
        f.labels += [text(x + w / 2, y + 22, "MUX", 15, weight="600"),
                     text(x + 8, p["in0"][1] + 7, "0", 18, anchor="start", weight="normal"),
                     text(x + 8, p["in1"][1] + 7, "1", 18, anchor="start", weight="normal"),
                     text(x + w / 2, y + h - 8, "sel", 16, weight="normal")]
        f.pins += [(nm, p[k]) for k in ("in0", "in1", "sel", "out")]
        self.muxe.append({"name": nm, **p})
        return p

    def quelle(self, nm, p):
        self.quellen[nm] = p

    # -- Verbindungsliste ------------------------------------------------------
    def netze(self, fname):
        wires = self.f.wires
        dots = {(round(x, 1), round(y, 1)) for x, y in self.f.dots}
        r = lambda p: (round(p[0], 1), round(p[1], 1))  # noqa: E731
        par = list(range(len(wires)))

        def find(i):
            while par[i] != i:
                par[i] = par[par[i]]
                i = par[i]
            return i

        def auf(p, w):
            return any(gt.on_segment(p, a, b) for a, b in zip(w, w[1:]))

        enden = [(r(w[0]), r(w[-1])) for w in wires]
        err = []
        for i, j in itertools.combinations(range(len(wires)), 2):
            gemeinsam = set(enden[i]) & set(enden[j])
            verbunden = bool(gemeinsam)
            for a, b in ((i, j), (j, i)):
                for p in enden[a]:
                    if p not in enden[b] and auf(p, wires[b]):
                        if p in dots:
                            verbunden = True
                        else:
                            err.append(f"Endpunkt {p} liegt ohne Verbindungspunkt auf Leitung {b}")
            if verbunden:
                par[find(i)] = find(j)
        zaehl: dict = {}
        for e in enden:
            for p in e:
                zaehl[p] = zaehl.get(p, 0) + 1
        for p, n in zaehl.items():
            if n >= 3 and p not in dots:
                err.append(f"{n} Leitungen treffen sich bei {p} ohne Verbindungspunkt")
        for p in dots:
            if not any(auf(p, w) for w in wires):
                err.append(f"Verbindungspunkt {p} liegt auf keiner Leitung")
        if err:
            raise SystemExit(f"{fname}:\n  " + "\n  ".join(err))
        netz = {}
        for k, e in enumerate(enden):
            for p in e:
                netz[p] = find(k)
        return netz

    def pruefbar(self, fname):
        self.netz = self.netze(fname)
        r = lambda p: (round(p[0], 1), round(p[1], 1))  # noqa: E731
        self.n = lambda p: self.netz[r(p)]  # noqa: E731
        treiber = []
        for ff in self.ffs:
            treiber += [self.n(ff[k]) for k in ("q", "qn") if k in ff and r(ff[k]) in self.netz]
        treiber += [self.n(g.out_pin) for g in self.f.gates] + [self.n(m["out"]) for m in self.muxe]
        treiber += [self.n(p) for p in self.quellen.values()]
        if len(treiber) != len(set(treiber)):
            raise SystemExit(f"{fname}: ein Netz hat mehrere Treiber")
        return self

    def werte(self, q, eing):
        val = {self.n(p): eing[nm] for nm, p in self.quellen.items()}
        for ff in self.ffs:
            if "q" in ff and self._hat(ff["q"]):
                val[self.n(ff["q"])] = q[ff["name"]]
            if "qn" in ff and self._hat(ff["qn"]):
                val[self.n(ff["qn"])] = 1 - q[ff["name"]]
        for _ in range(10):
            for g in self.f.gates:
                ein = [self.n(g.in_pin(i)) for i in range(g.n)]
                if all(e in val for e in ein):
                    val[self.n(g.out_pin)] = int(g.eval([bool(val[e]) for e in ein]))
            for m in self.muxe:
                if all(self.n(m[k]) in val for k in ("in0", "in1", "sel")):
                    val[self.n(m["out"])] = val[self.n(m["in1"] if val[self.n(m["sel"])] else m["in0"])]
        return val

    def _hat(self, p):
        return (round(p[0], 1), round(p[1], 1)) in self.netz

    def lauf(self, q0, folge):
        """folge: Eingangswerte je Zeitschritt; Flip-Flops schalten einen Schritt nach der Flanke."""
        q, vorher, plan, out = dict(q0), None, {}, []
        for t, eing in enumerate(folge):
            q.update(plan.pop(t, {}))
            val = self.werte(q, eing)
            if vorher is not None:
                for ff in self.ffs:
                    c = self.n(ff["c"])
                    if vorher[c] == 0 and val[c] == 1:
                        x = vorher[self.n(ff["in"])]
                        plan.setdefault(t + 1, {})[ff["name"]] = x if ff["typ"] == "D" else q[ff["name"]] ^ x
            vorher = val
            out.append(dict(q))
        return out


def impulse(werte_je_impuls, rest=None):
    """Je Eingangsbelegung ein Taktimpuls: 6 Schritte C = 0, dann 6 Schritte C = 1."""
    folge = []
    for w in werte_je_impuls:
        folge += [{**(rest or {}), **w, "C": 0}] * 6 + [{**(rest or {}), **w, "C": 1}] * 6
    return folge


def nach_impulsen(lauf):
    return [lauf[12 * k + 11] for k in range(len(lauf) // 12)]


def speichern(fname: str, f: BlockFig) -> None:
    t6.check_geometry(f, fname)
    (OUT / fname).write_text(f.render().replace("</style>", BAR, 1), encoding="utf-8", newline="\n")
    print(f"{fname}: geprüft und geschrieben")


def zahl(q, namen):
    return sum(q[nm] << k for k, nm in enumerate(namen))


# ---------------------------------------------------------------------------
# Schieberegister
# ---------------------------------------------------------------------------
def sipo() -> Schaltung:
    f = BlockFig(1110, 300, "Schieberegister mit vier D-Flip-Flops (seriell ein, parallel aus)",
                 "Vier D-Flip-Flops nebeneinander. Der serielle Eingang s führt auf 1D des ersten Flip-Flops, dessen "
                 "Ausgang Q1 auf 1D des zweiten, Q2 auf 1D des dritten und Q3 auf 1D des vierten. Von jedem Ausgang "
                 "führt eine Leitung nach oben zu den parallelen Ausgängen Q1 bis Q4. Der Takt C führt über eine "
                 "Leitung unten zu allen vier Takteingängen C1.")
    s = Schaltung(f)
    xs = [140 + 250 * k for k in range(4)]
    y0 = 90
    yd, yc = y0 + FH / 3, y0 + 2 * FH / 3
    for k, x in enumerate(xs):
        s.ff(f"F{k + 1}", x, y0, "D")
    f.wire((60, yd), (xs[0], yd))
    f.labels.append(text(48, yd + 8, "s", anchor="end"))
    s.quelle("s", (60, yd))
    for k, x in enumerate(xs):
        xr = x + FW + 40
        if k < 3:
            f.wire((x + FW, yd), (xs[k + 1], yd))
            f.wire((xr, yd), (xr, 50))
            f.dots.append((xr, yd))
        else:
            f.wire((x + FW, yd), (xr, yd), (xr, 50))
        f.labels += qname(xr, 38, str(k + 1), anchor="middle")
    yt = 260
    f.wire((60, yt), (xs[3] - 30, yt), (xs[3] - 30, yc), (xs[3], yc))
    for x in xs[:3]:
        f.wire((x - 30, yt), (x - 30, yc), (x, yc))
        f.dots.append((x - 30, yt))
    f.labels.append(text(48, yt + 8, "C", anchor="end"))
    s.quelle("C", (60, yt))
    return s


def piso() -> Schaltung:
    f = BlockFig(1320, 390, "Schieberegister mit Ladeeingang (parallel ein, seriell aus)",
                 "Vier Stufen nebeneinander, jede aus einem 2-zu-1-Multiplexer und einem D-Flip-Flop. Der Ausgang "
                 "jedes Multiplexers führt auf 1D des Flip-Flops dahinter. Eingang 0 des ersten Multiplexers ist "
                 "der serielle Eingang s, Eingang 0 der übrigen der Ausgang Q des vorigen Flip-Flops (Q1, Q2, Q3). "
                 "Eingang 1 jedes Multiplexers ist der parallele Eingang P1 bis P4, der von oben kommt und die "
                 "Leitung zum Eingang 0 ohne Verbindung kreuzt. Der Steuereingang L führt über eine Leitung unten "
                 "zu allen vier Steuereingängen sel der Multiplexer, der Takt C über eine zweite Leitung zu allen "
                 "Takteingängen C1. Der Ausgang Q4 des letzten Flip-Flops ist der serielle Ausgang.")
    s = Schaltung(f)
    y0 = 110
    yd, yc = y0 + FH / 3, y0 + 2 * FH / 3
    yl, yt = 300, 340
    xm = [100 + 290 * k for k in range(4)]
    wf = 96
    for k, x in enumerate(xm):
        m = s.mux(f"M{k + 1}", x, yd - 65)
        xf = x + 110
        p = s.ff(f"F{k + 1}", xf, y0, "D", w=wf)
        f.wire(m["out"], p["in"])
        # Eingang 1: P_k von oben
        xp = x - 20
        f.wire((xp, 40), (xp, m["in1"][1]), m["in1"])
        f.labels += qname(xp, 30, str(k + 1), anchor="middle", base="P")
        s.quelle(f"P{k + 1}", (xp, 40))
        # Steuereingang L
        if k < 3:
            f.wire((m["sel"][0], yl), m["sel"])
            f.dots.append((m["sel"][0], yl))
        # Takt
        if k < 3:
            f.wire((xf - 30, yt), (xf - 30, yc), (xf, yc))
            f.dots.append((xf - 30, yt))
        # Eingang 0
        if k == 0:
            f.wire((60, m["in0"][1]), m["in0"])
            f.labels.append(text(48, m["in0"][1] + 8, "s", anchor="end"))
            s.quelle("s", (60, m["in0"][1]))
        else:
            xq = xm[k - 1] + 110 + wf
            f.wire((xq, yd), (x - 40, yd), (x - 40, m["in0"][1]), m["in0"])
            f.labels += qname(xq + 6, yd - 10, str(k), anchor="start")
    f.wire((60, yl), (xm[3] + 32, yl), (xm[3] + 32, yd + 65))
    f.labels.append(text(48, yl + 8, "L", anchor="end"))
    s.quelle("L", (60, yl))
    xf = xm[3] + 110
    f.wire((60, yt), (xf - 30, yt), (xf - 30, yc), (xf, yc))
    f.labels.append(text(48, yt + 8, "C", anchor="end"))
    s.quelle("C", (60, yt))
    f.wire((xf + wf, yd), (xf + wf + 40, yd))
    f.labels += qname(xf + wf + 50, yd + 8, "4", anchor="start")
    f.labels.append(text(xf + wf + 50, yd + 36, "seriell", 18, anchor="start", weight="normal", cls="sec"))
    return s


# ---------------------------------------------------------------------------
# Zähler
# ---------------------------------------------------------------------------
def asynchron(rueckwaerts: bool) -> Schaltung:
    art = "Q" if rueckwaerts else "Q quer"
    f = BlockFig(1000, 300, f"Asynchronzähler aus drei T-Flip-Flops, {art} an den nächsten Takteingang",
                 "Drei T-Flip-Flops nebeneinander, an jedem Eingang 1T liegt die Konstante 1. Der Takt C führt auf "
                 "C1 des ersten Flip-Flops. " +
                 ("Der Ausgang Q0 des ersten Flip-Flops führt auf C1 des zweiten, Q1 auf C1 des dritten. "
                  if rueckwaerts else
                  "Der negierte Ausgang Q0 quer des ersten Flip-Flops führt auf C1 des zweiten, Q1 quer auf C1 des "
                  "dritten. ") +
                 "Die Ausgänge Q0, Q1 und Q2 führen nach oben.")
    s = Schaltung(f)
    xs = [150 + 300 * k for k in range(3)]
    y0 = 90
    yt, yc = y0 + FH / 3, y0 + 2 * FH / 3
    s.quelle("1", (xs[0] - 50, yt))
    for k, x in enumerate(xs):
        p = s.ff(f"F{k}", x, y0, "T", qn=(not rueckwaerts and k < 2))
        if k == 0:
            f.wire((x - 50, yt), (x, yt))
        else:
            f.wire((x - 50, yt), (x, yt))
            s.quelle(f"1_{k}", (x - 50, yt))
        f.labels.append(text(x - 58, yt + 8, "1", anchor="end"))
        xr = x + FW + 40
        if k < 2:
            if rueckwaerts:
                xz = x + FW + 90
                f.wire((x + FW, yt), (xz, yt), (xz, yc), (xs[k + 1], yc))
                f.wire((xr, yt), (xr, 50))
                f.dots += [(xr, yt)]
            else:
                f.wire((x + FW, yt), (xr, yt), (xr, 50))
                f.wire(p["qn"], (xs[k + 1], yc))
                f.labels += qname(x + FW + 70, yc - 10, str(k), neg=True)
        else:
            f.wire((x + FW, yt), (xr, yt), (xr, 50))
        f.labels += qname(xr, 38, str(k), anchor="middle")
    f.wire((60, yc), (xs[0], yc))
    f.labels.append(text(48, yc + 8, "C", anchor="end"))
    s.quelle("C", (60, yc))
    return s


def synchron() -> Schaltung:
    f = BlockFig(1080, 320, "Synchroner 3-Bit-Binärzähler aus T-Flip-Flops",
                 "Drei T-Flip-Flops nebeneinander, alle Takteingänge C1 hängen an einer gemeinsamen Taktleitung C. "
                 "Am Eingang 1T des ersten Flip-Flops liegt die Konstante 1. Sein Ausgang Q0 führt auf 1T des zweiten "
                 "Flip-Flops und über eine Abzweigung oberhalb des zweiten Flip-Flops auf den oberen Eingang eines "
                 "UND-Gatters. Der Ausgang Q1 des zweiten Flip-Flops führt auf den unteren Eingang des UND-Gatters, "
                 "dessen Ausgang auf 1T des dritten Flip-Flops. Ganz rechts der Ausgang Q2.")
    s = Schaltung(f)
    xs = [150, 430, 840]
    y0 = 100
    yt, yc = y0 + FH / 3, y0 + 2 * FH / 3
    for k, x in enumerate(xs):
        s.ff(f"F{k}", x, y0, "T")
    f.wire((xs[0] - 50, yt), (xs[0], yt))
    f.labels.append(text(xs[0] - 58, yt + 8, "1", anchor="end"))
    s.quelle("1", (xs[0] - 50, yt))
    g = gt.Gate("UND", 700, yt - 40, "&", ["Q0", "Q1"])
    f.gates.append(g)
    # Q0 -> T1 und Abzweig zum UND-Gatter
    f.wire((xs[0] + FW, yt), (xs[1], yt))
    xa = xs[0] + FW + 70
    f.wire((xa, yt), (xa, 55), (g.x - 30, 55), (g.x - 30, g.in_pin(0)[1]), g.in_pin(0))
    f.dots.append((xa, yt))
    f.labels += qname(xs[0] + FW + 12, yt - 10, "0")
    # Q1 -> UND-Gatter
    f.wire((xs[1] + FW, yt), (g.x - 60, yt), (g.x - 60, g.in_pin(1)[1]), g.in_pin(1))
    f.labels += qname(xs[1] + FW + 12, yt - 10, "1")
    f.wire(g.out_pin, (xs[2], yt))
    f.labels += [text(g.x + 80, yt - 10, name("T", "2", 20), 20, anchor="start", weight="normal", cls="sec")]
    f.wire((xs[2] + FW, yt), (xs[2] + FW + 50, yt))
    f.labels += qname(xs[2] + FW + 60, yt + 8, "2")
    ytakt = 280
    f.wire((60, ytakt), (xs[2] - 30, ytakt), (xs[2] - 30, yc), (xs[2], yc))
    for x in xs[:2]:
        f.wire((x - 30, ytakt), (x - 30, yc), (x, yc))
        f.dots.append((x - 30, ytakt))
    f.labels.append(text(48, ytakt + 8, "C", anchor="end"))
    s.quelle("C", (60, ytakt))
    return s


def mod5() -> Schaltung:
    f = BlockFig(860, 650, "Synchroner Modulo-5-Zähler aus D-Flip-Flops",
                 "Drei D-Flip-Flops übereinander, oben das Flip-Flop für Q2, darunter Q1 und Q0. Die Ausgänge Q2, "
                 "Q1 und Q0 führen rechts nach oben, über die Schaltung hinweg nach links und dort als senkrechte "
                 "Schienen nach unten. Links vor jedem Flip-Flop ein Gatter, das von den Schienen gespeist wird: "
                 "vor Q2 ein UND-Gatter mit den Eingängen Q1 und Q0, vor Q1 ein XOR-Gatter (=1) mit Q1 und Q0, vor "
                 "Q0 ein UND-Gatter mit Negationskreisen an beiden Eingängen, an denen Q2 und Q0 liegen. Der Takt C "
                 "führt von unten über eine senkrechte Leitung zu allen drei Takteingängen C1.")
    s = Schaltung(f)
    xf, xg = 560, 400
    ys = {2: 120, 1: 290, 0: 460}
    rail = {0: 130, 1: 180, 2: 230}
    riser = {2: 730, 1: 765, 0: 800}
    top = {0: 30, 1: 55, 2: 80}
    yend = 575
    pins = {k: s.ff(f"F{k}", xf, y, "D") for k, y in ys.items()}
    gates = {2: gt.Gate("G2", xg, pins[2]["in"][1] - 40, "&", ["Q1", "Q0"]),
             1: gt.Gate("G1", xg, pins[1]["in"][1] - 40, "=1", ["Q1", "Q0"]),
             0: gt.Gate("G0", xg, pins[0]["in"][1] - 40, "&", ["Q2", "Q0"], neg_in=(0, 1))}
    quellen = {2: (1, 0), 1: (1, 0), 0: (2, 0)}
    for k, g in gates.items():
        f.gates.append(g)
        f.wire(g.out_pin, pins[k]["in"])
        for i, r in enumerate(quellen[k]):
            f.wire((rail[r], g.in_pin(i)[1]), g.in_pin(i))
            f.dots.append((rail[r], g.in_pin(i)[1]))
    for k in (2, 1, 0):
        q = pins[k]["q"]
        f.wire(q, (riser[k], q[1]), (riser[k], top[k]), (rail[k], top[k]), (rail[k], yend))
        f.labels += qname(q[0] + 8, q[1] - 10, str(k))
        f.labels += qname(rail[k], yend + 28, str(k), anchor="middle")
    xt = xf - 30
    yt = 615
    f.wire((60, yt), (xt, yt), (xt, pins[2]["c"][1]), pins[2]["c"])
    for k in (1, 0):
        f.wire((xt, pins[k]["c"][1]), pins[k]["c"])
        f.dots.append((xt, pins[k]["c"][1]))
    f.labels.append(text(48, yt + 8, "C", anchor="end"))
    s.quelle("C", (60, yt))
    return s


# ---------------------------------------------------------------------------
# Prüfung der Schaltwerke durch Simulation der Verbindungsliste
# ---------------------------------------------------------------------------
def pruefe_schieberegister():
    s = sipo().pruefbar("t10_sipo.svg")
    folge = [1, 0, 1, 1, 0, 0, 1]
    zust = nach_impulsen(s.lauf({f"F{k}": 0 for k in range(1, 5)}, impulse([{"s": x} for x in folge])))
    soll, reg = [], (0, 0, 0, 0)
    for x in folge:
        reg = (x,) + reg[:-1]
        soll.append(reg)
    assert [tuple(z[f"F{k}"] for k in range(1, 5)) for z in zust] == soll, "SIPO"
    p = piso().pruefbar("t10_piso.svg")
    eing = [dict(L=1, s=0, P1=1, P2=1, P3=0, P4=1), dict(L=0, s=0, P1=0, P2=0, P3=0, P4=0),
            dict(L=0, s=1, P1=1, P2=1, P3=1, P4=1), dict(L=0, s=0, P1=0, P2=0, P3=0, P4=0),
            dict(L=1, s=1, P1=0, P2=0, P3=1, P4=0), dict(L=0, s=1, P1=0, P2=0, P3=0, P4=0)]
    zust = nach_impulsen(p.lauf({f"F{k}": 0 for k in range(1, 5)}, impulse(eing)))
    soll, reg = [], (0, 0, 0, 0)
    for e in eing:
        reg = tuple(e[f"P{k}"] for k in range(1, 5)) if e["L"] else (e["s"],) + reg[:-1]
        soll.append(reg)
    assert [tuple(z[f"F{k}"] for k in range(1, 5)) for z in zust] == soll, "PISO"
    print("Schieberegister: Verbindungsliste simuliert (Schieben, Laden, serieller Eingang)")


def pruefe_zaehler():
    eins = {"1": 1, "1_1": 1, "1_2": 1}
    for rueck, schritt in ((False, 1), (True, -1)):
        s = asynchron(rueck).pruefbar("t10_lab_rueckwaerts.svg" if rueck else "t10_asynchronzaehler.svg")
        for start in range(8):
            q0 = {f"F{k}": (start >> k) & 1 for k in range(3)}
            lauf = s.lauf(q0, impulse([{}] * 9, eins))
            folge = [zahl(z, ["F0", "F1", "F2"]) for z in nach_impulsen(lauf)]
            assert folge == [(start + schritt * (k + 1)) % 8 for k in range(9)], ("asynchron", rueck, start, folge)
        # Stufenmodell: Übergang 3 -> 4 (vorwärts) bzw. 4 -> 3 (rückwärts) über Zwischenzustände
        start, zw = (4, [5, 7, 3]) if rueck else (3, [2, 0, 4])
        lauf = s.lauf({f"F{k}": (start >> k) & 1 for k in range(3)}, impulse([{}], eins))
        werte = [zahl(z, ["F0", "F1", "F2"]) for z in lauf[6:]]
        assert [werte[i] for i in (1, 2, 3)] == zw, ("Stufenmodell", rueck, werte)
    s = synchron().pruefbar("t10_synchronzaehler.svg")
    for start in range(8):
        lauf = s.lauf({f"F{k}": (start >> k) & 1 for k in range(3)}, impulse([{}] * 9, {"1": 1}))
        folge = [zahl(z, ["F0", "F1", "F2"]) for z in nach_impulsen(lauf)]
        assert folge == [(start + k + 1) % 8 for k in range(9)], ("synchron", start, folge)
    lauf = s.lauf({"F0": 1, "F1": 1, "F2": 0}, impulse([{}], {"1": 1}))
    werte = [zahl(z, ["F0", "F1", "F2"]) for z in lauf[6:]]
    assert werte[1:4] == [4, 4, 4], "synchron: alle Stufen schalten gleichzeitig"
    s = mod5().pruefbar("t10_mod5.svg")
    soll = {0: 1, 1: 2, 2: 3, 3: 4, 4: 0, 5: 2, 6: 2, 7: 4}
    for start in range(8):
        lauf = s.lauf({f"F{k}": (start >> k) & 1 for k in range(3)}, impulse([{}]))
        assert zahl(nach_impulsen(lauf)[0], ["F0", "F1", "F2"]) == soll[start], ("Modulo-5", start)
    print("Zähler: Verbindungslisten simuliert (asynchron vorwärts und rückwärts, synchron, Modulo-5 mit allen "
          "acht Anfangszuständen)")


# ---------------------------------------------------------------------------
# KV-Diagramme
# ---------------------------------------------------------------------------
QN = ("Q₂", "Q₁", "Q₀")


def kv_figuren() -> list[kv.Figure]:
    kv.SUB_TSPAN = True
    figs = [kv.Figure(
        "t10_mod5_kv.svg", "KV-Diagramme der Ansteuergleichungen des Modulo-5-Zählers",
        "Drei KV-Diagramme für Q2, Q1 und Q0 mit Don't Cares in den Feldern 5, 6 und 7. D2: Eins im Feld 3, Block "
        "aus den Feldern 3 und 7 für Q1 und Q0. D1: Einsen in den Feldern 1 und 2, Blöcke aus 1 und 5 für nicht Q1 "
        "und Q0 sowie aus 2 und 6 für Q1 und nicht Q0. D0: Einsen in den Feldern 0 und 2, Block aus 0 und 2 für "
        "nicht Q2 und nicht Q0.",
        [kv.KV(3, kv.vals(3, {3}, {5, 6, 7}), [kv.Block(kv.T("-11"), 0)], final="dnf", title=name("D", "2", 22),
               names=QN, func="D₂", legend="below"),
         kv.KV(3, kv.vals(3, {1, 2}, {5, 6, 7}), [kv.Block(kv.T("-01"), 0), kv.Block(kv.T("-10"), 1)], final="dnf",
               title=name("D", "1", 22), names=QN, func="D₁", legend="below"),
         kv.KV(3, kv.vals(3, {0, 2}, {5, 6, 7}), [kv.Block(kv.T("0-0"), 0)], final="dnf", title=name("D", "0", 22),
               names=QN, func="D₀", legend="below")], gap=40),
        kv.Figure(
        "t10_lab_mod6_kv.svg", "KV-Diagramme T2 und T1 des Modulo-6-Zählers",
        "Zwei KV-Diagramme für Q2, Q1 und Q0 mit Don't Cares in den Feldern 6 und 7. T2: Einsen in den Feldern 3 "
        "und 5, Blöcke aus 3 und 7 für Q1 und Q0 sowie aus 5 und 7 für Q2 und Q0. T1: Einsen in den Feldern 1 und "
        "3, Block aus 1 und 3 für nicht Q2 und Q0.",
        [kv.KV(3, kv.vals(3, {3, 5}, {6, 7}), [kv.Block(kv.T("-11"), 0), kv.Block(kv.T("1-1"), 1)], final="dnf",
               title=name("T", "2", 22), names=QN, func="T₂", legend="below"),
         kv.KV(3, kv.vals(3, {1, 3}, {6, 7}), [kv.Block(kv.T("0-1"), 0)], final="dnf", title=name("T", "1", 22),
               names=QN, func="T₁", legend="below")], gap=40),
        kv.Figure(
        "t10_lab_gray_kv.svg", "KV-Diagramme D2, D1 und D0 des Gray-Code-Zählers",
        "Drei KV-Diagramme für Q2, Q1 und Q0 ohne Don't Cares. D2: Einsen in den Feldern 2, 5, 6 und 7, Blöcke aus "
        "2 und 6 für Q1 und nicht Q0 sowie aus 5 und 7 für Q2 und Q0. D1: Einsen in den Feldern 1, 2, 3 und 6, "
        "Blöcke aus 1 und 3 für nicht Q2 und Q0 sowie aus 2 und 6 für Q1 und nicht Q0. D0: Einsen in den Feldern 0, "
        "1, 6 und 7, Blöcke aus 0 und 1 für nicht Q2 und nicht Q1 sowie aus 6 und 7 für Q2 und Q1.",
        [kv.KV(3, kv.vals(3, {2, 5, 6, 7}), [kv.Block(kv.T("-10"), 0), kv.Block(kv.T("1-1"), 1)], final="dnf",
               title=name("D", "2", 22), names=QN, func="D₂", legend="below"),
         kv.KV(3, kv.vals(3, {1, 2, 3, 6}), [kv.Block(kv.T("0-1"), 0), kv.Block(kv.T("-10"), 1)], final="dnf",
               title=name("D", "1", 22), names=QN, func="D₁", legend="below"),
         kv.KV(3, kv.vals(3, {0, 1, 6, 7}), [kv.Block(kv.T("00-"), 0), kv.Block(kv.T("11-"), 1)], final="dnf",
               title=name("D", "0", 22), names=QN, func="D₀", legend="below")], gap=40)]
    return figs


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    pruefe_schieberegister()
    pruefe_zaehler()
    for fname, fn in (("t10_sipo.svg", sipo), ("t10_piso.svg", piso),
                      ("t10_asynchronzaehler.svg", lambda: asynchron(False)),
                      ("t10_lab_rueckwaerts.svg", lambda: asynchron(True)),
                      ("t10_synchronzaehler.svg", synchron), ("t10_mod5.svg", mod5)):
        speichern(fname, fn().f)
    for fg in kv_figuren():
        kv.check(fg)
        (OUT / fg.name).write_text(kv.render(fg), encoding="utf-8", newline="\n")
        print(f"{fg.name}: geprüft und geschrieben")


if __name__ == "__main__":
    sys.exit(main())
