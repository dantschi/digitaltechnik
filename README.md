# Digitaltechnik (T4EIT1010)

Herzlich willkommen zur Vorlesung **Digitaltechnik (T4EIT1010)** an der Dualen Hochschule Baden-Württemberg Stuttgart, Studiengang Elektrotechnik und Informationstechnik, Studienrichtung Elektronik.

**Dozent:** Prof. Dr.-Ing. Daniel Klünder\
**Materialien:** automatisch erzeugte PDFs im Branch [`gh-pages`](https://github.com/dantschi/digitaltechnik/tree/gh-pages), verlinkt in den Tabellen unten\
**Kurswebsite:** [dantschi.github.io/digitaltechnik](https://dantschi.github.io/digitaltechnik/) (nur erreichbar, solange GitHub Pages aktiv ist)\
**Repository:** [github.com/dantschi/digitaltechnik](https://github.com/dantschi/digitaltechnik)

Auf dieser Seite finden Sie Folien, Handouts, Übungsblätter und Musterlösungen zu allen Terminen, sobald sie veröffentlicht sind. Die Quelltexte liegen im Repository unter [`vorlesungen/`](https://github.com/dantschi/digitaltechnik/tree/main/vorlesungen) und [`labs/`](https://github.com/dantschi/digitaltechnik/tree/main/labs).

Die Vorlesung führt von der Darstellung von Information durch Zahlen und Codes über den Entwurf von Schaltnetzen und Schaltwerken bis zu programmierbarer Logik und den elektrischen Eigenschaften realer Logikbausteine. Im Mittelpunkt stehen Verfahren, mit denen Sie digitale Schaltungen systematisch entwerfen, vereinfachen und überprüfen.

## Kursübersicht

Der rote Faden der Veranstaltung:

**Grundlagen und kombinatorische Logik → Sequenzielle Logik (Schaltwerke) → Hardware, PLD und Systemaspekte**

Jeder Termin umfasst 4 UE. Pro Termin: Handout-PDF (Folien mit Lernnotizen) in der Spalte „Vorlesung“, Übungsblatt und Musterlösung als PDF in der Spalte „Übung“. Die PDFs werden bei jedem Push auf `main` per GitHub Actions gebaut und im Branch `gh-pages` abgelegt; die Links öffnen sie dort (bei einem privaten Repository nur für Personen mit Zugriff darauf).

### Kapitel 1: Grundlagen und kombinatorische Logik (Termine 1–7)

| Termin | Thema | Schwerpunkte | Vorlesung | Übung |
|-------:|-------|--------------|:---------:|:-----:|
| 1 | Einführung & Zahlensysteme | Historischer Überblick, analog/digital, Abtastung, Quantisierung, Dual-, Oktal-, Hexadezimalsystem | [Handout](https://github.com/dantschi/digitaltechnik/blob/gh-pages/vorlesungen/01_einfuehrung_zahlensysteme-handout.pdf) | [Blatt](https://github.com/dantschi/digitaltechnik/blob/gh-pages/labs/lab_01_zahlensysteme.pdf) · [Lösung](https://github.com/dantschi/digitaltechnik/blob/gh-pages/labs/lab_01_zahlensysteme-musterloesung.pdf) |
| 2 | Binäre Arithmetik & Codes | Zweierkomplement, Addition und Subtraktion, BCD, ASCII | [Handout](https://github.com/dantschi/digitaltechnik/blob/gh-pages/vorlesungen/02_arithmetik_codes-handout.pdf) | [Blatt](https://github.com/dantschi/digitaltechnik/blob/gh-pages/labs/lab_02_arithmetik_codes.pdf) · [Lösung](https://github.com/dantschi/digitaltechnik/blob/gh-pages/labs/lab_02_arithmetik_codes-musterloesung.pdf) |
| 3 | Fehlererkennung & Boolesche Algebra | Gray-Code, Parität, Hamming-Distanz, CRC, Axiome, De Morgan | [Handout](https://github.com/dantschi/digitaltechnik/blob/gh-pages/vorlesungen/03_fehlererkennung_schaltalgebra-handout.pdf) | [Blatt](https://github.com/dantschi/digitaltechnik/blob/gh-pages/labs/lab_03_fehlererkennung_schaltalgebra.pdf) · [Lösung](https://github.com/dantschi/digitaltechnik/blob/gh-pages/labs/lab_03_fehlererkennung_schaltalgebra-musterloesung.pdf) |
| 4 | Logische Funktionen & Normalformen | Wahrheitstabelle, DNF, KNF, Gatter, NAND/NOR-Universalität | — | — |
| 5 | Systematische Vereinfachung | KV-Diagramm, Don't-Care, Bündelminimierung | — | — |
| 6 | Kombinatorische Schaltungskomponenten I | Halb- und Volladdierer, Ripple-Carry-Addierer, Komparator | — | — |
| 7 | Kombinatorische Schaltungskomponenten II | Multiplexer, Demultiplexer, Decoder/Encoder, 7-Segment-Ansteuerung | — | — |

### Kapitel 2: Sequenzielle Logik (Schaltwerke) (Termine 8–12)

| Termin | Thema | Schwerpunkte | Vorlesung | Übung |
|-------:|-------|--------------|:---------:|:-----:|
| 8 | Speicherelemente (Flip-Flops I) | Rückkopplung, RS-Latch, zustands- vs. flankengesteuert | — | — |
| 9 | Flip-Flops II & Zeitverhalten | D-, JK-, T-Flip-Flop, Master-Slave, Setup- und Hold-Zeit | — | — |
| 10 | Register & Zähler | Schieberegister, Asynchron- und Synchronzähler | — | — |
| 11 | Zustandsautomaten (FSM) I | Moore- und Mealy-Automat, Zustandsdiagramm | — | — |
| 12 | Zustandsautomaten (FSM) II | Systematischer Automatenentwurf | — | — |

### Kapitel 3: Hardware, PLD und Systemaspekte (Termine 13–15)

| Termin | Thema | Schwerpunkte | Vorlesung | Übung |
|-------:|-------|--------------|:---------:|:-----:|
| 13 | Programmierbare Logik | ROM/PROM, PAL/GAL, CPLD, FPGA, rechnergestützter Entwurf | — | — |
| 14 | Schaltkreisfamilien & Pegel | CMOS-Inverter, Pegel, Störspannungsabstand, Verlustleistung | — | — |
| 15 | Bussysteme & Abschluss | Open Collector/Open Drain, Tri-State, Bustreiber, Reflexionen, Abschluss; Prüfungsvorbereitung | — | — |

**Hinweise:** Das Handout-PDF enthält den Folieninhalt mit den Lernnotizen. Die Reveal.js-Vortragsfolien (Speaker View: Taste **S**) liegen ebenfalls im Branch `gh-pages` unter `vorlesungen/`. Solange GitHub Pages aktiv ist, öffnen Sie sie über die Kurswebsite; andernfalls laden Sie den Branch `gh-pages` herunter (*Code → Download ZIP*) und öffnen die HTML-Datei lokal im Browser. Quelltexte unter [`vorlesungen/`](https://github.com/dantschi/digitaltechnik/tree/main/vorlesungen) und [`labs/`](https://github.com/dantschi/digitaltechnik/tree/main/labs).

### Probeklausur

| Dokument | Studierende | Musterlösung |
|----------|:-----------:|:------------:|
| Probeklausur (Besprechung in Termin 15) | — | — |

## Literatur

Zentrale Referenzen dieses Moduls:

> **Fricke, Klaus**  
> *Digitaltechnik. Lehr- und Übungsbuch für Elektrotechniker und Informatiker*  
> 11. Auflage, Springer Vieweg, Wiesbaden 2026. ISBN 978-3-658-52607-8, [DOI 10.1007/978-3-658-52608-5](https://doi.org/10.1007/978-3-658-52608-5)

> **Gehrke, Winfried; Winzker, Marco**  
> *Digitaltechnik. Grundlagen, VHDL, FPGAs, Mikrocontroller*  
> 8. Auflage, Springer Vieweg, Berlin, Heidelberg 2022. ISBN 978-3-662-63953-5, [DOI 10.1007/978-3-662-63954-2](https://doi.org/10.1007/978-3-662-63954-2)

Definitionen, Terminologie und didaktischer Aufbau orientieren sich an diesen beiden Lehrbüchern. 

## Tools und Ressourcen

| Tool | Einsatz | Link |
|------|---------|------|
| **Digital** (v0.31, Java ab Version 8) | Schaltnetze und Schaltwerke simulieren und mit Testfällen prüfen, Automaten entwerfen, ab Termin 6 | [github.com/hneemann/Digital](https://github.com/hneemann/Digital) |
| **QuizAcademy** | Wiederholungsquiz zu Beginn jedes Termins | Zugang über die Lehrveranstaltung |
| **Datenblatt eines 74HC-Logikbausteins** (Hersteller und Version noch festzulegen) | Pegel, Störspannungsabstand und Zeitverhalten in Termin 14 | — |

## OER und Lizenz

Dieses Vorlesungsmaterial ist eine **Open Educational Resource (OER)**. Die Vorlesungsinhalte – Texte, Code und Diagramme – stehen unter der Lizenz **[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)**.

Sie dürfen diese Inhalte teilen und bearbeiten, sofern Sie die Urheberschaft angemessen nennen, zum Beispiel: „Digitaltechnik (T4EIT1010), Daniel Klünder, DHBW Stuttgart, CC BY 4.0“. Der vollständige Lizenztext liegt in der Datei [`LICENSE`](https://github.com/dantschi/digitaltechnik/blob/main/LICENSE) im Repository.

**Ausnahme:** Hochschullogos und andere geschützte Markenzeichen (einschließlich des DHBW-Logos) sind von dieser Lizenz **ausdrücklich ausgenommen**. Sie unterliegen dem Markenrecht der jeweiligen Rechteinhaber und dürfen ohne deren Genehmigung nicht übernommen oder weiterverwendet werden.
