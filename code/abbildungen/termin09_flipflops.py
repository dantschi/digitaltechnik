#!/usr/bin/env python3
"""Erzeugt die Abbildungen zu Termin 9 (Flip-Flops II und Zeitverhalten).

Aufruf aus dem Repository-Stamm (nur Python-Standardbibliothek):

    python3 code/abbildungen/termin09_flipflops.py

Ausgabe nach assets/images/:

- t09_master_slave.svg      Master-Slave-Flip-Flop aus zwei D-Latches und einem NICHT-Gatter
- t09_symbole.svg           Schaltzeichen: D-Flip-Flop (steigende und fallende Flanke), JK- und T-Flip-Flop
- t09_d_ff_reset.svg        D-Flip-Flop mit asynchronem Rücksetzeingang R
- t09_jk_kv.svg             KV-Diagramm des Folgezustands Q+ eines JK-Flip-Flops
- t09_frequenzteiler.svg    T-Flip-Flop mit T = 1 und D-Flip-Flop mit Rückführung von Q quer auf D
- t09_register_schaltnetz.svg  Register, Schaltnetz und Register am gemeinsamen Takt
- t09_synchronisierer.svg   zwei D-Flip-Flops hintereinander für ein asynchrones Eingangssignal

Blockschaltbilder prüft check_geometry aus termin06_addierer.py (orthogonale Leitungen,
keine Leitung durch einen Block, Anschlüsse auf dem Blockrand), das KV-Diagramm prüft
termin05_kv.py (Blöcke zulässig, Minimalform). Das Verhalten des Master-Slave-Flip-Flops
wird hier im Stufenmodell (jedes Gatter t_G, NICHT-Gatter als eigenes Gatter) aus den
Gattern der beiden D-Latches simuliert: Bei Eingangswechseln mitten in den Taktphasen
übernimmt es genau an den steigenden Flanken. Zeitablaufdiagramme prüft
code/pruefung/termin09_rechenpruefung.py.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import termin04_gatter as gt  # noqa: E402
import termin05_kv as kv  # noqa: E402
import termin06_addierer as t6  # noqa: E402
from termin06_addierer import Box, BlockFig, text  # noqa: E402
from termin08_speicher import dreieck  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "assets" / "images"
TEXT, LINE = t6.TEXT, t6.LINE
BAR = f"  .bar {{ stroke: {TEXT}; stroke-width: 2; }}\n</style>"


def kreis(x: float, y: float) -> str:
    """Negationskreis außen am Blockrand (Ausgang rechts von x, Eingang links von x)."""
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="#FFFFFF" stroke="{LINE}" stroke-width="2.5"/>'


def ff_block(f: BlockFig, name: str, x0: float, y0: float, eingaenge, aussen, takt_index=None, fallend=False,
             ausgaenge=(("Q", False), ("Q", True)), w=130, h=150, unten=None) -> Box:
    """Flip-Flop-Block mit Eingängen links (Innenbeschriftung, Außenname) und Ausgängen rechts.

    takt_index: Eingang mit dynamischem Kennzeichen (Dreieck); fallend: Negationskreis davor.
    unten: (Innen, Außen) für einen Eingang am unteren Rand (z. B. asynchrones R)."""
    b = Box(name, x0, y0, w, h, [])
    f.boxes.append(b)
    n = len(eingaenge)
    for j, (innen, an) in enumerate(zip(eingaenge, aussen)):
        y = y0 + h * (j + 1) / (n + 1)
        f.wire((x0 - 50, y), (x0, y))
        f.pins.append((name, (x0, y)))
        dyn = takt_index == j
        f.labels.append(text(x0 + (26 if dyn else 10), y + 7, innen, 20, anchor="start", weight="normal"))
        if an:
            f.labels += gt.var(x0 - 58, y + 8, an, False, anchor="end")
        if dyn:
            f.labels.append(dreieck(x0, y))
            if fallend:
                f.labels.append(kreis(x0 - 7, y))
    m = len(ausgaenge)
    for j, (an, neg) in enumerate(ausgaenge):
        y = y0 + h * (j + 1) / (m + 1)
        f.wire((x0 + w, y), (x0 + w + 50, y))
        f.pins.append((name, (x0 + w, y)))
        f.labels += gt.var(x0 + w + 60, y + 8, an, neg, anchor="start")
        if neg:
            f.labels.append(kreis(x0 + w + 7, y))
    if unten:
        innen, an = unten
        xm = x0 + w / 2
        f.wire((xm, y0 + h), (xm, y0 + h + 45))
        f.pins.append((name, (xm, y0 + h)))
        f.labels.append(text(xm, y0 + h - 12, innen, 20, weight="normal"))
        f.labels.append(text(xm, y0 + h + 70, an, 22))
    return b


def speichern(fname: str, f: BlockFig) -> None:
    t6.check_geometry(f, fname)
    (OUT / fname).write_text(f.render().replace("</style>", BAR, 1), encoding="utf-8", newline="\n")
    print(f"{fname}: geprüft und geschrieben")


# ---------------------------------------------------------------------------
def master_slave() -> BlockFig:
    f = BlockFig(860, 360, "Master-Slave-Flip-Flop aus zwei D-Latches",
                 "Zwei D-Latch-Bausteine nebeneinander, links der Master, rechts der Slave, jeweils mit den Eingängen "
                 "1D und C1. Der Eingang D führt auf 1D des Masters, dessen Ausgang Q_M auf 1D des Slaves; dessen "
                 "Ausgang ist Q. Der Takt C führt über ein NICHT-Gatter auf C1 des Masters und direkt auf C1 des "
                 "Slaves. Der Master ist also bei C = 0 transparent, der Slave bei C = 1.")
    for name, x0, titel in (("M", 300, "Master"), ("S", 580, "Slave")):
        f.boxes.append(Box(name, x0, 60, 130, 150, []))
        f.labels += [text(x0 + 10, 117, "1D", 20, anchor="start", weight="normal"),
                     text(x0 + 10, 177, "C1", 20, anchor="start", weight="normal"),
                     text(x0 + 65, 240, titel, 20, weight="normal", cls="sec")]
        f.pins += [(name, (x0, 110)), (name, (x0, 170)), (name, (x0 + 130, 110))]
    inv = gt.Gate("INV", 180, 145, "1", ["C"], neg_out=True)
    f.gates.append(inv)
    f.wire((80, 110), (300, 110))
    f.labels.append(text(68, 118, "D", anchor="end"))
    f.wire((430, 110), (580, 110))
    f.labels.append(text(505, 98, t6.name("Q", "M"), 22))
    f.wire((710, 110), (780, 110))
    f.labels.append(text(792, 118, "Q", anchor="start"))
    # Takt: Verzweigung zum NICHT-Gatter (Master) und direkt zum Slave
    f.wire((80, 300), (520, 300), (520, 170), (580, 170))
    f.wire((140, 300), (140, inv.in_pin(0)[1]), inv.in_pin(0))
    f.dots.append((140, 300))
    f.wire(inv.out_pin, (300, inv.out_pin[1]))
    f.labels.append(text(68, 308, "C", anchor="end"))
    assert abs(inv.out_pin[1] - 170) < 1e-6
    return f


def symbole() -> BlockFig:
    f = BlockFig(1380, 300, "Schaltzeichen von Flip-Flops",
                 "Vier rechteckige Schaltzeichen nebeneinander, jeweils mit den Ausgängen Q und Q quer; Q quer mit "
                 "Negationskreis. Erstes: D-Flip-Flop mit den Eingängen 1D und C1, am Takteingang ein Dreieck "
                 "(steigende Flanke). Zweites: dasselbe mit einem Negationskreis vor dem Dreieck (fallende Flanke). "
                 "Drittes: JK-Flip-Flop mit den Eingängen 1J, C1 mit Dreieck und 1K. Viertes: T-Flip-Flop mit den "
                 "Eingängen 1T und C1 mit Dreieck.")
    typen = [("D-Flip-Flop, steigend", ["1D", "C1"], ["D", "C"], 1, False),
             ("D-Flip-Flop, fallend", ["1D", "C1"], ["D", "C"], 1, True),
             ("JK-Flip-Flop", ["1J", "C1", "1K"], ["J", "C", "K"], 1, False),
             ("T-Flip-Flop", ["1T", "C1"], ["T", "C"], 1, False)]
    for k, (titel, innen, aussen, ti, fall) in enumerate(typen):
        x0 = 80 + k * 330
        ff_block(f, f"B{k}", x0, 50, innen, aussen, ti, fall)
        f.labels.append(text(x0 + 65, 250, titel, 20, weight="normal", cls="sec"))
    return f


def d_ff_reset() -> BlockFig:
    f = BlockFig(420, 340, "D-Flip-Flop mit asynchronem Rücksetzeingang",
                 "Rechteckiges Schaltzeichen mit den Eingängen 1D und C1 mit Dreieck links, den Ausgängen Q und Q "
                 "quer rechts (Q quer mit Negationskreis) und einem Eingang R am unteren Rand ohne Kennziffer.")
    ff_block(f, "B", 130, 40, ["1D", "C1"], ["D", "C"], 1, unten=("R", "R"))
    return f


def jk_kv() -> kv.Figure:
    einsen = [i for i in range(8) if (lambda j, k, q: (j and not q) or (not k and q))(*kv.bits(i, 3))]
    return kv.Figure(
        "t09_jk_kv.svg", "KV-Diagramm des Folgezustands eines JK-Flip-Flops",
        "KV-Diagramm für drei Variablen J, K und Q mit Einsen in den Feldern 1, 4, 5 und 6. Zwei Blöcke: die Felder 4 "
        "und 6 für J und nicht Q sowie die Felder 1 und 5 für nicht K und Q.",
        [kv.KV(3, kv.vals(3, einsen), [kv.Block(kv.T("1-0"), 0), kv.Block(kv.T("-01"), 1)],
               final="dnf", names="JKQ", func="Q⁺")])


def frequenzteiler() -> BlockFig:
    f = BlockFig(980, 330, "Frequenzteiler durch 2",
                 "Links ein T-Flip-Flop, dessen Eingang 1T dauerhaft an der Konstante 1 liegt; der Takt C führt auf "
                 "C1 mit Dreieck, der Ausgang ist Q. Rechts ein D-Flip-Flop, dessen negierter Ausgang Q quer über eine "
                 "Leitung unterhalb des Bausteins auf den Eingang 1D zurückgeführt ist; sie kreuzt die Taktleitung ohne "
                 "Verbindung. Der Takt C führt auf C1, der Ausgang ist Q.")
    # links: T-Flip-Flop mit T = 1 (Ausgang Q quer nicht beschaltet)
    ff_block(f, "T", 140, 50, ["1T", "C1"], ["", "C"], 1)
    f.labels.append(text(80, 108, "1", anchor="end"))
    f.labels.append(text(205, 280, "T-Flip-Flop mit T = 1", 20, weight="normal", cls="sec"))
    # rechts: D-Flip-Flop mit Rückführung
    x0 = 640
    b = Box("D", x0, 50, 130, 150, [])
    f.boxes.append(b)
    f.labels += [text(x0 + 10, 107, "1D", 20, anchor="start", weight="normal"),
                 text(x0 + 26, 157, "C1", 20, anchor="start", weight="normal"), dreieck(x0, 150)]
    f.pins += [("D", (x0, 100)), ("D", (x0, 150)), ("D", (x0 + 130, 100)), ("D", (x0 + 130, 150))]
    f.wire((x0 + 130, 100), (x0 + 200, 100))
    f.labels.append(text(x0 + 212, 108, "Q", anchor="start"))
    f.labels.append(kreis(x0 + 137, 150))
    f.wire((x0 + 130, 150), (x0 + 170, 150), (x0 + 170, 230), (x0 - 40, 230), (x0 - 40, 100), (x0, 100))
    f.labels += gt.var(x0 + 182, 158, "Q", True, anchor="start")
    f.wire((x0 - 100, 150), (x0, 150))
    f.labels.append(text(x0 - 112, 158, "C", anchor="end"))
    f.labels.append(text(x0 + 65, 280, "D-Flip-Flop mit Rückführung", 20, weight="normal", cls="sec"))
    return f


def register_schaltnetz() -> BlockFig:
    f = BlockFig(1000, 300, "Register, Schaltnetz und Register am gemeinsamen Takt",
                 "Von links nach rechts: ein Register mit Takteingang C1 und Dreieck, ein Block Schaltnetz und ein "
                 "zweites Register mit Takteingang C1 und Dreieck. Breite Leitungen führen vom Ausgang des ersten "
                 "Registers in das Schaltnetz und von dort in das zweite Register. Der Takt C verzweigt an einem Punkt "
                 "zu beiden Registern.")
    for name, x0 in (("R1", 140), ("R2", 680)):
        f.boxes.append(Box(name, x0, 50, 150, 140, ["Register"], size=21))
        f.labels += [dreieck(x0, 160), text(x0 + 26, 167, "C1", 20, anchor="start", weight="normal")]
        f.pins += [(name, (x0, 90)), (name, (x0, 160)), (name, (x0 + 150, 90))]
    f.boxes.append(Box("SN", 400, 50, 170, 80, ["Schaltnetz"], size=21))
    f.pins += [("SN", (400, 90)), ("SN", (570, 90))]
    f.buses += [[(60, 90), (140, 90)], [(290, 90), (400, 90)], [(570, 90), (680, 90)], [(830, 90), (920, 90)]]
    f.wire((60, 250), (620, 250), (620, 160), (680, 160))
    f.wire((100, 250), (100, 160), (140, 160))
    f.dots.append((100, 250))
    f.labels.append(text(48, 258, "C", anchor="end"))
    return f


def synchronisierer() -> BlockFig:
    f = BlockFig(980, 300, "Zwei Flip-Flops zum Einsynchronisieren eines asynchronen Signals",
                 "Ein asynchrones Eingangssignal x führt auf den Eingang 1D eines ersten D-Flip-Flops, dessen Ausgang "
                 "auf 1D eines zweiten D-Flip-Flops; dessen Ausgang ist das synchronisierte Signal. Der Takt C "
                 "verzweigt an einem Punkt zu beiden Takteingängen C1 mit Dreieck.")
    xs = (300, 600)
    for k, x0 in enumerate(xs):
        f.boxes.append(Box(f"F{k}", x0, 50, 130, 140, []))
        f.labels += [text(x0 + 10, 97, "1D", 20, anchor="start", weight="normal"), dreieck(x0, 160),
                     text(x0 + 26, 167, "C1", 20, anchor="start", weight="normal"),
                     text(x0 + 65, 220, f"Flip-Flop {k + 1}", 20, weight="normal", cls="sec")]
        f.pins += [(f"F{k}", (x0, 90)), (f"F{k}", (x0, 160)), (f"F{k}", (x0 + 130, 90))]
    f.wire((180, 90), (xs[0], 90))
    f.labels.append(text(168, 98, "x", anchor="end"))
    f.labels.append(text(168, 124, "(asynchron)", 18, anchor="end", weight="normal", cls="sec"))
    f.wire((xs[0] + 130, 90), (xs[1], 90))
    f.wire((xs[1] + 130, 90), (840, 90))
    f.labels.append(text(852, 98, t6.name("x", "sync"), anchor="start"))
    f.wire((180, 260), (520, 260), (520, 160), (xs[1], 160))
    f.wire((240, 260), (240, 160), (xs[0], 160))
    f.dots.append((240, 260))
    f.labels.append(text(168, 268, "C", anchor="end"))
    return f


# ---------------------------------------------------------------------------
# Verhalten des Master-Slave-Flip-Flops im Stufenmodell (Gatter der D-Latches aus Termin 8)
# ---------------------------------------------------------------------------
def nor(*v):
    return int(not any(v))


MS = {"cm": lambda w: 1 - w["C"],                                   # NICHT-Gatter am Master
      "rm": lambda w: w["cm"] & (1 - w["D"]), "sm": lambda w: w["cm"] & w["D"],
      "QM": lambda w: nor(w["rm"], w["QMn"]), "QMn": lambda w: nor(w["QM"], w["sm"]),
      "rs": lambda w: w["C"] & (1 - w["QM"]), "ss": lambda w: w["C"] & w["QM"],
      "Q": lambda w: nor(w["rs"], w["Qn"]), "Qn": lambda w: nor(w["Q"], w["ss"])}


def stufen(gatter, folge, start):
    w = dict(start)
    verlauf = []
    for e in folge:
        w.update(e)
        verlauf.append(dict(w))
        w.update({g: fn(w) for g, fn in gatter.items()})
    return verlauf


def check_master_slave() -> None:
    """Takt 8 Zeichen je Periode, je Zeichen 6 t_G; D wechselt nur mitten in den Phasen."""
    takt = [0, 0, 0, 0, 1, 1, 1, 1] * 4
    d = [0, 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0, 0, 1, 1, 0]
    start = {"cm": 1, "rm": 1, "sm": 0, "QM": 0, "QMn": 1, "rs": 0, "ss": 0, "Q": 0, "Qn": 1}
    v = stufen(MS, [{"C": c, "D": x} for c, x in zip(takt, d) for _ in range(6)], start)
    q = [v[(i + 1) * 6 - 1]["Q"] for i in range(len(takt))]
    soll, akt = [], 0
    for i in range(len(takt)):
        if i and takt[i - 1] == 0 and takt[i] == 1:
            assert d[i - 1] == d[i], "D darf sich nicht an der Flanke ändern"
            akt = d[i - 1]
        soll.append(akt)
    assert q == soll, (q, soll)
    # Zeitfenster um die Flanke (Folie „Warum es ein Zeitfenster gibt“): Wechselt D gleichzeitig mit der
    # steigenden Flanke, erhält der Master nur einen Setzimpuls von 1 t_G und schwingt danach (wie das
    # RS-Latch in Termin 8); der Zustand ist unbestimmt. Wechselt D 1 t_G vor bzw. nach der Flanke, ist das
    # Ergebnis bestimmt (neuer bzw. alter Wert): Setup- und Hold-Zeit des Modells je 1 t_G.
    v = stufen(MS, [{"C": 0, "D": 0}] * 12 + [{"C": 1, "D": 1}] * 14, start)
    qm = [x["QM"] for x in v[-8:]]
    assert len(set(qm)) == 2 and all(qm[i] != qm[i + 1] for i in range(7)), "gleichzeitig: Master schwingt"
    v = stufen(MS, [{"C": 0, "D": 0}] * 11 + [{"C": 0, "D": 1}] + [{"C": 1, "D": 1}] * 14, start)
    assert all(x["Q"] == 1 for x in v[-6:]), "1 t_G vor der Flanke: neuer Wert"
    v = stufen(MS, [{"C": 0, "D": 0}] * 12 + [{"C": 1, "D": 0}] + [{"C": 1, "D": 1}] * 14, start)
    assert all(x["Q"] == 0 and x["QM"] == 0 for x in v[-6:]), "1 t_G nach der Flanke: alter Wert"
    print("Master-Slave-Flip-Flop: Übernahme an der steigenden Flanke im Stufenmodell geprüft")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    check_master_slave()
    for fname, fn in (("t09_master_slave.svg", master_slave), ("t09_symbole.svg", symbole),
                      ("t09_d_ff_reset.svg", d_ff_reset), ("t09_frequenzteiler.svg", frequenzteiler),
                      ("t09_register_schaltnetz.svg", register_schaltnetz),
                      ("t09_synchronisierer.svg", synchronisierer)):
        speichern(fname, fn())
    fg = jk_kv()
    kv.check(fg)
    (OUT / fg.name).write_text(kv.render(fg), encoding="utf-8", newline="\n")
    print(f"{fg.name}: geprüft und geschrieben")


if __name__ == "__main__":
    sys.exit(main())
