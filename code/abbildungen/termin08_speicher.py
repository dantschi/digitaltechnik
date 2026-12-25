#!/usr/bin/env python3
"""Erzeugt die Abbildungen zu Termin 8 (Speicherelemente, Flip-Flops I).

Aufruf aus dem Repository-Stamm (nur Python-Standardbibliothek):

    python3 code/abbildungen/termin08_speicher.py

Ausgabe nach assets/images/ (Folien: t08_*; Übungsblatt 8: t08_lab_*):

- t08_rueckkopplung.svg  ein Inverter mit Rückführung (schwingt) und zwei Inverter im Ring (bistabil)
- t08_rs_nor.svg         RS-Latch aus zwei NOR-Gattern
- t08_rs_nand.svg        RS-Latch aus zwei NAND-Gattern mit low-aktiven Eingängen
- t08_rs_getaktet.svg    getaktetes RS-Latch: UND-Gatter mit dem Takt C vor dem NOR-Latch
- t08_d_latch.svg        D-Latch: getaktetes RS-Latch mit S = D und R = NICHT D
- t08_latch_kette.svg    zwei D-Latches in Kette mit gemeinsamem Takt
- t08_symbole.svg        Schaltzeichen von RS-Latch, D-Latch und D-Flip-Flop
- t08_entprellung.svg    Entprellen eines Wechseltasters mit einem RS-Latch (NOR, Widerstände gegen Masse)
- t08_lab_a3_entprellung.svg  Übungsblatt 8, Aufgabe 3: dasselbe mit NAND-Latch, Widerstände gegen U_B
- t08_lab_a5_latch.svg   Übungsblatt 8, Aufgabe 5: unbekannte Schaltung mit Rückführung

Gatterschaltungen verwenden die Schaltzeichen nach IEC 60617 und die Geometrieprüfung aus
termin04_gatter.py (orthogonale Leitungen, Verbindungspunkte, eine Quelle je Netz). Weil die
Schaltungen rückgekoppelt sind, liefert die Prüfung hier nur die Netzliste; das Verhalten
wird anschließend im Stufenmodell des Kurses simuliert: Jedes Gatter, auch ein
Negationskreis an einem Eingang als Teil des Gatters, hat dieselbe Gatterlaufzeit t_G;
ein Gatterausgang zum Zeitpunkt t + 1 ergibt sich aus seinen Eingängen zum Zeitpunkt t.
Geprüft werden Setzen, Rücksetzen, Speichern, die kritische Eingangskombination und für
die getakteten Schaltungen das Verhalten bei C = 0 und C = 1. Blockschaltbilder prüft
check_geometry aus termin06_addierer.py. Die Entprellschaltung enthält Schaltzeichen eines
Wechselkontakts und von Widerständen und wird ohne die Gatterprüfung gezeichnet.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import termin04_gatter as gt  # noqa: E402
import termin06_addierer as t6  # noqa: E402
from termin06_addierer import Box, BlockFig, text  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "assets" / "images"
TEXT, LINE, RED = t6.TEXT, t6.LINE, t6.RED


# ---------------------------------------------------------------------------
# Simulation im Stufenmodell
# ---------------------------------------------------------------------------
def simulieren(netz: dict, folge: list[dict], start: dict[str, int]) -> list[dict[str, int]]:
    """Einheitsverzögerung: folge = Eingangswerte je Zeitschritt, start = Ausgangswerte der Gatter.

    Liefert je Zeitschritt die Werte der Ausgangsanschlüsse (Name -> 0/1)."""
    werte: dict = {}
    for g, _ins, out in netz["gates"]:
        werte[out] = start[g.name]
    verlauf = []
    for eingang in folge:
        for name, n in netz["inputs"].items():
            werte[n] = eingang[name]
        verlauf.append({name: int(werte[n]) for name, n in netz["outputs"].items()})
        neu = {out: int(g.eval([bool(werte[i]) for i in ins])) for g, ins, out in netz["gates"]}
        werte.update(neu)
    return verlauf


def halten(folge: list[tuple[dict, int]]) -> list[dict]:
    """[(Eingänge, Anzahl Schritte), …] -> Liste der Eingänge je Schritt."""
    return [e for e, k in folge for _ in range(k)]


def endwert(netz, folge, start, name):
    return simulieren(netz, halten(folge), start)[-1][name]


# ---------------------------------------------------------------------------
# Hilfen für Beschriftungen
# ---------------------------------------------------------------------------
def term(fig: gt.Figure, n: str, x: float, y: float, is_input=True) -> None:
    fig.terminals.append(gt.Terminal(n, x, y, is_input=is_input, side="none"))


def label(fig: gt.Figure, x: float, y: float, s: str, neg=False, anchor="start", size=22) -> None:
    fig.labels += gt.var(x, y, s, neg, size, anchor)


# ---------------------------------------------------------------------------
# Rückkopplung
# ---------------------------------------------------------------------------
def rueckkopplung() -> gt.Figure:
    f = gt.Figure(800, 230, "Rückkopplung: ein Inverter und zwei Inverter im Ring",
                  "Links ein NICHT-Gatter (Kennzeichen 1 mit Negationskreis am Ausgang), dessen Ausgang y über "
                  "eine Leitung auf den eigenen Eingang zurückgeführt ist. Rechts zwei NICHT-Gatter im Ring: Der "
                  "Ausgang des ersten, Q, führt auf den Eingang des zweiten, dessen Ausgang, Q quer, auf den Eingang "
                  "des ersten zurückgeführt ist.")
    a = gt.Gate("N", 140, 50, "1", ["y"], neg_out=True)
    g1 = gt.Gate("G1", 470, 50, "1", ["Qn"], neg_out=True)
    g2 = gt.Gate("G2", 630, 50, "1", ["Q"], neg_out=True)
    f.gates += [a, g1, g2]
    # links: Ausgang auf eigenen Eingang
    f.wire(a.out_pin, (280, a.out_pin[1]))
    f.wire((250, a.out_pin[1]), (250, 150), (90, 150), (90, a.in_pin(0)[1]), a.in_pin(0))
    f.dot(250, a.out_pin[1])
    label(f, 290, a.out_pin[1] + 8, "y")
    # rechts: Ring aus zwei Invertern
    f.wire(g1.out_pin, g2.in_pin(0))
    f.wire(g2.out_pin, (740, g2.out_pin[1]), (740, 150), (420, 150), (420, g1.in_pin(0)[1]), g1.in_pin(0))
    label(f, 580, g1.out_pin[1] - 12, "Q", anchor="middle")
    label(f, 580, 142, "Q", neg=True, anchor="middle")
    f.labels += [text(170, 210, "ein Inverter", 20, weight="normal", cls="sec"),
                 text(580, 210, "zwei Inverter im Ring", 20, weight="normal", cls="sec")]
    return f


def check_rueckkopplung(netz) -> None:
    # Ein Inverter: kein stabiler Zustand (y wechselt in jedem Schritt)
    g, ins, out = next(t for t in netz["gates"] if t[0].name == "N")
    assert ins == [out], "Inverter muss auf sich selbst zurückgeführt sein"
    werte = [0]
    for _ in range(6):
        werte.append(int(not werte[-1]))
    assert werte == [0, 1, 0, 1, 0, 1, 0]
    # Zwei Inverter: beide Belegungen (Q, Q quer) = (0, 1) und (1, 0) sind stabil
    gates = {g.name: (ins, out) for g, ins, out in netz["gates"]}
    assert gates["G2"][0] == [gates["G1"][1]] and gates["G1"][0] == [gates["G2"][1]]
    for q in (0, 1):
        assert int(not q) == 1 - q and int(not (1 - q)) == q


# ---------------------------------------------------------------------------
# RS-Latch aus NOR bzw. NAND
# ---------------------------------------------------------------------------
def kreuz(f: gt.Figure, oben: gt.Gate, unten: gt.Gate, x_ab_q: float, x_ab_qn: float, x_ein_q: float,
          x_ein_qn: float, y_q: float, y_qn: float, x_end: float) -> None:
    """Kreuzkopplung: Ausgang oben (Q) auf Eingang 0 unten, Ausgang unten (Q quer) auf Eingang 1 oben."""
    qx, qy = oben.out_pin
    nx, ny = unten.out_pin
    f.wire((qx, qy), (x_end, qy))
    f.wire((nx, ny), (x_end, ny))
    f.wire((x_ab_q, qy), (x_ab_q, y_q), (x_ein_q, y_q), (x_ein_q, unten.in_pin(0)[1]), unten.in_pin(0))
    f.wire((x_ab_qn, ny), (x_ab_qn, y_qn), (x_ein_qn, y_qn), (x_ein_qn, oben.in_pin(1)[1]), oben.in_pin(1))
    f.dot(x_ab_q, qy)
    f.dot(x_ab_qn, ny)
    term(f, "Q", x_end, qy, False)
    term(f, "Qn", x_end, ny, False)
    label(f, x_end + 12, qy + 8, "Q")
    label(f, x_end + 12, ny + 8, "Q", neg=True)


def rs_latch(art: str) -> gt.Figure:
    nand = art == "nand"
    kind = "&" if nand else "≥1"
    name = "NAND" if nand else "NOR"
    ein_o, ein_u = ("S", "R") if nand else ("R", "S")
    desc = (f"Zwei {name}-Gatter übereinander. Das obere erhält am oberen Eingang "
            f"{'S quer' if nand else 'R'} und am unteren Eingang den zurückgeführten Ausgang des unteren Gatters; "
            f"sein Ausgang ist Q. Das untere erhält am oberen Eingang den zurückgeführten Ausgang Q und am unteren "
            f"Eingang {'R quer' if nand else 'S'}; sein Ausgang ist Q quer. Die beiden Rückführungen kreuzen sich "
            f"einmal ohne Verbindung.")
    f = gt.Figure(600, 300, f"RS-Latch aus zwei {name}-Gattern", desc)
    oben = gt.Gate("G1", 260, 40, kind, [ein_o, "Qn"], neg_out=True)
    unten = gt.Gate("G2", 260, 180, kind, ["Q", ein_u], neg_out=True)
    f.gates += [oben, unten]
    term(f, ein_o, 60, oben.in_pin(0)[1])
    term(f, ein_u, 60, unten.in_pin(1)[1])
    f.wire((60, oben.in_pin(0)[1]), oben.in_pin(0))
    f.wire((60, unten.in_pin(1)[1]), unten.in_pin(1))
    label(f, 48, oben.in_pin(0)[1] + 8, ein_o, neg=nand, anchor="end")
    label(f, 48, unten.in_pin(1)[1] + 8, ein_u, neg=nand, anchor="end")
    kreuz(f, oben, unten, x_ab_q=380, x_ab_qn=400, x_ein_q=200, x_ein_qn=220, y_q=150, y_qn=130, x_end=480)
    return f


def check_rs(netz, nand: bool) -> None:
    aktiv, ruhe = (0, 1) if nand else (1, 0)

    def e(s, r):
        return {"S": s, "R": r}
    q0 = {"G1": 0, "G2": 1}           # Q = 0 gespeichert
    q1 = {"G1": 1, "G2": 0}           # Q = 1 gespeichert
    setz = [(e(aktiv, ruhe), 4), (e(ruhe, ruhe), 4)]
    ruecks = [(e(ruhe, aktiv), 4), (e(ruhe, ruhe), 4)]
    assert endwert(netz, setz, q0, "Q") == 1 and endwert(netz, setz, q0, "Qn") == 0, "Setzen"
    assert endwert(netz, ruecks, q1, "Q") == 0 and endwert(netz, ruecks, q1, "Qn") == 1, "Rücksetzen"
    for st, q in ((q0, 0), (q1, 1)):
        assert endwert(netz, [(e(ruhe, ruhe), 6)], st, "Q") == q, "Speichern"
    # kritische Kombination: beide Ausgänge gleich (NOR: 0, NAND: 1)
    v = simulieren(netz, halten([(e(aktiv, aktiv), 4)]), q0)[-1]
    assert v["Q"] == v["Qn"] == (1 if nand else 0)
    # gleichzeitiges Verlassen: im Stufenmodell Schwingen, beide Ausgänge wechseln gemeinsam
    v = simulieren(netz, halten([(e(aktiv, aktiv), 4), (e(ruhe, ruhe), 6)]), q0)
    assert all(x["Q"] == x["Qn"] for x in v[4:]) and len({x["Q"] for x in v[5:]}) == 2
    # nacheinander verlassen: der zuletzt aktive Eingang entscheidet
    assert endwert(netz, [(e(aktiv, aktiv), 4), (e(aktiv, ruhe), 4), (e(ruhe, ruhe), 4)], q0, "Q") == 1
    assert endwert(netz, [(e(aktiv, aktiv), 4), (e(ruhe, aktiv), 4), (e(ruhe, ruhe), 4)], q1, "Q") == 0
    # Mindestdauer des Setzimpulses: zwei Gatterlaufzeiten genügen
    assert endwert(netz, [(e(aktiv, ruhe), 2), (e(ruhe, ruhe), 6)], q0, "Q") == 1


# ---------------------------------------------------------------------------
# Getaktetes RS-Latch und D-Latch
# ---------------------------------------------------------------------------
def getaktet(d_latch: bool) -> gt.Figure:
    if d_latch:
        title = "D-Latch aus einem getakteten RS-Latch"
        desc = ("Links die Eingänge D oben und C in der Mitte. Ein oberes UND-Gatter verknüpft D, mit einem "
                "Negationskreis am Eingang, mit C; ein unteres UND-Gatter verknüpft C mit D. Die Ausgänge führen "
                "auf ein RS-Latch aus zwei NOR-Gattern: das obere UND-Gatter auf das obere NOR-Gatter, dessen "
                "Ausgang Q ist, das untere auf das untere NOR-Gatter, dessen Ausgang Q quer ist. Die Leitung D "
                "verzweigt an einem Punkt und kreuzt die Leitung C ohne Verbindung.")
    else:
        title = "Getaktetes RS-Latch"
        desc = ("Links die Eingänge R oben, C in der Mitte und S unten. Ein oberes UND-Gatter verknüpft R mit C, ein "
                "unteres UND-Gatter verknüpft C mit S. Die Ausgänge führen auf ein RS-Latch aus zwei NOR-Gattern: "
                "das obere UND-Gatter auf das obere NOR-Gatter, dessen Ausgang Q ist, das untere auf das untere "
                "NOR-Gatter, dessen Ausgang Q quer ist. Die Leitung C verzweigt an einem Punkt zu beiden UND-Gattern.")
    f = gt.Figure(700, 340, title, desc)
    u_r = gt.Gate("UR", 220, 40, "&", ["D" if d_latch else "R", "C"], neg_in=(0,) if d_latch else ())
    u_s = gt.Gate("US", 220, 240, "&", ["C", "D" if d_latch else "S"])
    n1 = gt.Gate("G1", 380, 60, "≥1", ["r", "Qn"], neg_out=True)
    n2 = gt.Gate("G2", 380, 220, "≥1", ["Q", "s"], neg_out=True)
    f.gates += [u_r, u_s, n1, n2]
    f.wire(u_r.out_pin, n1.in_pin(0))
    f.wire(u_s.out_pin, n2.in_pin(1))
    # Takt
    term(f, "C", 60, 180)
    f.wire((60, 180), (160, 180))
    f.wire((160, 180), (160, u_r.in_pin(1)[1]), u_r.in_pin(1))
    f.wire((160, 180), (160, u_s.in_pin(0)[1]), u_s.in_pin(0))
    f.dot(160, 180)
    label(f, 48, 188, "C", anchor="end")
    if d_latch:
        term(f, "D", 60, u_r.in_pin(0)[1])
        f.wire((60, u_r.in_pin(0)[1]), u_r.in_pin(0))
        f.wire((120, u_r.in_pin(0)[1]), (120, u_s.in_pin(1)[1]), u_s.in_pin(1))
        f.dot(120, u_r.in_pin(0)[1])
        label(f, 48, u_r.in_pin(0)[1] + 8, "D", anchor="end")
    else:
        term(f, "R", 60, u_r.in_pin(0)[1])
        term(f, "S", 60, u_s.in_pin(1)[1])
        f.wire((60, u_r.in_pin(0)[1]), u_r.in_pin(0))
        f.wire((60, u_s.in_pin(1)[1]), u_s.in_pin(1))
        label(f, 48, u_r.in_pin(0)[1] + 8, "R", anchor="end")
        label(f, 48, u_s.in_pin(1)[1] + 8, "S", anchor="end")
    kreuz(f, n1, n2, x_ab_q=500, x_ab_qn=520, x_ein_q=340, x_ein_qn=360, y_q=190, y_qn=170, x_end=600)
    return f


def check_getaktet(netz, d_latch: bool) -> None:
    q0 = {"UR": 0, "US": 0, "G1": 0, "G2": 1}
    q1 = {"UR": 0, "US": 0, "G1": 1, "G2": 0}
    if d_latch:
        def e(c, d):
            return {"C": c, "D": d}
        for d in (0, 1):
            for st, q in ((q0, 0), (q1, 1)):
                # C = 0: speichern, gleichgültig was an D liegt
                assert endwert(netz, [(e(0, d), 6)], st, "Q") == q
                # C = 1: Q folgt D (transparent) und behält den Wert nach C = 0
                assert endwert(netz, [(e(1, d), 6)], st, "Q") == d
                assert endwert(netz, [(e(1, d), 6), (e(0, d), 2), (e(0, 1 - d), 6)], st, "Q") == d
                assert endwert(netz, [(e(1, d), 6)], st, "Qn") == 1 - d
    else:
        def e(c, s, r):
            return {"C": c, "S": s, "R": r}
        for s in (0, 1):
            for r in (0, 1):
                for st, q in ((q0, 0), (q1, 1)):
                    assert endwert(netz, [(e(0, s, r), 6)], st, "Q") == q, "C = 0 speichert"
        assert endwert(netz, [(e(1, 1, 0), 6)], q0, "Q") == 1
        assert endwert(netz, [(e(1, 0, 1), 6)], q1, "Q") == 0
        assert endwert(netz, [(e(1, 0, 0), 6)], q1, "Q") == 1
        # S = R = 1 nur bei C = 1 kritisch
        v = simulieren(netz, halten([(e(1, 1, 1), 6)]), q0)[-1]
        assert v["Q"] == v["Qn"] == 0


# ---------------------------------------------------------------------------
# Unbekannte Schaltung mit Rückführung (Übungsblatt, Aufgabe 5)
# ---------------------------------------------------------------------------
def lab_latch() -> gt.Figure:
    """Q = a ODER (b UND Q) mit einem UND- und einem ODER-Gatter: Setzen mit a, Halten mit b."""
    f = gt.Figure(600, 240, "Schaltung mit Rückführung",
                  "Ein UND-Gatter verknüpft den Eingang b mit dem zurückgeführten Ausgang Q. Ein ODER-Gatter "
                  "verknüpft den Eingang a mit dem Ausgang des UND-Gatters; sein Ausgang ist Q. Von Q führt eine "
                  "Leitung nach unten und zurück an den unteren Eingang des UND-Gatters.")
    u = gt.Gate("U", 200, 80, "&", ["b", "Q"])
    o = gt.Gate("O", 340, 40, "≥1", ["a", "u"])
    f.gates += [u, o]
    term(f, "a", 60, o.in_pin(0)[1])
    term(f, "b", 60, u.in_pin(0)[1])
    f.wire((60, o.in_pin(0)[1]), o.in_pin(0))
    f.wire((60, u.in_pin(0)[1]), u.in_pin(0))
    f.wire(u.out_pin, (300, u.out_pin[1]), (300, o.in_pin(1)[1]), o.in_pin(1))
    f.wire(o.out_pin, (500, o.out_pin[1]))
    f.wire((450, o.out_pin[1]), (450, 190), (160, 190), (160, u.in_pin(1)[1]), u.in_pin(1))
    f.dot(450, o.out_pin[1])
    term(f, "Q", 500, o.out_pin[1], False)
    label(f, 48, o.in_pin(0)[1] + 8, "a", anchor="end")
    label(f, 48, u.in_pin(0)[1] + 8, "b", anchor="end")
    label(f, 512, o.out_pin[1] + 8, "Q")
    return f


def check_lab_latch(netz) -> None:
    st0 = {"U": 0, "O": 0}
    st1 = {"U": 1, "O": 1}

    def e(a, b):
        return {"a": a, "b": b}
    assert endwert(netz, [(e(1, 1), 4), (e(0, 1), 4)], st0, "Q") == 1      # setzen, halten
    # wechseln a und b gleichzeitig von 10 auf 01, schwingt Q im Stufenmodell (0, 1, 0, 1, …)
    v = simulieren(netz, halten([(e(1, 0), 4), (e(0, 1), 6)]), st0)
    assert [x["Q"] for x in v[4:]] == [1, 0, 1, 0, 1, 0]
    # wird b eine Gatterlaufzeit vor a umgeschaltet, bleibt Q = 1
    assert endwert(netz, [(e(1, 0), 4), (e(1, 1), 1), (e(0, 1), 6)], st0, "Q") == 1
    assert endwert(netz, [(e(0, 1), 6)], st0, "Q") == 0                     # 0 bleibt 0
    assert endwert(netz, [(e(0, 1), 6)], st1, "Q") == 1                     # 1 bleibt 1
    assert endwert(netz, [(e(0, 0), 6)], st1, "Q") == 0                     # b = 0 löscht
    assert endwert(netz, [(e(1, 1), 6)], st0, "Q") == 1                     # a dominiert


# ---------------------------------------------------------------------------
# Blockschaltbilder
# ---------------------------------------------------------------------------
def dreieck(x: float, y: float, s: float = 16) -> str:
    """Kennzeichen des dynamischen Eingangs (Flankensteuerung) innen am linken Blockrand."""
    return (f'<polygon points="{x:.1f},{y - s / 2:.1f} {x + s:.1f},{y:.1f} {x:.1f},{y + s / 2:.1f}" '
            f'fill="none" stroke="{LINE}" stroke-width="2"/>')


def symbole() -> BlockFig:
    f = BlockFig(1000, 300, "Schaltzeichen: RS-Latch, D-Latch und D-Flip-Flop",
                 "Drei rechteckige Schaltzeichen nebeneinander. Links das RS-Latch mit den Eingängen S und R und "
                 "den Ausgängen Q und Q quer, am Ausgang Q quer ein Negationskreis. In der Mitte das D-Latch mit den Eingängen 1D und C1 und dem Ausgang "
                 "Q. Rechts das D-Flip-Flop mit denselben Bezeichnungen, aber einem kleinen Dreieck innen am "
                 "Takteingang C1 als Kennzeichen der Flankensteuerung.")
    titel = ["RS-Latch", "D-Latch", "D-Flip-Flop"]
    for k in range(3):
        x0 = 90 + k * 330
        b = Box(f"B{k}", x0, 50, 130, 150, [])
        f.boxes.append(b)
        ein = [("S", "S"), ("R", "R")] if k == 0 else [("1D", "D"), ("C1", "C")]
        for j, (innen, aussen) in enumerate(ein):
            y = 90 + 70 * j
            f.wire((x0 - 50, y), (x0, y))
            f.pins.append((b.name, (x0, y)))
            dx = 26 if (k == 2 and j == 1) else 10
            f.labels.append(text(x0 + dx, y + 7, innen, 20, anchor="start", weight="normal"))
            f.labels.append(text(x0 - 58, y + 8, aussen, anchor="end"))
            if k == 2 and j == 1:
                f.labels.append(dreieck(x0, y))
        aus = [("Q", False), ("Q", True)] if k == 0 else [("Q", False)]
        for j, (n, neg) in enumerate(aus):
            y = 90 + 70 * j
            f.wire((x0 + 130, y), (x0 + 180, y))
            f.pins.append((b.name, (x0 + 130, y)))
            f.labels += gt.var(x0 + 190, y + 8, n, neg, anchor="start")
            if neg:   # negierter Ausgang: Negationskreis außen am Blockrand (IEC 60617)
                f.labels.append(f'<circle cx="{x0 + 137}" cy="{y}" r="7" fill="#FFFFFF" stroke="{LINE}" '
                                f'stroke-width="2.5"/>')
        f.labels.append(text(x0 + 65, 250, titel[k], 21, weight="normal", cls="sec"))
    return f


def latch_kette() -> BlockFig:
    f = BlockFig(860, 300, "Zwei D-Latches in Kette",
                 "Zwei D-Latch-Bausteine mit den Eingängen 1D und C1 nebeneinander. Der Eingang D führt auf 1D des "
                 "linken Latches, dessen Ausgang Q1 auf 1D des rechten; dessen Ausgang ist Q2. Der Takt C führt "
                 "über einen Verzweigungspunkt auf die Takteingänge C1 beider Latches.")
    xs = (220, 520)
    for k, x0 in enumerate(xs):
        b = Box(f"L{k}", x0, 50, 130, 140, [])
        f.boxes.append(b)
        f.labels += [text(x0 + 10, 97, "1D", 20, anchor="start", weight="normal"),
                     text(x0 + 10, 167, "C1", 20, anchor="start", weight="normal")]
        f.pins += [(b.name, (x0, 90)), (b.name, (x0, 160)), (b.name, (x0 + 130, 90))]
        f.labels.append(text(x0 + 65, 220, f"Latch {k + 1}", 20, weight="normal", cls="sec"))
    f.wire((100, 90), (xs[0], 90))
    f.labels.append(text(88, 98, "D", anchor="end"))
    f.wire((xs[0] + 130, 90), (xs[1], 90))
    f.labels.append(text((xs[0] + 130 + xs[1]) / 2, 80, t6.name("Q", "1"), 22))
    f.wire((xs[1] + 130, 90), (760, 90))
    f.labels.append(text(772, 98, t6.name("Q", "2"), anchor="start"))
    f.wire((100, 260), (440, 260), (440, 160), (xs[1], 160))
    f.wire((160, 260), (160, 160), (xs[0], 160))
    f.dots.append((160, 260))
    f.labels.append(text(88, 268, "C", anchor="end"))
    return f


# ---------------------------------------------------------------------------
# Entprellen mit Wechseltaster und RS-Latch (Schaltzeichen gezeichnet, nicht simuliert)
# ---------------------------------------------------------------------------
def entprellung(nand: bool = False) -> str:
    """NOR-Latch: Mittelkontakt an U_B, Widerstände gegen Masse (Folie).
    NAND-Latch: Mittelkontakt an Masse, Widerstände gegen U_B, Eingänge low-aktiv (Übungsblatt)."""
    w, h = 860, 430
    L = f'stroke="{LINE}" stroke-width="2.5"'
    body = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="#FFFFFF"/>']

    def line(*pts):
        body.append(f'<polyline {L} fill="none" points="{" ".join(f"{x},{y}" for x, y in pts)}"/>')

    def dot(x, y):
        body.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{LINE}"/>')

    def masse(x, y):
        body.append(f'<line x1="{x - 18}" y1="{y}" x2="{x + 18}" y2="{y}" stroke="{LINE}" stroke-width="3"/>')

    def versorgung(x, y):
        body.append(f'<line x1="{x - 12}" y1="{y}" x2="{x + 12}" y2="{y}" stroke="{LINE}" stroke-width="3"/>')
        body.append(text(x, y - 16, t6.name("U", "B"), 22))

    def widerstand(x, y_an, y_koerper, nm):
        """Senkrechter Widerstand mit dem Körper von y_koerper bis y_koerper + 60."""
        oben, unten = (y_koerper, y_koerper + 60)
        if y_an > unten:
            line((x, y_an), (x, unten))
        else:
            line((x, y_an), (x, oben))
        body.append(f'<rect x="{x - 10}" y="{oben}" width="20" height="60" fill="#FFFFFF" {L}/>')
        body.append(text(x + 18, oben + 37, nm, 18, anchor="start", weight="normal"))

    y_a, y_b = 170, 270
    # Mittelkontakt: NOR-Variante an U_B (oben), NAND-Variante an Masse (unten)
    if nand:
        line((110, 220), (110, 380))
        masse(110, 380)
    else:
        versorgung(110, 80)
        line((110, 80), (110, 220))
    dot(110, 220)
    body.append(f'<line x1="110" y1="220" x2="216" y2="{y_b - 4}" {L} fill="none"/>')
    line((206, y_a - 10), (220, y_a), (300, y_a))   # Arbeitskontakt a
    line((220, y_b), (300, y_b))                     # Ruhekontakt b
    body.append(text(226, y_a - 14, "a", 20, anchor="start", weight="normal"))
    body.append(text(226, y_b + 32, "b", 20, anchor="start", weight="normal"))
    tx = 200 if nand else 150
    body.append(text(tx, 340 if not nand else 345, "Wechseltaster", 19, weight="normal", cls="sec"))
    body.append(text(tx, 364 if not nand else 369, "(Ruhelage)", 19, weight="normal", cls="sec"))
    line((300, y_a), (600, y_a))
    line((300, y_b), (600, y_b))
    dot(380, y_a)
    dot(470, y_b)
    if nand:
        # Widerstände nach oben an U_B; die Leitung zu R2 kreuzt die Leitung a ohne Verbindung
        for x, y_an, nm in ((380, y_a, "1"), (470, y_b, "2")):
            widerstand(x, y_an, 70, t6.name("R", nm))
            line((x, 70), (x, 50))
            versorgung(x, 50)
    else:
        for x, y_an, nm in ((380, y_a, "1"), (470, y_b, "2")):
            widerstand(x, y_an, 310, t6.name("R", nm))
            line((x, 370), (x, 395))
            masse(x, 395)
    # RS-Latch als Block
    body.append(f'<rect x="600" y="{y_a - 40}" width="140" height="180" rx="6" fill="#FFFFFF" {L}/>')
    for y, n in ((y_a, "S"), (y_b, "R")):
        body += gt.var(614, y + 7, n, nand, 20, "start")
    body.append(text(670, y_b + 68, "RS-Latch", 18, weight="normal", cls="sec"))
    line((740, y_a), (790, y_a))
    body.append(text(802, y_a + 8, "Q", anchor="start"))
    if nand:
        title = "Entprellen eines Wechseltasters mit einem NAND-RS-Latch"
        desc = ("Der Mittelkontakt eines Wechseltasters liegt an Masse. In der gezeichneten Ruhelage verbindet das "
                "Schaltglied ihn mit dem unteren Ruhekontakt b; der obere Arbeitskontakt a ist offen. Kontakt a "
                "führt zum low-aktiven Eingang S quer, Kontakt b zum low-aktiven Eingang R quer eines RS-Latches aus "
                "NAND-Gattern mit dem Ausgang Q. Jede der beiden Leitungen ist über einen Widerstand, R1 bzw. R2, mit "
                "der Versorgungsspannung U_B verbunden; die Leitung zum Widerstand R2 kreuzt die Leitung von Kontakt a "
                "ohne Verbindung.")
    else:
        title = "Entprellen eines Wechseltasters mit einem RS-Latch"
        desc = ("Links die Versorgungsspannung U_B am Mittelkontakt eines Wechseltasters. In der gezeichneten Ruhelage "
                "verbindet das Schaltglied den Mittelkontakt mit dem unteren Ruhekontakt b; der obere Arbeitskontakt a "
                "ist offen. Kontakt a führt zum Eingang S, Kontakt b zum Eingang R eines RS-Latches mit dem Ausgang Q. "
                "Jede der beiden Leitungen ist über einen Widerstand, R1 bzw. R2, mit Masse verbunden; die Leitung zum "
                "Widerstand R1 kreuzt die Leitung R ohne Verbindung.")
    style = t6.BLOCK_STYLE.replace("</style>", f"  .bar {{ stroke: {TEXT}; stroke-width: 2; }}\n</style>", 1)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">\n'
            f"<title>{title}</title>\n<desc>{desc}</desc>\n{style}\n" + "\n".join(body) + "\n</svg>\n")


# ---------------------------------------------------------------------------
def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for fname, fn, pruef in (
            ("t08_rueckkopplung.svg", rueckkopplung, check_rueckkopplung),
            ("t08_rs_nor.svg", lambda: rs_latch("nor"), lambda n: check_rs(n, False)),
            ("t08_rs_nand.svg", lambda: rs_latch("nand"), lambda n: check_rs(n, True)),
            ("t08_rs_getaktet.svg", lambda: getaktet(False), lambda n: check_getaktet(n, False)),
            ("t08_d_latch.svg", lambda: getaktet(True), lambda n: check_getaktet(n, True)),
            ("t08_lab_a5_latch.svg", lab_latch, check_lab_latch)):
        f = fn()
        netz = gt.check(f, fname, simulate=False)
        pruef(netz)
        (OUT / fname).write_text(f.render(), encoding="utf-8", newline="\n")
        print(f"{fname}: geprüft (Geometrie, Stufenmodell) und geschrieben")
    for fname, f in (("t08_symbole.svg", symbole()), ("t08_latch_kette.svg", latch_kette())):
        t6.check_geometry(f, fname)
        svg = f.render().replace("</style>", f"  .bar {{ stroke: {TEXT}; stroke-width: 2; }}\n</style>", 1)
        (OUT / fname).write_text(svg, encoding="utf-8", newline="\n")
        print(f"{fname}: geprüft und geschrieben")
    for fname, nand in (("t08_entprellung.svg", False), ("t08_lab_a3_entprellung.svg", True)):
        (OUT / fname).write_text(entprellung(nand), encoding="utf-8", newline="\n")
        print(f"{fname}: geschrieben")


if __name__ == "__main__":
    sys.exit(main())
