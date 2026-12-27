# Digitaltechnik (T4EIT1010)

Herzlich willkommen zur Vorlesung **Digitaltechnik (T4EIT1010)** an der Dualen Hochschule Baden-Württemberg Stuttgart, Studiengang Elektrotechnik und Informationstechnik, Studienrichtung Elektronik.

**Dozent:** Prof. Dr.-Ing. Daniel Klünder\
**Kurswebsite:** [dantschi.github.io/digitaltechnik](https://dantschi.github.io/digitaltechnik/)\
**Repository:** [github.com/dantschi/digitaltechnik](https://github.com/dantschi/digitaltechnik)

Auf dieser Seite finden Sie Folien, Handouts, Übungsblätter und Musterlösungen zu allen Terminen, sobald sie veröffentlicht sind. Die Quelltexte liegen im Repository unter [`vorlesungen/`](vorlesungen/) und [`labs/`](labs/).

Die Vorlesung führt von der Darstellung von Information durch Zahlen und Codes über den Entwurf von Schaltnetzen und Schaltwerken bis zu programmierbarer Logik und den elektrischen Eigenschaften realer Logikbausteine. Im Mittelpunkt stehen Verfahren, mit denen Sie digitale Schaltungen systematisch entwerfen, vereinfachen und überprüfen.

## Kursübersicht

Der rote Faden der Veranstaltung:

**Grundlagen und kombinatorische Logik → Sequenzielle Logik (Schaltwerke) → Hardware, PLD und Systemaspekte**

Jeder Termin umfasst 4 UE. Pro Termin: Folien (Reveal.js) und Handout-PDF in der Spalte „Vorlesung“, Übungsblatt und Musterlösung in der Spalte „Übung“. 

### Kapitel 1: Grundlagen und kombinatorische Logik (Termine 1–7)

| Termin | Thema | Schwerpunkte | Vorlesung | Übung |
|-------:|-------|--------------|:---------:|:-----:|
| 1 | Einführung & Zahlensysteme | Historischer Überblick, analog/digital, Abtastung, Quantisierung, Dual-, Oktal-, Hexadezimalsystem | [Folien](vorlesungen/01_einfuehrung_zahlensysteme.html) · [Handout](vorlesungen/01_einfuehrung_zahlensysteme-handout.pdf) | [Blatt](labs/lab_01_zahlensysteme.pdf) · [Lösung](labs/lab_01_zahlensysteme-musterloesung.pdf) |
| 2 | Binäre Arithmetik & Codes | Zweierkomplement, Addition und Subtraktion, BCD, ASCII | [Folien](vorlesungen/02_arithmetik_codes.html) · [Handout](vorlesungen/02_arithmetik_codes-handout.pdf) | [Blatt](labs/lab_02_arithmetik_codes.pdf) · [Lösung](labs/lab_02_arithmetik_codes-musterloesung.pdf) |
| 3 | Fehlererkennung & Boolesche Algebra | Gray-Code, Parität, Hamming-Distanz, Axiome, De Morgan | [Folien](vorlesungen/03_fehlererkennung_schaltalgebra.html) · [Handout](vorlesungen/03_fehlererkennung_schaltalgebra-handout.pdf) | [Blatt](labs/lab_03_fehlererkennung_schaltalgebra.pdf) · [Lösung](labs/lab_03_fehlererkennung_schaltalgebra-musterloesung.pdf) |
| 4 | Logische Funktionen & Normalformen | Wahrheitstabelle, DNF, KNF, Gatter, NAND/NOR-Universalität | [Folien](vorlesungen/04_funktionen_normalformen.html) · [Handout](vorlesungen/04_funktionen_normalformen-handout.pdf) | [Blatt](labs/lab_04_funktionen_normalformen.pdf) · [Lösung](labs/lab_04_funktionen_normalformen-musterloesung.pdf) |
| 5 | Systematische Vereinfachung | KV-Diagramm bis 4 Variablen, Primimplikanten, Don't-Cares, Bündelminimierung | [Folien](vorlesungen/05_systematische_vereinfachung.html) · [Handout](vorlesungen/05_systematische_vereinfachung-handout.pdf) | [Blatt](labs/lab_05_systematische_vereinfachung.pdf) · [Lösung](labs/lab_05_systematische_vereinfachung-musterloesung.pdf) |
| 6 | Kombinatorische Schaltungskomponenten I | Halb- und Volladdierer, Ripple-Carry-Addierer, Laufzeit, Komparator, Einstieg in Digital | [Folien](vorlesungen/06_kombinatorische_komponenten_1.html) · [Handout](vorlesungen/06_kombinatorische_komponenten_1-handout.pdf) | [Blatt](labs/lab_06_kombinatorische_komponenten_1.pdf) · [Lösung](labs/lab_06_kombinatorische_komponenten_1-musterloesung.pdf) |
| 7 | Kombinatorische Schaltungskomponenten II | Multiplexer, Demultiplexer, Decoder/Encoder, 7-Segment-Ansteuerung | [Folien](vorlesungen/07_kombinatorische_komponenten_2.html) · [Handout](vorlesungen/07_kombinatorische_komponenten_2-handout.pdf) | [Blatt](labs/lab_07_kombinatorische_komponenten_2.pdf) · [Lösung](labs/lab_07_kombinatorische_komponenten_2-musterloesung.pdf) |

### Kapitel 2: Sequenzielle Logik (Schaltwerke) (Termine 8–12)

| Termin | Thema | Schwerpunkte | Vorlesung | Übung |
|-------:|-------|--------------|:---------:|:-----:|
| 8 | Speicherelemente (Flip-Flops I) | Rückkopplung, RS-Latch, zustands- vs. flankengesteuert, Entprellen | [Folien](vorlesungen/08_speicherelemente.html) · [Handout](vorlesungen/08_speicherelemente-handout.pdf) | [Blatt](labs/lab_08_speicherelemente.pdf) · [Lösung](labs/lab_08_speicherelemente-musterloesung.pdf) |
| 9 | Flip-Flops II & Zeitverhalten | D-, JK-, T-Flip-Flop, Master-Slave, Setup- und Hold-Zeit | [Folien](vorlesungen/09_flipflops_zeitverhalten.html) · [Handout](vorlesungen/09_flipflops_zeitverhalten-handout.pdf) | [Blatt](labs/lab_09_flipflops_zeitverhalten.pdf) · [Lösung](labs/lab_09_flipflops_zeitverhalten-musterloesung.pdf) |
| 10 | Register & Zähler | Schieberegister, Asynchron- und Synchronzähler | [Folien](vorlesungen/10_register_zaehler.html) · [Handout](vorlesungen/10_register_zaehler-handout.pdf) | [Blatt](labs/lab_10_register_zaehler.pdf) · [Lösung](labs/lab_10_register_zaehler-musterloesung.pdf) |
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

Definitionen, Terminologie und didaktischer Aufbau orientieren sich an diesen beiden Lehrbüchern. 

## Tools und Ressourcen

| Tool | Einsatz | Link |
|------|---------|------|
| **Digital** (v0.31, Java ab Version 8) | Schaltnetze und Schaltwerke simulieren und mit Testfällen prüfen, Automaten entwerfen, ab Termin 6 | [github.com/hneemann/Digital](https://github.com/hneemann/Digital) |
| **QuizAcademy** | Wiederholungsquiz zu Beginn jedes Termins | Zugang über die Lehrveranstaltung |
| **Datenblatt eines 74HC-Logikbausteins** (Hersteller und Version noch festzulegen) | Pegel, Störspannungsabstand und Zeitverhalten in Termin 14 | — |

### Digital installieren

Installieren Sie Digital bis Termin 6 auf Ihrem Laptop:

1. Prüfen Sie, ob eine Java-Laufzeitumgebung ab Version 8 vorhanden ist: `java -version` in der Kommandozeile. Andernfalls installieren Sie eine aktuelle Java-Laufzeitumgebung (JRE oder JDK).
2. Laden Sie `Digital.zip` der Version v0.31 von der [Release-Seite des Projekts](https://github.com/hneemann/Digital/releases/tag/v0.31) herunter und entpacken Sie das Archiv in einen beliebigen Ordner. Eine Installation ist nicht nötig.
3. Starten Sie Digital unter Windows mit `Digital.exe`, unter Linux mit `Digital.sh` und unter macOS sowie auf allen Systemen mit `java -jar Digital.jar` im entpackten Ordner. Treten unter Windows mit hochauflösenden Bildschirmen Darstellungsfehler auf, verwenden Sie laut der beiliegenden Datei `Windows_Read.me` stattdessen `Digital_noD3D.exe`.
4. Die Dokumentation liegt im Ordner `docu/`, auf Deutsch als `Documentation_de.pdf`.

Legen Sie für jede Übung einen eigenen Ordner an: Digital findet eingebettete Teilschaltungen nur im selben Ordner oder in Unterordnern.

## OER und Lizenz

Dieses Vorlesungsmaterial ist eine **Open Educational Resource (OER)**. Die Vorlesungsinhalte – Texte, Code und Diagramme – stehen unter der Lizenz **[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)**.

Sie dürfen diese Inhalte teilen und bearbeiten, sofern Sie die Urheberschaft angemessen nennen, zum Beispiel: „Digitaltechnik (T4EIT1010), Daniel Klünder, DHBW Stuttgart, CC BY 4.0“. Der vollständige Lizenztext liegt in der Datei [`LICENSE`](LICENSE) im Repository.

**Ausnahme:** Hochschullogos und andere geschützte Markenzeichen (einschließlich des DHBW-Logos) sind von dieser Lizenz **ausdrücklich ausgenommen**. Sie unterliegen dem Markenrecht der jeweiligen Rechteinhaber und dürfen ohne deren Genehmigung nicht übernommen oder weiterverwendet werden.
