# Digitaltechnik (T4EIT1010)

Herzlich willkommen zur Vorlesung **Digitaltechnik (T4EIT1010)** an der Dualen Hochschule Baden-Württemberg Stuttgart, Studiengang Elektrotechnik und Informationstechnik, Studienrichtung Elektronik.

**Dozent:** Prof. Dr.-Ing. Daniel Klünder\
**Kurswebsite:** [dantschi.github.io/digitaltechnik](https://dantschi.github.io/digitaltechnik/)\
**Repository:** [github.com/dantschi/digitaltechnik](https://github.com/dantschi/digitaltechnik)

Auf dieser Seite finden Sie Folien, Handouts, Übungsblätter und Musterlösungen zu allen Terminen, sobald sie veröffentlicht sind. Die Quelltexte liegen im Repository unter [`vorlesungen/`](vorlesungen/) und [`labs/`](labs/).

Die Vorlesung führt von der Darstellung von Information durch Zahlen und Codes über den Entwurf von Schaltnetzen und Schaltwerken bis zu programmierbarer Logik und den elektrischen Eigenschaften realer Logikbausteine. Im Mittelpunkt stehen Verfahren, mit denen Sie digitale Schaltungen systematisch entwerfen, vereinfachen und überprüfen.

## Kursrahmen und Lernziele

| Rahmen | Angaben zur Veranstaltung |
|--------|---------------------------|
| Studiengang und Studienrichtung | Elektrotechnik und Informationstechnik, Studienrichtung Elektronik |
| Semester | 1. Semester. Abweichend vom Modulhandbuch (1. Studienjahr, Moduldauer 2 Semester) finden alle Präsenzstunden im 1. Semester statt. |
| Vorausgesetzte Kenntnisse | Laut Modulhandbuch keine. Annahme: Schulmathematik; für die Termine 14 und 15 Grundlagen der Elektrotechnik (ohmsches Gesetz, Kondensator, elektrische Leistung) aus dem parallel laufenden Grundlagenmodul. |
| Präsenz- und Selbstlernzeit | Workload 150 h (5 ECTS-Leistungspunkte). Präsenz: 15 Termine à 4 Unterrichtseinheiten (UE) à 45 min. Selbststudium: 90 h, davon laut Modulhandbuch bis zu 12 h begleitetes Selbststudium möglich. |
| Ablauf eines Termins | Wiederholungsquiz zum vorherigen Termin (QuizAcademy), aktivierende Einstiegsfrage, Theorie mit eingestreuten Übungsaufgaben, Abschluss mit Zusammenfassung |
| Prüfungsform und Hilfsmittel | Klausur, 120 min, benotet. Hilfsmittel: eine zweiseitige Formelsammlung; kein Taschenrechner. |
| Technische Voraussetzungen | Simulationswerkzeug Digital ab Termin 6 (Version v0.31, Java ab Version 8); Datenblatt eines Logikbausteins der 74HC-Familie in Termin 14. Unterrichtssprache Deutsch, englische Fachbegriffe werden zugeordnet (Modulhandbuch: Deutsch/Englisch). |
| Modulvorgaben | Modulhandbuch T4EIT1010 Digitaltechnik, Studienbereich Technik, DHBW Stuttgart: formale Angaben, Prüfungsform, Workload, Qualifikationsziele, Lerneinheiten und Inhalte, Literatur. Fassung bzw. Stand noch zu ergänzen. Struktur und Inhalte folgen der Gliederung des Vorjahres; Abweichungen von Inhalten und Gewichtung des Modulhandbuchs sind zulässig. |

Die folgenden Lernziele konkretisieren die Qualifikationsziele des Modulhandbuchs zur Fach- und Methodenkompetenz. Nach Abschluss der Veranstaltung können Sie:

1. Zahlen zwischen Stellenwertsystemen umrechnen, mit fester Bitbreite im Zweierkomplement rechnen und dabei Übertrag und Überlauf unterscheiden.
2. Codes nach ihrem Zweck auswählen und ihre Fähigkeit zur Fehlererkennung und -korrektur anhand der Hamming-Distanz beurteilen.
3. aus einer Textbeschreibung eine Schaltfunktion aufstellen, sie mit Schaltalgebra und KV-Diagramm minimieren und als Gatterschaltung realisieren.
4. kombinatorische Standardkomponenten wie Addierer, Komparator, Multiplexer und Decoder analysieren und zur Lösung von Aufgaben einsetzen.
5. das Verhalten von Latches und Flip-Flops in Zeitablaufdiagrammen bestimmen und Verletzungen von Setup- und Hold-Zeit erkennen.
6. Register, Zähler und Zustandsautomaten (Moore, Mealy) systematisch von der Spezifikation bis zur Schaltung entwerfen und überprüfen.
7. den Aufbau programmierbarer Logikbausteine von PAL/GAL bis FPGA erklären und eine Schaltfunktion in eine PLD-Matrix abbilden.
8. Kenngrößen realer CMOS-Logikbausteine aus Datenblättern entnehmen, Störspannungsabstände und Verlustleistung berechnen sowie Busanschaltungen mit Open-Drain- und Tri-State-Ausgängen und Leitungsabschluss beurteilen.

Die Planung der Termine mit Ablauf, Quizthemen, Übungen, Literaturkapiteln und Prüfungsbezug steht im [Kursplan](KURSPLAN.md).

## Kursübersicht

Der rote Faden der Veranstaltung:

**Grundlagen und kombinatorische Logik → Sequenzielle Logik (Schaltwerke) → Hardware, PLD und Systemaspekte**

Jeder Termin umfasst 4 UE. Pro Termin: Folien (Reveal.js) und Handout-PDF in der Spalte „Vorlesung“, Übungsblatt und Musterlösung in der Spalte „Übung“. Links verweisen auf die Kurswebsite (relativ, funktioniert lokal und auf Pages). „—“ bedeutet: Material ist geplant und wird ergänzt, sobald es erstellt und geprüft ist.

### Kapitel 1: Grundlagen und kombinatorische Logik (Termine 1–7)

| Termin | Thema | Schwerpunkte | Vorlesung | Übung |
|-------:|-------|--------------|:---------:|:-----:|
| 1 | Einführung & Zahlensysteme | Analog/digital, Abtastung, Quantisierung, Dual-, Oktal-, Hexadezimalsystem | [Folien](vorlesungen/01_einfuehrung_zahlensysteme.html) · [Handout](vorlesungen/01_einfuehrung_zahlensysteme-handout.pdf) | [Blatt](labs/lab_01_zahlensysteme.pdf) · [Lösung](labs/lab_01_zahlensysteme-musterloesung.pdf) |
| 2 | Binäre Arithmetik & Codes | Zweierkomplement, Addition und Subtraktion, BCD, ASCII | [Folien](vorlesungen/02_arithmetik_codes.html) · [Handout](vorlesungen/02_arithmetik_codes-handout.pdf) | [Blatt](labs/lab_02_arithmetik_codes.pdf) · [Lösung](labs/lab_02_arithmetik_codes-musterloesung.pdf) |
| 3 | Fehlererkennung & Boolesche Algebra | Gray-Code, Parität, Hamming-Distanz, CRC, Axiome, De Morgan | — | — |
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

**Hinweise:** Folien im Browser öffnen (Speaker View: Taste **S**). Handout-PDF = Folieninhalt mit Skriptnotizen. Quelltexte unter [`vorlesungen/`](vorlesungen/) und [`labs/`](labs/).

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

Definitionen, Terminologie und didaktischer Aufbau orientieren sich an diesen beiden Lehrbüchern. Die passenden Kapitel je Termin stehen im [Kursplan](KURSPLAN.md).

Weitere Literatur laut Modulhandbuch:

- Beuth, K.: *Elektronik 4: Digitaltechnik.* Vogel Verlag.
- Borgmeyer, J.: *Grundlagen der Digitaltechnik.* Fachbuchverlag Leipzig.
- Lipp, H. M.; Becker, J.: *Grundlagen der Digitaltechnik.* Oldenbourg Verlag.
- Siemers, C.; Sikora, A.: *Taschenbuch Digitaltechnik.* Hanser Verlag.

## Tools und Ressourcen

| Tool | Einsatz | Link |
|------|---------|------|
| **Digital** (v0.31, Java ab Version 8) | Schaltnetze und Schaltwerke simulieren und mit Testfällen prüfen, Automaten entwerfen, ab Termin 6 | [github.com/hneemann/Digital](https://github.com/hneemann/Digital) |
| **QuizAcademy** | Wiederholungsquiz zu Beginn jedes Termins | Zugang über die Lehrveranstaltung |
| **Datenblatt eines 74HC-Logikbausteins** (Hersteller und Version noch festzulegen) | Pegel, Störspannungsabstand und Zeitverhalten in Termin 14 | — |

### Kursglossar

Das [Kursglossar](GLOSSAR.md) erklärt die bevorzugten Fachbegriffe, ihre Bedeutung und die Zuordnung zu Synonymen und englischen Bezeichnungen. Diese Bezeichnungen gelten gemeinsam für Folien, Übungen und Quiz.

## OER und Lizenz

Dieses Vorlesungsmaterial ist eine **Open Educational Resource (OER)**. Die Vorlesungsinhalte – Texte, Code und Diagramme – stehen unter der Lizenz **[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)**.

Sie dürfen diese Inhalte teilen und bearbeiten, sofern Sie die Urheberschaft angemessen nennen, zum Beispiel: „Digitaltechnik (T4EIT1010), Daniel Klünder, DHBW Stuttgart, CC BY 4.0“. Der vollständige Lizenztext liegt in der Datei [`LICENSE`](LICENSE) im Repository.

**Ausnahme:** Hochschullogos und andere geschützte Markenzeichen (einschließlich des DHBW-Logos) sind von dieser Lizenz **ausdrücklich ausgenommen**. Sie unterliegen dem Markenrecht der jeweiligen Rechteinhaber und dürfen ohne deren Genehmigung nicht übernommen oder weiterverwendet werden.

## Hinweise zum Repository

Die Materialien entstehen mit [Quarto](https://quarto.org/) aus den Quelltexten in diesem Repository. Wie Sie die Website, Handouts und Übungsblätter selbst erzeugen, beschreibt die [technische Anleitung](TEMPLATE.md). Die Planung aller Termine für Lehrende steht im [Kursplan](KURSPLAN.md).
