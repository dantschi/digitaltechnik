# Kursplan Digitaltechnik (T4EIT1010)

Planungsentwurf für Lehrende, Stand 30.11.2026. Die Kursstartseite fasst Kursrahmen, Lernziele und Terminfolge zusammen ([README.md](README.md#kursrahmen-und-lernziele)); dieses Dokument enthält die Planung der 15 Termine mit Ablauf, Quiz, Einstiegsfragen, eingestreuten Übungen, Literaturbezug und Prüfungsbezug.

## Grundlagen der Planung

| Quelle bzw. Entscheidung | Inhalt | Status |
|--------------------------|--------|--------|
| Modulhandbuch T4EIT1010 „Digitaltechnik“, Studienbereich Technik, Elektrotechnik und Informationstechnik, Studienrichtung Elektronik, DHBW Stuttgart | Workload 150 h (5 ECTS), davon Präsenz 60 und Selbststudium 90 h; Lehrformen Vorlesung, Übung, Labor; Klausur 120 min, benotet; Qualifikationsziele, Inhaltsliste, Literatur; begleitetes Selbststudium bis 12 h möglich | Verbindliche Vorgabe; Fassung bzw. Stand im vorliegenden Auszug nicht angegeben |
| Angaben des Lehrenden | 15 Termine à 4 Unterrichtseinheiten (UE) à 45 min, alle im 1. Semester. Jeder Termin enthält Quizfragen, Theorie und Übungsaufgaben: zuerst ein Quiz zur Wiederholung des vorherigen Termins, dann Theorie mit eingestreuten Übungsaufgaben. Klausurhilfsmittel: eine zweiseitige Formelsammlung, kein Taschenrechner. Simulationswerkzeug: Digital. Zentrale Literatur: Fricke sowie Gehrke/Winzker. Inhaltliche Abweichungen und andere Gewichtungen als im Modulhandbuch sind zulässig. | Verbindliche Vorgabe für diesen Kurs |
| Gliederung des Vorjahres (Vorlesungsplan Digitaltechnik, bereitgestellte Tabelle) | Drei Kapitel, 15 Termine mit Themen, Inhalten, Übungsvorschlägen und Anpassungshinweisen; bisher Termine 1–9 im 1. und 10–15 im 2. Semester | Verbindliche Struktur; Themen, Inhalte und Reihenfolge unverändert übernommen |
| Lernziele, Einstiegsfragen, Quizthemen, Zeitaufteilung, Literaturzuordnung, Selbststudium | Ausarbeitung in diesem Dokument | Didaktische Planung, anpassbar |

Die Anpassungshinweise der Gliederung sind Teil der Planung: PAL/GAL nur konzeptionell als Vorläufer von CPLD/FPGA, Hardwarebeschreibungssprachen nur als Konzept, Schwerpunkt CMOS statt TTL-Transistorschaltungen, Reflexionen nur phänomenologisch, ein Simulationswerkzeug ab Termin 6 sowie die Arbeit mit dem Datenblatt eines 74HC00 in Termin 14.

## Terminablauf

Jeder Termin umfasst 4 UE = 180 min reine Lehrzeit; Pausen sind nicht eingerechnet (Annahme). Der Ablauf folgt demselben Muster:

| Phase | Dauer | Inhalt |
|-------|------:|--------|
| Wiederholungsquiz | 15 min | 4–6 Quizfragen in QuizAcademy zum vorherigen Termin mit 30 s Antwortzeit je Frage, anschließend kurze Besprechung der häufigsten Fehler. In Termin 1 stattdessen Kursorganisation. |
| Einstiegsfrage | 10 min | Aktivierende Frage zum neuen Thema; Antworten mit Begründung sammeln, Auflösung im Verlauf oder im Abschluss |
| Theorie mit eingestreuten Übungen | 140 min | Zwei bis drei Blöcke aus Theorie und unmittelbar folgender Übungsaufgabe mit Besprechung |
| Abschluss | 15 min | Rückgriff auf die Einstiegsfrage, Zusammenfassung, Fragen, Hinweis auf Übungsblatt und Inhalte für die Formelsammlung |

Das Quiz läuft in QuizAcademy, bevor die Folien des neuen Termins beginnen; die Foliensätze beginnen damit wie in den [Folienregeln](vorlesungen/AGENTS.md#aktivierende-einstiegsfrage-je-vorlesung) vorgesehen mit der Einstiegsfrage. Die Quizdatei eines Termins enthält Fragen zu dessen Inhalten und wird zu Beginn des folgenden Termins eingesetzt (Vorschlag: `quizacademy/termin_NN.csv`). Das Quiz zu Termin 15 bearbeiten die Studierenden im Selbststudium.

Da kein Taschenrechner zugelassen ist, sind Zahlenwerte in Übungen, Quizfragen und Klausuraufgaben so zu wählen, dass sie von Hand lösbar sind: bitweise Rechnungen mit höchstens 8 Bit, größere Wortbreiten bis 16 Bit nur in hexadezimaler Schreibweise oder über Zweierpotenzen, Zehnerpotenzen mit kleinen Faktoren.

## Termine und Zeitbudget

Alle Termine haben denselben Umfang. Die Schwerpunkte der Gliederung zeigen sich im Übungsanteil: Termine mit typischen Klausuraufgaben (Zweierkomplement, KV-Diagramm, Automatenentwurf) erhalten mehr Übungszeit, theorielastige Termine mehr Erarbeitung.

| Nr. | Thema | Quiz | Einstieg | Theorie | Übungen | Abschluss | Summe (min) |
|----:|-------|-----:|---------:|--------:|--------:|----------:|------------:|
| | **Kapitel 1: Grundlagen und kombinatorische Logik (28 UE)** | | | | | | |
| 1 | Einführung & Zahlensysteme | 20 (Org., Rückblick) | 10 | 80 | 55 | 15 | 180 |
| 2 | Binäre Arithmetik & Codes | 15 | 10 | 65 | 75 | 15 | 180 |
| 3 | Fehlererkennung & Boolesche Algebra | 15 | 10 | 85 | 55 | 15 | 180 |
| 4 | Logische Funktionen & Normalformen | 15 | 10 | 70 | 70 | 15 | 180 |
| 5 | Systematische Vereinfachung | 15 | 10 | 55 | 85 | 15 | 180 |
| 6 | Kombinatorische Schaltungskomponenten I | 15 | 10 | 65 | 75 | 15 | 180 |
| 7 | Kombinatorische Schaltungskomponenten II | 15 | 10 | 70 | 70 | 15 | 180 |
| | **Kapitel 2: Sequenzielle Logik (Schaltwerke) (20 UE)** | | | | | | |
| 8 | Speicherelemente (Flip-Flops I) | 15 | 10 | 80 | 60 | 15 | 180 |
| 9 | Flip-Flops II & Zeitverhalten | 15 | 10 | 75 | 65 | 15 | 180 |
| 10 | Register & Zähler | 15 | 10 | 70 | 70 | 15 | 180 |
| 11 | Zustandsautomaten (FSM) I | 15 | 10 | 75 | 65 | 15 | 180 |
| 12 | Zustandsautomaten (FSM) II | 15 | 10 | 50 | 90 | 15 | 180 |
| | **Kapitel 3: Hardware, PLD und Systemaspekte (12 UE)** | | | | | | |
| 13 | Programmierbare Logik | 15 | 10 | 80 | 60 | 15 | 180 |
| 14 | Schaltkreisfamilien & Pegel | 15 | 10 | 80 | 60 | 15 | 180 |
| 15 | Bussysteme & Abschluss | 15 | 10 | 55 | 35 | 65 | 180 |
| | **Gesamt** | **230** | **150** | **1055** | **990** | **275** | **2700** |

Der Abschluss von Termin 15 umfasst rund 50 min Besprechung der Probeklausur; dieser Anteil dient zugleich als Zeitpuffer. Bei Verzug wird die Besprechung gekürzt und die Musterlösung im Selbststudium bearbeitet.

## Abdeckung des Modulhandbuchs

Abweichungen und andere Gewichtungen als im Modulhandbuch sind zulässig. Die Tabelle zeigt, wo die dort genannten Inhalte vorkommen.

| Inhalt laut Modulhandbuch | Termin(e) | Hinweis |
|---------------------------|-----------|---------|
| Grundbegriffe, Quantisierung | 1 | |
| Binäre Zahlensysteme | 1, 2 | |
| Codes mit und ohne Fehlerkorrektur | 2, 3 | BCD, ASCII, Gray-Code, Parität, Hamming-Code |
| Logische Verknüpfungen, Schaltalgebra | 3, 4 | |
| Rechenregeln | 3 | Axiome, De-Morgan-Regeln |
| Methoden des Entwurfs und der Vereinfachung | 4, 5 | |
| Anwendungen (Decoder, Multiplexer, etc.) | 6, 7 | |
| Speicherschaltungen, Schaltwerke | 8 | |
| Flip Flop und Register | 8, 9, 10 | |
| Entwurfstechniken für Schaltwerke | 10, 11, 12 | |
| Anwendung (Zähler, Teiler, etc.) | 10 | „Teiler“ steht nicht wörtlich in der Gliederung; die Einstiegsfrage zu Termin 10 behandelt den Asynchronzähler als Frequenzteiler. |
| Programmierbare Logik (nur PLD); Einführung in PAL, GAL | 13 | |
| Rechnergestützter Entwurf | 6–13 | Simulation, Testfälle und Automatenentwurf in Digital; JEDEC-Export für GAL16V8/GAL22V10 in Termin 13; Entwurfsablauf mit Hardwarebeschreibungssprachen als Ausblick |
| Schaltkreistechnik und -familien (TTL, CMOS) | 14, 15 | Schwerpunkt CMOS; TTL für historische Pegel und Open Collector |
| Pegel, Störspannungsabstand | 14 | |
| Übergangskennlinie | 14 | |
| Verlustleistung | 14 | |
| Zeitverhalten | 6, 9, 10, 14 | Ripple-Laufzeit, Setup/Hold, Laufzeiten im Asynchronzähler, Gatterlaufzeit aus dem Datenblatt |
| Hinweise zum Einsatz in der Schaltung | 14, 15 | Datenblattarbeit, Fan-Out, Busanschaltung |
| Interfacetechniken, Bussysteme; Bustreiberschaltungen | 15 | |
| Abschlüsse, Reflexionen | 15 | Phänomenologisch mit Grobkonzept Wellenwiderstand |

Die Lehrform „Labor“ ist in der Gliederung nicht als eigener Termin vorgesehen. Vorschlag: Simulationsübungen mit Digital in Präsenz und im begleiteten Selbststudium als Laboranteil nutzen (siehe [Offene Punkte](#offene-punkte-und-nötige-entscheidungen)).

## Literatur und Werkzeuge

Zentrale Literatur (Angaben laut Verlagsseiten, geprüft am 30.11.2026; beide sind dort als aktuelle Auflage ausgewiesen):

- Fricke, Klaus: *Digitaltechnik. Lehr- und Übungsbuch für Elektrotechniker und Informatiker.* 11. Auflage. Wiesbaden: Springer Vieweg, 2026. ISBN 978-3-658-52607-8, DOI [10.1007/978-3-658-52608-5](https://doi.org/10.1007/978-3-658-52608-5).
- Gehrke, Winfried; Winzker, Marco: *Digitaltechnik. Grundlagen, VHDL, FPGAs, Mikrocontroller.* 8. Auflage. Berlin, Heidelberg: Springer Vieweg, 2022. ISBN 978-3-662-63953-5, DOI [10.1007/978-3-662-63954-2](https://doi.org/10.1007/978-3-662-63954-2).

Die Literaturangaben je Termin ordnen die Kapitel anhand der Kapiteltitel und Seitenbereiche der Inhaltsverzeichnisse zu. Die genauen Abschnitte sind bei der Ausarbeitung der Termine zu prüfen. Die Seitenangaben bei Fricke gelten für die 11. Auflage; in der 10. Auflage (2023) weichen sie ab dem Kapitel „Digitale Zähler“ um bis zu zwei Seiten ab.

Simulationswerkzeug: Digital von H. Neemann, [github.com/hneemann/Digital](https://github.com/hneemann/Digital), aktuelle Version v0.31 (veröffentlicht am 3. September 2024), benötigt eine Java-Laufzeitumgebung ab Version 8. Laut Projektbeschreibung unterstützt Digital Testfälle zur Prüfung von Schaltungen, einen Editor für Zustandsautomaten, die Synthese von Schaltnetzen und Schaltwerken aus Wahrheits- bzw. Zustandsübergangstabellen sowie den JEDEC-Export für GAL16V8 und GAL22V10. Die Logiksimulation zeigt die logische Funktion; sie belegt kein reales elektrisches oder zeitliches Verhalten.

## Termine im Detail

Die Inhalte und Übungsvorschläge stammen aus der Gliederung. Lernziele, Quizthemen, Einstiegsfragen, Blockaufteilung, Literaturzuordnung und Prüfungsbezug sind ergänzende Planung.

### Kapitel 1: Grundlagen und kombinatorische Logik

#### Termin 1 – Einführung & Zahlensysteme

- **Ablauf:** Einstiegsfrage 10 · Kursorganisation 10 · historischer Rückblick 10 · Theorie 80 · Übungen 55 · Abschluss 15 min (Einstiegsfrage als erste Folie, danach „Was ist Digitaltechnik?“, Organisation und Rückblick, dann Lernweg und Lernziele)
- **Materialien:** [Folien](vorlesungen/01_einfuehrung_zahlensysteme.qmd), [Übungsblatt 1](labs/lab_01_zahlensysteme.qmd), [Quiz zu Termin 1](quizacademy/termin_01.csv) (Einsatz zu Beginn von Termin 2)
- **Voraussetzungen:** Schulmathematik (Potenzen, Logarithmen)
- **Inhalte:** Historischer Überblick (von mechanischen Rechenmaschinen bis zum Mikroprozessor; Dualsystem, Boolesche Algebra, Schaltalgebra, Mooresches Gesetz), Analog vs. Digital, Quantisierung, Abtastung (Nyquist grob), Dual-, Oktal-, Hexadezimalsystem, Umrechnungen
- **Lernziele:** Die Studierenden können
  - analoge und digitale Signale unterscheiden und für eine geforderte Auflösung die benötigte Bitanzahl sowie den maximalen Quantisierungsfehler berechnen;
  - das Abtasttheorem anwenden und die Frequenz bestimmen, als die ein zu hoher Signalanteil erscheint (Aliasing);
  - natürliche Zahlen zwischen Dual-, Oktal-, Dezimal- und Hexadezimalsystem umrechnen.
- **Kursorganisation:** Termin- und Ablaufstruktur, Klausur (120 min, zweiseitige Formelsammlung, kein Taschenrechner), Quiz in QuizAcademy, Installation von Digital bis Termin 6.
- **Einstiegsfrage:** Ein digitales Thermometer zeigt Temperaturen von $-20\,^\circ\mathrm{C}$ bis $+50\,^\circ\mathrm{C}$ in Schritten von $0{,}5\,\mathrm{K}$ an. Wie viele verschiedene Anzeigewerte gibt es, und wie viele Ja/Nein-Speicherstellen braucht es mindestens?
  - Auflösung: $\frac{70\,\mathrm{K}}{0{,}5\,\mathrm{K}} + 1 = 141$ Werte; wegen $2^7 = 128 < 141 \le 256 = 2^8$ sind 8 Bit nötig. Unter der Annahme, dass auf den nächsten Anzeigewert gerundet wird, beträgt der maximale Quantisierungsfehler $\pm 0{,}25\,\mathrm{K}$.
  - Typische Fehlvorstellungen: 140 statt 141 Werte (Intervalle statt Stützstellen gezählt); $\log_2 141 \approx 7{,}14$ auf 7 Bit abgerundet.
- **Theorie mit eingestreuten Übungen:**
  1. Analog und digital mit Kurzcheck, Logikpegel und Bits, Abtastung mit Abtasttheorem und Kurzcheck, Quantisierung (47 min) → Übung A, Übungsblatt 1 Aufgabe 1: Stufen, Bitanzahl und Quantisierungsfehler eines Füllstandssensors (20 min)
  2. Stellenwertsysteme, Umrechnung dual ↔ dezimal (16 min) → Übung B, Aufgabe 2: Divisionsrestverfahren, Horner-Schema, Stellenzahl (15 min)
  3. Oktal und hexadezimal, binäre Vorsätze, Ausblick Nachkommastellen (17 min; Vorsätze und Ausblick bei Zeitmangel kürzen) → Übung C, Aufgabe 3: Gruppieren, Statusregister, hexadezimal ↔ dezimal (20 min)
- **Selbststudium:** Übungsblatt 1, Aufgaben 4–6, etwa 1 h (Zweierpotenzen und Speichergrößen, Abtastung und Aliasing, Fehlersuche in Umrechnungen)
- **Literatur:** Fricke, „Einleitung“ und „Codierung und Zahlensysteme“ (S. 1–14); Gehrke/Winzker, „Einführung“ und „Digitale Codierung von Informationen“ (S. 1–50), zur Quantisierung „Analog-Digital- und Digital-Analog-Umsetzer“ (S. 363–407)
- **Prüfungsbezug:** Umrechnungen und Quantisierung als kurze Rechenteilaufgaben.

#### Termin 2 – Binäre Arithmetik & Codes

- **Ablauf:** Quiz 15 · Einstiegsfrage 8 und Rückblick mit Lernweg 2 · Theorie 65 (Abschnitte 30/20/15) · Übungen 75 · Abschluss 15 min
- **Materialien:** [Folien](vorlesungen/02_arithmetik_codes.qmd), [Übungsblatt 2](labs/lab_02_arithmetik_codes.qmd), [Quiz zu Termin 2](quizacademy/termin_02.csv) (Einsatz zu Beginn von Termin 3)
- **Voraussetzungen:** Termin 1
- **Inhalte:** Vorzeichenbehaftete Zahlen (Zweierkomplement), Addition, Subtraktion; Codes: BCD, ASCII
- **Lernziele:** Die Studierenden können
  - ganze Zahlen mit fester Bitbreite im Zweierkomplement darstellen, addieren und subtrahieren;
  - Übertrag und Überlauf unterscheiden und für vorzeichenlose bzw. vorzeichenbehaftete Interpretation beurteilen;
  - Dezimalziffern in BCD sowie Zeichen in ASCII codieren und decodieren.
- **Wiederholungsquiz (Termin 1):** sechs Fragen in `quizacademy/termin_01.csv`: Bitanzahl mit „+1“, Umrechnung Hexadezimal ↔ Dual, Einordnung einer Signalart, Aliasfrequenz, Leserichtung beim Divisionsrestverfahren, maximaler Quantisierungsfehler.
- **Einstiegsfrage:** Ein vierstelliger mechanischer Kilometerzähler steht auf 0000. Das Fahrzeug fährt 1 km rückwärts; angenommen wird, dass der Zähler dabei rückwärts zählt (didaktische Vereinfachung). Was zeigt der Zähler an? Danach fährt es 3 km vorwärts: Was zeigt er dann, und welche Rechnung steckt dahinter?
  - Auflösung: Anzeige 9999, dann 0002, weil der Zähler modulo $10^4$ rechnet. Deutet man 9999 als $-1$, liefert die gewöhnliche Addition richtige Ergebnisse, $-1 + 3 = 2$ (Zehnerkomplement); im Dualsystem mit 4 Bit entspricht dem 1111 als $-1$ im Zweierkomplement. Auflösung in zwei Schritten: „Zurück zur Einstiegsfrage (1/2)“ in Abschnitt 1, „(2/2)“ am Ende.
  - Typische Fehlvorstellung: Ein Vorzeichenbit vor dem Betrag genüge. Diese Darstellung hat zwei Nullen und erlaubt keine direkte Addition mit demselben Addierwerk.
- **Theorie mit eingestreuten Übungen:**
  1. Feste Wortbreite und Zahlenkreis, Vorzeichen-Betrag-Darstellung, Zweierkomplement mit Wertebereich, Negieren und Vorzeichenerweiterung, Praxisbeispiel Sensorwert, Kurzcheck (30 min; bei Zeitmangel die Abkürzung beim Negieren kürzen und das Praxisbeispiel in die Besprechung von Übung A verlegen; die Regel „vorzeichenlos lesen, dann $2^n$ abziehen“ bleibt für Übung A erhalten) → Übung A, Übungsblatt 2 Aufgabe 1: Darstellen, Lesen, Wertebereiche, Erweitern, 12-Bit-Sensorwert (20 min)
  2. Binäre Addition, Übertrag, Subtraktion als Addition, Überlauf und seine Erkennung, breiter rechnen, vier Fälle von $C$ und $V$ als Zusammenfassung direkt vor dem Kurzcheck (20 min; die Begründung der Überlaufregel, die Randfälle $b = 0$ und $b = -2^{n-1}$ der Subtraktion und die prozessorabhängige Ablage als Borgebit stehen nur als „Vertiefung“ in den Notizen zum Nachlesen) → Übung B, Aufgabe 2: Addieren und Subtrahieren mit Beurteilung von $C$ und $V$, Umkehraufgabe (35 min)
  3. Code-Begriff, BCD und Pseudotetraden, ASCII mit Umrechnungen, Kurzcheck, Ausblick Unicode/UTF-8 (15 min; Ausblick bei Zeitmangel kürzen) → Übung C, Aufgabe 3: BCD codieren und prüfen, ASCII decodieren und umrechnen (20 min)
- **Selbststudium:** Übungsblatt 2, Aufgaben 4–6, etwa 1 h (prüfungsnahes Rechnen mit wechselnden Wortbreiten, Fehlersuche, BCD und ASCII ohne Tabelle)
- **Fachliche Festlegungen:** Wortbreite und Interpretation (vorzeichenlos oder Zweierkomplement) in jeder Aufgabe angeben. $C$ bezeichnet den Übertrag aus der höchsten Stelle, $V$ den Überlauf; Subtraktion als $a + \overline{b} + 1$, Flags aus dieser vollständigen Addition (bei der Subtraktion vorzeichenlos ungültig bei $C = 0$), die prozessorabhängige Ablage als Borgebit wird nur erwähnt. Überlaufregel der Subtraktion mit $a$ und $b$ formulieren, nicht mit $-b$ (Randfall $b = -2^{n-1}$). ASCII nach ANSI X3.4-1986 (heute INCITS 4-1986) bzw. ISO/IEC 646:1991, Referenzversion; UTF-8 nach RFC 3629 nur als Ausblick. Die Normtexte wurden nicht im Volltext eingesehen; Abschnittsangaben stehen noch aus.
- **Literatur:** Fricke, „Codierung und Zahlensysteme“ (S. 3–14), Rechenwerke in „Arithmetische Bausteine“ (S. 139–154); Gehrke/Winzker, „Digitale Codierung von Informationen“ (S. 17–50)
- **Prüfungsbezug:** Zentraler Klausurinhalt laut Gliederung; im Selbststudium Aufgaben mit wechselnden Bitbreiten und ohne Zwischenschritte.

#### Termin 3 – Fehlererkennung & Boolesche Algebra

- **Ablauf:** Quiz 15 · Einstiegsfrage 8 und Rückblick mit Lernweg 2 · Theorie 85 (Abschnitte 25/30/30) · Übungen 55 · Abschluss 15 min
- **Materialien:** [Folien](vorlesungen/03_fehlererkennung_schaltalgebra.qmd), [Übungsblatt 3](labs/lab_03_fehlererkennung_schaltalgebra.qmd), [Quiz zu Termin 3](quizacademy/termin_03.csv) (Einsatz zu Beginn von Termin 4)
- **Voraussetzungen:** Termine 1–2
- **Inhalte:** Gray-Code (wichtig für KV-Diagramme), Exklusiv-Oder, Parität, Hamming-Distanz, Hamming-Code; Axiome der Schaltalgebra, De-Morgan-Regeln
- **Lernziele:** Die Studierenden können
  - einen Gray-Code bilden und seinen Einsatz bei Positionsgebern begründen;
  - Paritätsbits berechnen, mit dem Hamming-Code (7,4) codieren und Einzelfehler korrigieren sowie aus der minimalen Hamming-Distanz eines Codes ableiten, wie viele Bitfehler erkannt bzw. korrigiert werden können;
  - Ausdrücke mit den Axiomen der Schaltalgebra und den De-Morgan-Regeln umformen.
- **Wiederholungsquiz (Termin 2):** sechs Fragen in `quizacademy/termin_02.csv`: Wertebereich im Zweierkomplement, Bitmuster im Zweierkomplement lesen, Gültigkeit einer Subtraktion mit $C = 0$ in beiden Deutungen beurteilen, Vorzeichenerweiterung von 8 auf 16 Bit, gültige BCD-Darstellung, ASCII-Code eines Kleinbuchstabens.
- **Einstiegsfrage:** Ein Drehgeber meldet seine Winkelposition 0 bis 7 über drei Schleifkontakte als Dualzahl. Die Welle dreht langsam von Position 3 (011) nach Position 4 (100). Welche Werte kann die Auswertung während dieses Übergangs lesen? (Die Annahme gleichzeitig schaltender Kontakte wird bewusst nicht vorgegeben.)
  - Auflösung: Alle drei Bits wechseln; je nach Schaltreihenfolge sind kurzzeitig beliebige andere Codewörter lesbar, etwa 111 (Position 7) oder 000. Beim Gray-Code ändert sich zwischen benachbarten Positionen genau ein Bit, sodass keine fremde Position entstehen kann.
  - Typische Fehlvorstellung: Mechanische Kontakte schalten gleichzeitig.
- **Theorie mit eingestreuten Übungen:**
  1. Codescheibe im Dualcode, Auflösung der Einstiegsfrage (1/2), Gray-Code, Spiegeln, Exklusiv-Oder (Anknüpfung an die Überlaufregel aus Termin 2), Umrechnung in beide Richtungen, Anwendungen, Kurzcheck (25 min) → Übung A, Übungsblatt 3 Aufgabe 1: 4-Bit-Gray-Code bilden, Codescheibe ausfüllen, umrechnen (10 min)
  2. Bitfehler, Paritätsbit, Hamming-Distanz, $d_{\min}$ mit Würfelbild, Regeln für Erkennen und Korrigieren, Hamming-Code (7,4) mit Codieren, Syndrom und Grenzen, Kurzcheck (30 min) → Übung B, Aufgabe 2: Hamming-Code codieren und korrigieren, Parität, $d_{\min}$ eines Codes (25 min)
  3. Schalter in Reihe und parallel, Grundverknüpfungen, Schreibweise und Vorrang, Axiome, Dualität, abgeleitete Regeln, Wahrheitstabellen-Nachweis, Vereinfachen, De Morgan mit Anwendung, Kurzcheck (30 min) → Übung C, Aufgabe 3: Nachweis per Tabelle und algebraisch, Vereinfachen, De Morgan (20 min)
- **Selbststudium:** Übungsblatt 3, Aufgaben 4–6, etwa 1 h (prüfungsnah Hamming-Code decodieren, Fehlersuche, Ausdrücke vereinfachen)
- **Fachliche Festlegungen:** Gerade oder ungerade Parität ausdrücklich festlegen. Hamming-Code (7,4): Positionen 1 bis 7 von links, Prüfbits an 1, 2, 4, gerade Parität je Gruppe. Reflektierter Gray-Code, MSB links; Codescheiben mit innerster Spur als MSB. Schaltalgebra-Schreibweise $\overline{a}$, $a \wedge b$, $a \vee b$, ab Termin 3 in allen Materialien (nicht $\cdot$ und $+$, siehe [Fachregeln Digitaltechnik](FACHREGELN.md#digitaltechnik)); Vorrang NICHT vor UND vor ODER; Axiome nach Huntington (1904). Bei mehr als zwei Eingängen Paritätsfunktion und Genau-eins-Funktion unterscheiden ([Fachregeln Digitaltechnik](FACHREGELN.md#digitaltechnik)).
- **Literatur:** Fricke, „Codierung und Zahlensysteme“ (S. 3–14) und „Schaltalgebra“ (S. 15–30); Gehrke/Winzker, „Digitale Codierung von Informationen“ (S. 17–50) und „Kombinatorische Schaltungen“ (S. 85–114)
- **Prüfungsbezug:** Hamming-Distanz, Parität sowie Codieren und Korrigieren mit dem Hamming-Code (7,4) als Kurzaufgaben; De-Morgan-Umformungen als Teil von Entwurfsaufgaben.

#### Termin 4 – Logische Funktionen & Normalformen

- **Ablauf:** Quiz 15 · Einstiegsfrage 8 und Rückblick mit Lernweg 2 · Theorie 70 (Abschnitte 25/25/20) · Übungen 70 · Abschluss 15 min
- **Materialien:** [Folien](vorlesungen/04_funktionen_normalformen.qmd), [Übungsblatt 4](labs/lab_04_funktionen_normalformen.qmd), [Quiz zu Termin 4](quizacademy/termin_04.csv) (Einsatz zu Beginn von Termin 5)
- **Voraussetzungen:** Termin 3 (Schaltalgebra)
- **Inhalte:** Schaltfunktion und Wahrheitstabelle, Gatter (NICHT, UND, ODER, NAND, NOR, XOR, XNOR) mit Schaltzeichen nach IEC 60617, Minterme und Maxterme, DNF, KNF, funktionale Vollständigkeit, NAND und NOR als Universalgatter, Negationskreise verschieben
- **Lernziele:** Die Studierenden können
  - aus einer verbalen Spezifikation eine Wahrheitstabelle aufstellen und daraus DNF und KNF ableiten;
  - Gatterschaltungen mit Schaltzeichen nach IEC 60617 lesen und zeichnen;
  - eine gegebene Schaltung ausschließlich mit NAND- bzw. NOR-Gattern realisieren.
- **Wiederholungsquiz (Termin 3):** sechs Fragen in `quizacademy/termin_03.csv`: nächstes Codewort im Gray-Code, Erkennen und Korrigieren bei gegebener Hamming-Distanz, De-Morgan-Umformung eines zusammengesetzten Ausdrucks, Paritätsbit bei ungerader Parität, Fehlerposition aus dem Syndrom, Begründung für den Gray-Code bei Drehgebern.
- **Einstiegsfrage:** Eine Treppenhauslampe lässt sich unten und oben schalten; jeder der beiden Schalter hat zwei Stellungen. Beschreiben Sie vollständig, wann die Lampe leuchtet.
  - Auflösung (am Ende von Abschnitt 1 und im Abschluss): Mit der Festlegung „oben = 1, unten = 0, beide unten = Lampe aus“ leuchtet die Lampe genau dann, wenn die Schalter verschieden stehen: $y = a \oplus b$; bei umgekehrter Verdrahtung die Äquivalenz $\overline{a \oplus b}$. Die Beschreibung über die Stellungen ist vollständig, ohne die Bedienreihenfolge zu kennen. Aufbau mit einem XOR-Gatter oder vier NAND-Gattern.
  - Typische Fehlvorstellungen: Beschreibung über Vorgänge („wenn man umschaltet“) statt über die aktuellen Eingangszustände; „die Lampe leuchtet, wenn ein Schalter an ist“ (ODER, versagt bei 11). Das bereitet die spätere Unterscheidung von Schaltnetz und Schaltwerk vor.
- **Theorie mit eingestreuten Übungen:**
  1. Schaltfunktion und Zeilennummern, Anzahl der Schaltfunktionen, Grundgatter und erweiterte Gatter mit Schaltzeichen, dominierender Wert, Gatter mit mehr als zwei Eingängen, Ausdruck ↔ Schaltung ↔ Tabelle, Text → Tabelle, Auflösung der Einstiegsfrage (1/2), Kurzcheck (25 min) → Übung A, Übungsblatt 4 Aufgabe 1: Wahrheitstabellen aus Textaufgaben und aus einem Gatternetz (25 min)
  2. Mehrheitsentscheid, Minterme, DNF, Perspektivwechsel „Wann wird abgelehnt?“ mit rettender Abweichung, Maxterme, KNF, jeweils als zweistufige Schaltung, Wahl zwischen DNF und KNF, Normalformen sind nicht minimal, Entwurfsablauf, Kurzcheck (25 min) → Übung B, Aufgabe 2: DNF und KNF aufstellen, KNF vereinfachen, von der KNF zur Tabelle (20 min)
  3. Funktionale Vollständigkeit (Monotonie-Argument), Universalgatter, NICHT/UND/ODER aus NAND, Negationskreise verschieben, DNF → NAND-NAND und KNF → NOR-NOR mit Voraussetzung, Selbstdualität, XOR aus vier NAND, Kurzcheck (20 min; bei Zeitmangel NOR-NOR nur zeigen und Übung C c) überlassen, Nachweis der XOR-Schaltung nur an zwei Zeilen) → Übung C, Aufgabe 3: Grundgatter aus NOR, Tresorsteuerung auf NAND- und NOR-Logik umbauen und über alle Belegungen prüfen (25 min)
- **Selbststudium:** Übungsblatt 4, Aufgaben 4–6, etwa 1 h (prüfungsnah Warnleuchte vom Text zur NAND-Schaltung, Fehlersuche, XNOR aus vier NOR und Treppenhaus mit drei Schaltern)
- **Fachliche Festlegungen:** Zeilennummer = Belegung als Dualzahl, erste Variable als MSB; Spaltenreihenfolge stets angeben. Minterm $m_i$ und Maxterm $M_i$ gehören zu Zeile $i$; DNF bezeichnet im Kurs stets die ODER-Verknüpfung der Minterme (kanonische DNF), KNF die UND-Verknüpfung der Maxterme; allgemeine ODER-Verknüpfungen von UND-Termen heißen disjunktive Form, entsprechend konjunktive Form. Keine Kurzschreibweisen $\sum m$ und $\prod M$. Schaltzeichen ausschließlich in Rechteckform nach IEC 60617; XOR-Gatter (=1) nur mit zwei Eingängen, Parität mehrerer Bits als Kette ([Fachregeln Digitaltechnik](FACHREGELN.md#digitaltechnik)). Gatter als ideale Logik ohne Verzögerung. Alle Tabellen, Normalformen und Schaltungen sind mit `code/pruefung/termin04_rechenpruefung.py`, die abgebildeten Schaltungen zusätzlich mit `code/abbildungen/termin04_gatter.py` über sämtliche Belegungen geprüft.
- **Literatur:** Fricke, „Schaltalgebra“ (S. 15–30) und „Schaltnetze“ (S. 53–70); Gehrke/Winzker, „Kombinatorische Schaltungen“ (S. 85–114)
- **Prüfungsbezug:** Text → Wahrheitstabelle als erster Schritt jeder Entwurfsaufgabe; Normalformen und Umbau auf NAND- bzw. NOR-Logik als Teil von Entwurfsaufgaben.

#### Termin 5 – Systematische Vereinfachung

- **Ablauf:** Quiz 15 · Einstiegsfrage 8 und Rückblick mit Lernweg 2 · Theorie 55 (Abschnitte 20/20/15) · Übungen 85 · Abschluss 15 min
- **Materialien:** [Folien](vorlesungen/05_systematische_vereinfachung.qmd), [Übungsblatt 5](labs/lab_05_systematische_vereinfachung.qmd), [Quiz zu Termin 5](quizacademy/termin_05.csv) (Einsatz zu Beginn von Termin 6)
- **Voraussetzungen:** Termine 3 (Gray-Code, Schaltalgebra) und 4 (Wahrheitstabelle, Minterme, Maxterme)
- **Inhalte:** KV-Diagramme (Karnaugh-Veitch) für zwei bis vier Variablen, Blöcke und ihre Terme, Implikant, Primimplikant, Kernprimimplikant, Kostenmaß und minimale disjunktive bzw. konjunktive Form, Don't-Cares, Bündelminimierung
- **Lernziele:** Die Studierenden können
  - Schaltfunktionen bis vier Variablen mit dem KV-Diagramm minimieren und als minimale disjunktive bzw. konjunktive Form angeben;
  - Don't-Cares begründet nutzen;
  - bei Funktionen mit mehreren Ausgängen gemeinsame Terme erkennen (Bündelminimierung).
- **Wiederholungsquiz (Termin 4):** sechs Fragen in `quizacademy/termin_04.csv`: DNF zu einer Wahrheitstabelle auswählen, Mindestzahl von NAND-Gattern für $a \vee \overline{b}$, Nullstellen eines Gatternetzes aus NOR und NAND, Maxterm einer Zeile, Begründung für die Unvollständigkeit von UND und ODER, Anzahl der Terme in DNF und KNF.
- **Einstiegsfrage:** Die Alarmanlage eines Lagers wertet drei Sensoren aus: Tür offen ($a$), Fenster offen ($b$), Bewegung erkannt ($c$). Aus der Wahrheitstabelle entstand die DNF $y_1 = (\overline{a} \wedge \overline{b} \wedge c) \vee (\overline{a} \wedge b \wedge c) \vee (a \wedge \overline{b} \wedge c) \vee (a \wedge b \wedge c)$; ein Kollege meint, $y_2 = c$ genüge. Beschreiben beide dieselbe Funktion? Wie fänden Sie bei vier Variablen und zehn Einsen sicher die kürzeste Form?
  - Auflösung (1/2, am Ende von Abschnitt 1): Die vier Minterme bilden im KV-Diagramm einen Viererblock, in dem nur $c$ konstant 1 ist; also $y_1 = c$. Gegenprobe durch Ausklammern von $c$.
  - Auflösung (2/2, im Abschluss): Die längere Form ist nicht genauer, $a$ und $b$ beeinflussen den Alarm nicht. Sicher findet man die kürzeste Form mit dem Vorgehen in fünf Schritten (alle Primimplikanten, Kernprimimplikanten zuerst); für mehr als vier Variablen gibt es rechnergestützte Verfahren wie Quine–McCluskey, das auch Digital verwendet.
  - Typische Fehlvorstellungen: Die längere Form sei „genauer“ oder „sicherer“; ein Ausdruck, in dem eine Variable vorkommt, hänge auch tatsächlich von ihr ab.
- **Theorie mit eingestreuten Übungen:**
  1. Nachbarschaft und Zusammenfassen ($x \wedge y \vee x \wedge \overline{y} = x$), KV-Diagramm für zwei und drei Variablen mit Gray-Code an der Kante, Blöcke bilden und ablesen, Mehrheitsentscheid, Viererblöcke und Rand, Auflösung der Einstiegsfrage (1/2), unzulässige Blöcke, Kurzcheck (20 min) → Übung A, Übungsblatt 5 Aufgabe 1: KV-Diagramme mit drei Variablen aus Tabelle und Ausdruck, Flurlampe aus Übungsblatt 4 (18 + 7 min)
  2. KV-Diagramm für vier Variablen, Blöcke über Ränder und Ecken, Kostenmaß, Implikant, Primimplikant, Kernprimimplikant, Vorgehen in fünf Schritten mit durchgehendem Beispiel, „der größte Block ist nicht immer nötig“, minimale konjunktive Form aus Blöcken aus Nullen, Kurzcheck (20 min) → Übung B, Aufgabe 2: Funktion mit zehn Einsen disjunktiv und konjunktiv minimieren, Probe (22 + 8 min)
  3. Don't-Cares mit Begründung, Beispiel Aufrunden ab BCD-Ziffer 5, Werte der fertigen Schaltung für die Don't-Cares, Bündelminimierung an einer Abstimmungsanzeige (einzeln vs. gemeinsam, Schaltung), Vorgehen, Kurzcheck (15 min; bei Zeitmangel die Schaltungsfolie nur zeigen) → Übung C, Aufgabe 3: Würfelanzeige mit Don't-Cares, Bündel mit gemeinsamem Term (22 + 8 min)
- **Selbststudium:** Übungsblatt 5, Aufgaben 4–6, etwa 1 h (prüfungsnah Monate mit 31 Tagen vom Text zur minimalen Form, Fehlersuche in KV-Diagrammen, Funktion ohne Kernprimimplikanten und Füllstandssteuerung mit Beurteilung des Fehlerfalls)
- **Fachliche Festlegungen:** KV-Diagramm mit den ersten Variablen in den Zeilen und den letzten in den Spalten, beide in der Reihenfolge 00, 01, 11, 10; Feldnummer = Zeilennummer der Wahrheitstabelle, im Diagramm klein eingetragen. Kostenmaß für eine einzelne Funktion: zuerst Anzahl der Terme, dann Gesamtzahl der Variablen; für Bündel: zuerst Anzahl der Gatter (UND-Gatter mit mindestens zwei Eingängen und ODER-Gatter), dann Anzahl der Gattereingänge, Negationen werden nicht gezählt, nur zweistufige Realisierungen. Don't-Cares (X) nur mit Begründung aus der Anwendung; zu jeder Lösung wird angegeben, welchen Wert die fertige Schaltung für jedes X liefert. Schreibweise wie ab Termin 3 ($\overline{a}$, $\wedge$, $\vee$), keine Kurzschreibweisen $\sum m$ und $\prod M$. Alle Minimierungen, Kostenangaben und Eindeutigkeitsaussagen in Folien, Übungsblatt und Quiz sind mit `code/pruefung/termin05_rechenpruefung.py` durch vollständige Suche geprüft; die KV-Diagramme erzeugt und prüft `code/abbildungen/termin05_kv.py` (Blöcke zulässig, abgebildete Formen minimal), die Bündelschaltung wird über alle Belegungen simuliert.
- **Literatur:** Fricke, „Schaltalgebra“ (S. 15–30) und „Schaltnetze“ (S. 53–70); Gehrke/Winzker, „Kombinatorische Schaltungen“ (S. 85–114)
- **Prüfungsbezug:** Zentraler Klausurinhalt laut Gliederung: Minimierung mit dem KV-Diagramm bis vier Variablen einschließlich Don't-Cares als Teil jeder Entwurfsaufgabe; Bündelminimierung bei zwei Ausgängen.

#### Termin 6 – Kombinatorische Schaltungskomponenten I

- **Ablauf:** Quiz 15 · Einstiegsfrage 8 und Rückblick mit Lernweg 2 · Theorie 65 (Abschnitte 20/20/25) · Übungen 75 · Abschluss 15 min
- **Materialien:** [Folien](vorlesungen/06_kombinatorische_komponenten_1.qmd), [Übungsblatt 6](labs/lab_06_kombinatorische_komponenten_1.qmd), [Quiz zu Termin 6](quizacademy/termin_06.csv) (Einsatz zu Beginn von Termin 7)
- **Voraussetzungen:** Termine 2 (Addition, Subtraktion als $a + \overline{b} + 1$, $C$ und $V$), 4 (Gatter, XOR) und 5 (KV-Diagramm); Digital installiert
- **Inhalte:** Halbaddierer, Volladdierer (aus Wahrheitstabelle und aus zwei Halbaddierern), Ripple-Carry-Addierer, Addier- und Subtrahierwerk mit XOR und Steuerleitung $M$, Gatterlaufzeit im Stufenmodell und Laufzeit des Ripple-Carry-Addierers, Komparatoren (1 Bit, Gleichheit, größer/kleiner, Kaskadierung, Vergleich durch Subtraktion), Einstieg in Digital mit Testfällen
- **Lernziele:** Die Studierenden können
  - Halb- und Volladdierer aus Wahrheitstabellen herleiten und zu einem n-Bit-Ripple-Carry-Addierer verschalten;
  - begründen, warum die Laufzeit eines Ripple-Carry-Addierers mit der Bitbreite wächst;
  - einen Komparator für kleine Bitbreiten analysieren bzw. entwerfen.
- **Wiederholungsquiz (Termin 5):** sechs Fragen in `quizacademy/termin_05.csv`: zulässiger Block im KV-Diagramm für vier Variablen, Term eines Blocks ablesen, minimale Form mit Don't-Cares (BCD-Ziffern 4 bis 7), überflüssigen Primimplikanten erkennen, ODER-Term eines Blocks aus Nullen, Gatterzahl einer Bündellösung mit gemeinsamem Term.
- **Einstiegsfrage:** Addieren Sie schriftlich 0110 + 0111. Welche Information muss von Stelle zu Stelle weitergegeben werden, und was folgt daraus für die Rechendauer bei 64 Bit?
  - Auflösung (1/2, am Ende von Abschnitt 1): Ergebnis 1101 ($6 + 7 = 13$); weitergegeben wird nur der Übertrag, ein Bit je Stelle. Gezeigt an vier Volladdierern mit den Werten der Einstiegsaufgabe.
  - Auflösung (2/2, im Abschluss): Jede Stufe wartet auf den Übertrag ihrer Nachbarin. Im Stufenmodell steht $c_n$ spätestens nach $(2n + 1)\,t_\mathrm{G}$ fest, bei 4 Bit nach $9\,t_\mathrm{G}$, bei 64 Bit nach $129\,t_\mathrm{G}$; die Rechendauer wächst linear mit der Bitbreite. Im Beispiel steht das Ergebnis schon nach $3\,t_\mathrm{G}$ fest, übernommen werden darf es trotzdem erst nach dem ungünstigsten Fall.
  - Typische Fehlvorstellung: Alle Stellen sind gleichzeitig fertig, weil die Volladdierer parallel nebeneinander liegen.
- **Theorie mit eingestreuten Übungen:**
  1. Zwei Bits addieren, Halbaddierer, warum er nicht reicht, Volladdierer als Zahlengleichung, Volladdierer aus zwei Halbaddierern mit Begründung für das ODER-Gatter, Auflösung der Einstiegsfrage (1/2), Kurzcheck (20 min) → Übung A, Übungsblatt 6 Aufgabe 1: Volladdierer aus der Wahrheitstabelle, KV-Diagramme, Gleichheit und Gatterzahl beider Realisierungen (14 + 6 min)
  2. Ripple-Carry-Addierer, Addier- und Subtrahierwerk mit $V = c_n \oplus c_{n-1}$, Stufenmodell mit Laufzeiten im Volladdierer, Zeitverlauf einer Addition (WaveDrom), ungünstigster Fall $(2n + 1)\,t_\mathrm{G}$, Vertiefung Carry-Lookahead (nicht prüfungsrelevant, bei Zeitmangel überspringen), Kurzcheck (20 min) → Übung B, Aufgabe 2: Vorführung von Digital, Halbaddierer, Volladdierer als Teilschaltung und 4-Bit-Addierer mit Testfällen über alle 512 Belegungen (5 + 23 + 7 min)
  3. Ausgänge $G$, $E$, $L$, 1-Bit-Komparator, Gleichheit von $n$ Bit (Warnung vor der XOR-Kette als Paritätsprüfung), „die erste ungleiche Stelle entscheidet“, Kaskadierung mit Kaskadeneingängen, Vergleich durch Subtraktion, Kurzcheck (25 min) → Übung C, Aufgabe 3: 2-Bit-Komparator mit KV-Diagramm und strukturiert (15 + 5 min)
- **Selbststudium:** Übungsblatt 6, Aufgaben 4–6, etwa 1 h (prüfungsnah Addier- und Subtrahierwerk von Hand mit $C$ und $V$ und Aufbau in Digital, Laufzeit eines 8-Bit-Addierers für zwei Volladdierer-Varianten, Zeitverlauf einer Addition und Laufzeit des Addier- und Subtrahierwerks, Komparatoren für 12 Bit, mit konstantem Operanden und über die Flags)
- **Fachliche Festlegungen:** Volladdierer mit $a$, $b$, $c_\mathrm{in}$ und $s$, $c_\mathrm{out}$, beschrieben durch $a + b + c_\mathrm{in} = 2\,c_\mathrm{out} + s$ (Pluszeichen nur für die Addition von Zahlen); im Ripple-Carry-Addierer Stufe $i$ mit $a_i$, $b_i$, $c_i$ und $s_i$, $c_{i+1}$, $C = c_n$, $V = c_n \oplus c_{n-1}$. Stufenmodell: Jedes Gatter einschließlich XOR hat dieselbe Gatterlaufzeit $t_\mathrm{G}$, Leitungen keine; der Volladdierer besteht, wenn nichts anderes angegeben ist, aus zwei Halbaddierern und einem ODER-Gatter ($c_\mathrm{in} \to c_\mathrm{out}$: $2\,t_\mathrm{G}$, $a, b \to c_\mathrm{out}$: $3\,t_\mathrm{G}$). $s = a \oplus b \oplus c_\mathrm{in}$ ist die Paritätsfunktion als Kette zweieingängiger XOR-Gatter. Komparatoren nur für vorzeichenlose Zahlen mit den Ausgängen $G$, $E$, $L$; in der Kaskade kennzeichnen die Indizes H und N den höher- bzw. niederwertigen Block (kein Index L, um Verwechslungen mit dem Ausgang $L$ zu vermeiden). Alle Tabellen, minimalen Formen, Gatterzahlen, Flags und Laufzeiten sind mit `code/pruefung/termin06_rechenpruefung.py` geprüft; die Laufzeiten durch eine Simulation im Stufenmodell über alle Eingangswechsel, die auch das WaveDrom-Diagramm der Folien mit dem simulierten Zeitverlauf vergleicht. Die Schaltungen erzeugt und prüft `code/abbildungen/termin06_addierer.py` (vollständige Simulation über alle Belegungen). Die Digital-Testfälle des Übungsblatts wurden mit der Kommandozeile von Digital 0.31 ausgeführt (`code/pruefung/termin06_digital_tests.py`, benötigt eine lokale Digital-Installation).
- **Literatur:** Fricke, „Arithmetische Bausteine“ (S. 139–154); Gehrke/Winzker, „Schaltungsstrukturen“ (S. 171–200); Digital-Dokumentation v0.31 (`docu/Documentation_de.pdf`), Abschnitte zu Teilschaltungen, Testfällen und „Gatterlaufzeiten“
- **Prüfungsbezug:** Herleitung des Volladdierers als Entwurfsaufgabe; Rechnen mit dem Addier- und Subtrahierwerk mit $C$ und $V$; Laufzeitabschätzung im Stufenmodell (Annahme, keine Klausurbeispiele vorhanden).

#### Termin 7 – Kombinatorische Schaltungskomponenten II

- **Ablauf:** Quiz 15 · Einstiegsfrage 10 · Theorie 70 (Abschnitte 25/23/22) · Übungen 70 · Abschluss 15 min
- **Materialien:** [Folien](vorlesungen/07_kombinatorische_komponenten_2.qmd), [Übungsblatt 7](labs/lab_07_kombinatorische_komponenten_2.qmd), [Quiz zu Termin 7](quizacademy/termin_07.csv) (Einsatz zu Beginn von Termin 8)
- **Voraussetzungen:** Termine 2 (BCD, Pseudotetraden), 4 (Minterme, DNF, Monotonie) und 5 (KV-Diagramm mit Don't-Cares); Digital für das Selbststudium
- **Inhalte:** Multiplexer (2-zu-1 aus Gattern, 4-zu-1, Multiplexerbaum), Demultiplexer, Multiplexer als Funktionsgenerator (Konstanten bzw. Restvariable an den Dateneingängen), Vertiefung Lookup-Tabelle; Decoder (Ausgänge = Minterme, Freigabeeingang, low-aktive Ausgänge, Decoder als Demultiplexer, Decoder mit ODER), Encoder und Prioritätsencoder mit Gültig-Ausgang; 7-Segment-Anzeige, BCD-zu-7-Segment-Decoder, Segmentfunktionen mit Pseudotetraden als Don't-Cares und ihre Folgen
- **Lernziele:** Die Studierenden können
  - die Funktion von Multiplexer, Demultiplexer, Decoder und Encoder anhand von Wahrheitstabelle und Schaltung erklären;
  - eine gegebene Schaltfunktion mit einem Multiplexer realisieren;
  - die Ansteuerfunktion eines Segments einer 7-Segment-Anzeige mit Don't-Cares entwerfen.
- **Wiederholungsquiz (Termin 6):** sechs Fragen in `quizacademy/termin_06.csv`: Eingangsbelegung eines Volladdierers mit $s = c_\mathrm{out} = 1$, Abhängigkeit der Ripple-Laufzeit von der Bitbreite, Ergebnis zweier kaskadierter Komparatoren, Schaltung für den Gleichheitstest, Herkunft der „+1“ bei der Subtraktion, Bedeutung von $C = 1$ nach $A + \overline{B} + 1$.
- **Einstiegsfrage:** Eine Aufzuganzeige zeigt die Stockwerke 0–9 auf einer 7-Segment-Anzeige. Wie viele Eingangsleitungen braucht die Ansteuerung mindestens, und nach welcher Regel leuchtet das Segment unten links?
  - Auflösung (1/2, am Ende von Abschnitt 2): Mindestens 4 Leitungen, weil 3 Bit nur 8 Zustände unterscheiden (BCD); 10 Leitungen (1-aus-10) und 7 Leitungen (je Segment) funktionieren ebenfalls, brauchen aber mehr Leitungen. Die Umsetzung leisten Encoder und Decoder bzw. ein Code-Umsetzer an der Anzeige.
  - Auflösung (2/2, in Abschnitt 3): Segment e leuchtet bei den Ziffern 0, 2, 6 und 8; mit den Pseudotetraden 1010–1111 als Don't-Cares (Bezug zu Termin 5) ist $e = (\overline{x_2} \wedge \overline{x_0}) \vee (x_1 \wedge \overline{x_0}) = \overline{x_0} \wedge (\overline{x_2} \vee x_1)$: gerade Ziffer außer 4.
  - Typische Fehlvorstellung: Je Ziffer sei eine eigene Leitung nötig. Diese 1-aus-10-Codierung ist möglich, aber aufwendiger; die Umsetzung zwischen beiden Codes leisten Encoder und Decoder.
- **Theorie mit eingestreuten Übungen:**
  1. Auswahl statt verbundener Ausgänge, 2-zu-1-Multiplexer aus Gattern, 4-zu-1-Multiplexer mit Minterm-Gleichung, Multiplexerbaum, Demultiplexer, Kurzcheck, Multiplexer als Funktionsgenerator am Mehrheitsentscheid (8-zu-1 und 4-zu-1), Vertiefung Lookup-Tabelle (nicht prüfungsrelevant, bei Zeitmangel überspringen) (25 min) → Übung A, Übungsblatt 7 Aufgabe 1: Funktion mit 8-zu-1- und 4-zu-1-Multiplexer realisieren, Zuordnung der Steuereingänge ohne Inverter begründen (18 + 7 min)
  2. 1-aus-$n$-Code, 2-zu-4-Decoder als Tabelle und Schaltung, Freigabeeingang und low-aktive Ausgänge, Decoder als Demultiplexer, Decoder mit ODER, Encoder, Prioritätsencoder, Auflösung der Einstiegsfrage (1/2), Kurzcheck (23 min) → Übung B, Aufgabe 2: 2-zu-4-Decoder mit Freigabeeingang, Umbau auf low-aktive Freigabe und Ausgänge, Betrieb als Demultiplexer (14 + 6 min)
  3. Segmente und Kursfestlegung, Segmenttabelle, BCD-zu-7-Segment-Decoder, Segment e im KV-Diagramm, Auflösung der Einstiegsfrage (2/2), Verhalten bei Pseudotetraden, Kurzcheck (22 min) → Übung C, Aufgabe 3: Segment f mit und ohne Don't-Cares minimieren, Werte für die Pseudotetraden (18 + 7 min)
- **Selbststudium:** Übungsblatt 7, Aufgaben 4–6, etwa 1 h (prüfungsnah Segment a mit 8-zu-1- und 4-zu-1-Multiplexer, 3-zu-8-Decoder aus zwei 2-zu-4-Decodern und Gleichungen des Prioritätsencoders, Aufbau in Digital mit Testfällen)
- **Fachliche Festlegungen:** Multiplexer mit Dateneingängen $d_i$ und Steuereingängen $s_{n-1} \dots s_0$, als Dualzahl gelesen; bei Variablen an den Steuereingängen kommt die zuerst genannte an den höchsten Stellenwert. Blockschaltzeichen vereinfacht mit Kennzeichen MUX bzw. DEMUX oder der Aufschrift Decoder und Stellenwerten an den Steuereingängen; die Abhängigkeitsnotation nach IEC 60617 (G) wird nur in den Notizen erläutert. Decoder mit Eingängen $x_{n-1} \dots x_0$, Ausgängen $y_i$ und Freigabeeingang $\mathit{EN}$, high-aktiv, wenn nichts anderes angegeben ist; low-aktive Signale mit Überstrich. In Eingangsspalten bedeutet „–“ einen beliebigen Wert, X bleibt nicht festgelegten Ausgangswerten vorbehalten. Prioritätsencoder: höchste Nummer gewinnt, Gültig-Ausgang $g$. 7-Segment-Anzeige mit Segmenten a–g wie in der Bibliothek von Digital, BCD-Eingänge $x_3 \dots x_0$ ($x_3$ = MSB), Segment leuchtet bei 1; Kursfestlegung: 6 mit a, 7 ohne f, 9 mit d. Pseudotetraden sind Don't-Cares, weil die Quelle nur BCD-Ziffern liefert; zu jeder minimierten Segmentfunktion werden die Werte für 1010–1111 angegeben. Alle Tabellen, Dateneingänge, minimalen Formen, Kosten, Gleichungen, Testfälle und Quizantworten sind mit `code/pruefung/termin07_rechenpruefung.py` durch vollständige Suche geprüft; die Abbildungen erzeugt und prüft `code/abbildungen/termin07_komponenten.py` (Gatterschaltungen über alle Belegungen, Blockschaltbilder als Netzliste, KV-Diagramme mit Kostenvergleich). Die Digital-Testfälle des Übungsblatts wurden mit der Kommandozeile von Digital 0.31 an den Musterlösungen ausgeführt, mit Gegenproben (`code/pruefung/termin07_digital_tests.py`, benötigt eine lokale Digital-Installation).
- **Begriffe:** Fricke fasst Decoder und Encoder unter „Code-Umsetzer“ zusammen; diese Zuordnung wird bei der Einführung genannt. In Digital heißen die Bauteile Dekoder, Prioritätsencoder und Siebensegmentanzeige.
- **Literatur:** Fricke, „Multiplexer und Code-Umsetzer“ (S. 111–120); Gehrke/Winzker, „Schaltungsstrukturen“ (S. 171–200); Digital-Dokumentation v0.31 (`docu/Documentation_de.pdf`), Abschnitte 3.4 „Siebensegmentanzeige“, 6.5 „Splitter/Merger“ und 7 „Multiplexer“ sowie Anhang E „Bibliothek“ (Bausteine 7442, 7447, 7448, 74138)
- **Prüfungsbezug:** Realisierung einer Funktion mit Multiplexer als Klausuraufgabe; Entwurf einer Segmentfunktion mit Don't-Cares als Entwurfsaufgabe (Annahme, keine Klausurbeispiele vorhanden).

### Kapitel 2: Sequenzielle Logik (Schaltwerke)

#### Termin 8 – Speicherelemente (Flip-Flops I)

- **Ablauf:** Quiz 15 · Einstiegsfrage 10 · Theorie 80 (Abschnitte 35/30/15) · Übungen 60 · Abschluss 15 min
- **Materialien:** [Folien](vorlesungen/08_speicherelemente.qmd), [Übungsblatt 8](labs/lab_08_speicherelemente.qmd), [Quiz zu Termin 8](quizacademy/termin_08.csv) (Einsatz zu Beginn von Termin 9)
- **Voraussetzungen:** Termine 4 (NAND, NOR, dominierender Wert, De Morgan), 5 (KV-Diagramm) und 6 (Stufenmodell, Zeitverlauf); Termin 7 (low-aktive Signale); Digital für das Selbststudium
- **Inhalte:** Schaltnetz und Schaltwerk; Rückkopplung am Inverter (Schwingen) und am Inverterring (bistabil); RS-Latch aus NOR-Gattern, Funktionstabelle, Folgezustand $Q^+$ und Gleichung nach Aufschneiden der Rückführung; Setzen im Stufenmodell und Mindestimpulsdauer; kritische Eingangskombination (gleichzeitiges und nacheinander erfolgendes Verlassen); RS-Latch aus NAND-Gattern mit low-aktiven Eingängen; Takt (Periodendauer, Frequenz, Flanken, Tastverhältnis); getaktetes RS-Latch, D-Latch und Transparenz; Taktproblem in Ketten zustandsgesteuerter Elemente; D-Flip-Flop über sein Verhalten und Schaltzeichen mit dynamischem Eingang; Kontaktprellen und Entprellen mit Wechseltaster und RS-Latch; Speicherelemente in Digital
- **Lernziele:** Die Studierenden können
  - das Speicherverhalten eines RS-Latches aus NOR- bzw. NAND-Gattern in einem Zeitablaufdiagramm herleiten, einschließlich der kritischen Eingangskombination;
  - zustandsgesteuerte Latches und flankengesteuerte Flip-Flops unterscheiden und das Taktproblem erklären;
  - die Wirkung eines prellenden Tasters auf ein Speicherelement analysieren.
- **Wiederholungsquiz (Termin 7):** sechs Fragen in `quizacademy/termin_07.csv`: Funktion eines Multiplexers mit $c$ und $\overline{c}$ an den Dateneingängen, Belegung eines Dateneingangs für eine Funktion, aktiver Ausgang eines Decoders mit low-aktiven Ausgängen, Ausgänge eines Demultiplexers, mögliche Eingangsbelegung zu einem Ergebnis des Prioritätsencoders, Begründung der Don't-Cares beim 7-Segment-Decoder.
- **Einstiegsfrage:** Ein Taster soll eine Lampe einschalten, ein zweiter sie ausschalten. Nach dem Loslassen beider Taster soll die Lampe ihren Zustand behalten. Lässt sich das als Schaltnetz aus UND-, ODER- und NICHT-Gattern bauen, dessen Ausgang nur von den aktuellen Tasterstellungen abhängt?
  - Auflösung (am Ende des RS-Latches aus NOR-Gattern in Abschnitt 1): Nein. Bei losgelassenen Tastern sind die Eingänge gleich, der Ausgang soll aber je nach Vorgeschichte 0 oder 1 sein. Ein Schaltnetz hängt nur von den aktuellen Eingängen ab; erst die Rückkopplung ermöglicht Speicher und damit ein Schaltwerk. Lösung: RS-Latch mit EIN an $S$, AUS an $R$; das gleichzeitige Drücken beider Taster leitet zur kritischen Eingangskombination über.
  - Typische Fehlvorstellung: Mit genügend Gattern lasse sich jede Funktion als Schaltnetz bauen.
- **Theorie mit eingestreuten Übungen:**
  1. Schaltnetz und Schaltwerk, Inverter mit Rückführung, Inverterring, NOR-Latch, Funktionstabelle, Gleichung des Folgezustands, Setzen im Stufenmodell (WaveDrom), Zeitablaufdiagramm, Auflösung der Einstiegsfrage, kritische Eingangskombination mit gleichzeitigem Verlassen im Stufenmodell, Kurzcheck, NAND-Latch mit Funktionstabelle (35 min) → Übung A, Übungsblatt 8 Aufgabe 1: Zeitablaufdiagramm eines NAND-RS-Latches mit zweimal kritischer Kombination, nacheinander und gleichzeitig verlassen (18 + 7 min)
  2. Warum ein Takt, Takt, getaktetes RS-Latch, D-Latch, Taktproblem an zwei D-Latches in Kette, D-Flip-Flop mit Schaltzeichen, Vergleich Latch und Flip-Flop, Kette aus Flip-Flops, Kurzcheck (30 min) → Übung B, Aufgabe 2: getaktetes RS-Latch einschließlich fallender Taktflanke bei $S = R = 1$, D-Latch und D-Flip-Flop an denselben Signalen mit Vergleich der gehaltenen Werte (14 + 6 min; knapp bemessen, bei Bedarf Teil c) ins Selbststudium verschieben)
  3. Kontaktprellen, Entprellen mit Wechseltaster und NOR-Latch, Zeitablaufdiagramm (15 min) → Übung C, Aufgabe 3: dieselbe Entprellung mit NAND-Latch und Pull-up-Widerständen, Zählen von Flanken (10 + 5 min)
  4. Im Abschluss vor der Zusammenfassung: Speicherelemente in Digital (Bauteilnamen, Testfälle mit festgelegtem Anfangszustand), Überleitung zum Selbststudium
- **Selbststudium:** Übungsblatt 8, Aufgaben 4–6, etwa 1 h (prüfungsnah Lampensteuerung mit Vorrang für AUS und Vergleich mit der direkten Ansteuerung, ca. 20 min; Analyse einer unbekannten Schaltung mit Rückführung einschließlich Wettlauf im Stufenmodell, ca. 20 min; NOR-Latch und D-Latch in Digital mit Testfällen und Prüfung einer Dokumentationsangabe, ca. 20 min)
- **Fachliche Festlegungen:** Anfangszustand, aktive Pegel der Eingänge und Darstellung vor bzw. nach einer Flanke angeben ([Fachregeln Digitaltechnik](FACHREGELN.md#digitaltechnik)). Zeitablaufdiagramme in den Materialien mit WaveDrom. Speicherelemente heißen Latch, wenn sie auf Pegel reagieren (ungetaktetes RS-Latch, getaktetes RS-Latch, D-Latch), und Flip-Flop, wenn sie flankengesteuert sind; Digital nennt alle „FlipFlop“. NOR-Latch mit $S$, $R$, NAND-Latch mit $\overline{S}$, $\overline{R}$, Ausgänge $Q$, $\overline{Q}$; Folgezustand $Q^+$ mit $Q^+ = \overline{R} \wedge (S \vee Q)$ (NOR) bzw. $S \vee (\overline{R} \wedge Q)$ (NAND, aktiv-high gedacht). „Kritische Eingangskombination“ statt „verboten“: Bei gleichzeitigem Inaktivwerden beider Eingänge ist der Folgezustand unbestimmt (im Diagramm schraffiert), bei nacheinander erfolgendem entscheidet der zuletzt aktive Eingang. Ideale Diagramme vernachlässigen Gatterlaufzeiten; Stufenmodell wie in Termin 6, wo ausdrücklich angegeben. Getaktete Latches bei $C = 1$ aktiv; D-Flip-Flop übernimmt an der steigenden Flanke den Wert unmittelbar vor der Flanke, dargestellt ist $Q$ unmittelbar danach; in den Beispielen ändert sich $D$ nie gleichzeitig mit einer Taktflanke. Getaktete Diagramme mit vier Zeichen je Taktphase und `period: 0.5`, Zahlen an der Zeitachse an den Taktflanken. Der Aufbau eines Flip-Flops (Master-Slave) bleibt Termin 9 vorbehalten. Alle Zeitablaufdiagramme, Tabellen, Gleichungen, Testfälle und Quizantworten berechnet bzw. prüft `code/pruefung/termin08_rechenpruefung.py` aus den Eingangsfolgen und vergleicht sie mit den WaveDrom-Blöcken in Folien und Übungsblatt; die getakteten Schaltungen zusätzlich durch Simulation der Gatterschaltung im Stufenmodell. Die Schaltungen erzeugt und prüft `code/abbildungen/termin08_speicher.py` (Geometrie und Verhalten der rückgekoppelten Gatterschaltungen im Stufenmodell). Die Digital-Testfälle wurden mit der Kommandozeile von Digital 0.31 ausgeführt, mit Gegenproben (`code/pruefung/termin08_digital_tests.py`). Dabei zeigte sich: Das Bauteil „RS-FlipFlop“ legt bei $S = R = 1$ beide Ausgänge auf 0, wie die englische Dokumentation angibt; die deutsche Dokumentation 0.31 (Abschnitt 8.1) nennt abweichend 1. „RS-FlipFlop, getaktet“ ist flankengesteuert.
- **Begriffe:** RS-Latch heißt in der Literatur oft RS-Flipflop, das D-Latch pegel- oder taktzustandsgesteuertes D-Flipflop; die Zuordnung wird bei der Einführung genannt. „Kritische Eingangskombination“ und „Taktproblem“ sind Bezeichnungen des Kurses.
- **Literatur:** Fricke, „Asynchrone Schaltwerke“ (S. 71–92), für den Takt auch „Synchrone Schaltwerke“ (S. 93–110); Gehrke/Winzker, „Sequenzielle Schaltungen“ (S. 115–170); Digital-Dokumentation v0.31 (`docu/Documentation_de.pdf`), Abschnitte 8.1 „RS-FlipFlop“, 8.2 „RS-FlipFlop, getaktet“ und 8.4 „D-FlipFlop“. Die Inhalte der Kapitel wurden nicht im Volltext geprüft; Aussagen zu Prellzeiten und Mindestimpulsdauern bleiben qualitativ.
- **Prüfungsbezug:** Vervollständigen von Zeitablaufdiagrammen (Annahme, keine Klausurbeispiele vorhanden).

#### Termin 9 – Flip-Flops II & Zeitverhalten

- **Ablauf:** Quiz 15 · Einstiegsfrage 10 · Theorie 75 (Abschnitte 25/25/25) · Übungen 65 · Abschluss 15 min
- **Materialien:** [Folien](vorlesungen/09_flipflops_zeitverhalten.qmd), [Übungsblatt 9](labs/lab_09_flipflops_zeitverhalten.qmd), [Quiz zu Termin 9](quizacademy/termin_09.csv) (Einsatz zu Beginn von Termin 10)
- **Voraussetzungen:** Termin 8 (D-Latch, Taktproblem, D-Flip-Flop über sein Verhalten, Schaltzeichen), Termin 5 (KV-Diagramm), Termin 6 (Stufenmodell, Laufzeit des Ripple-Carry-Addierers); Digital für das Selbststudium
- **Inhalte:** Master-Slave-Flip-Flop aus zwei D-Latches (steigende und fallende Flanke), andere Bauformen qualitativ; asynchrones und synchrones Rücksetzen; charakteristische Gleichung, JK-Flip-Flop (Funktionstabelle, Gleichung per KV-Diagramm), T-Flip-Flop, Frequenzteiler durch 2, Übersicht der Typen; Setup-Zeit, Hold-Zeit, Takt-Ausgangs-Verzögerung, Ursache des Zeitfensters am Master-Slave-Flip-Flop, Metastabilität qualitativ, Synchronisieren asynchroner Eingänge, Setup- und Hold-Bedingung mit höchster Taktfrequenz; Flip-Flops in Digital
- **Lernziele:** Die Studierenden können
  - das Verhalten von D-, JK- und T-Flip-Flops aus Funktionstabellen bzw. charakteristischen Gleichungen in Zeitablaufdiagrammen bestimmen;
  - das Master-Slave-Prinzip als Weg zur Flankensteuerung erklären;
  - Setup- und Hold-Zeit in einem Zeitablaufdiagramm ablesen und Verletzungen erkennen.
- **Wiederholungsquiz (Termin 8):** sechs Fragen in `quizacademy/termin_08.csv`: Zustand eines NOR-RS-Latches nach einer Folge mit nacheinander verlassener kritischer Kombination, Setzen eines NAND-Latches mit low-aktiven Eingängen, gespeicherter Wert eines D-Latches, Wert in einer Kette aus zwei D-Latches (Taktproblem), Wirkung eines prellenden Wechseltasters am RS-Latch, getaktetes RS-Latch mit $S = R = 1$ bei $C = 0$.
- **Einstiegsfrage:** Sie haben zwei D-Latches und einen Inverter. Wie verschalten Sie sie, damit die Anordnung nur bei der steigenden Flanke des Takts einen neuen Wert übernimmt? (Im Ausblick von Termin 8 gestellt.)
  - Auflösung (nach dem Zeitablaufdiagramm in Abschnitt 1): Master-Slave-Prinzip: NICHT-Gatter vor dem ersten Latch (Master), das deshalb bei $C = 0$ transparent ist; das zweite (Slave) bei $C = 1$. Nie sind beide zugleich transparent; der Ausgang ändert sich nur, wenn der Slave bei der steigenden Flanke öffnet und den vom Master gehaltenen Wert übernimmt.
  - Typische Fehlvorstellung: Zwei Latches am selben Takt hintereinander genügen. Der Vorschlag, ein Latch nur während eines kurzen, aus dem Takt erzeugten Impulses zu öffnen, ist möglich, hängt aber unmittelbar von Laufzeiten ab.
- **Theorie mit eingestreuten Übungen:**
  1. Master und Slave, zwei Phasen und eine Übernahme, Zeitablaufdiagramm mit $Q_\mathrm{M}$, Auflösung der Einstiegsfrage, fallende Flanke und andere Bauformen, asynchrones und synchrones Rücksetzen mit Zeitablaufdiagramm, Kurzcheck (25 min) → Übung A, Übungsblatt 9 Aufgabe 1: Master-Slave-Flip-Flop mit $Q_\mathrm{M}$ und $Q$, Begründung der Änderungszeitpunkte, Variante für die fallende Flanke (14 + 6 min)
  2. Charakteristische Gleichung, JK-Flip-Flop mit KV-Diagramm und Zeitablaufdiagramm, T-Flip-Flop mit Zeitablaufdiagramm, Frequenzteiler, Schaltzeichen und Gleichungen im Überblick, Kurzcheck (25 min) → Übung B, Aufgabe 2: JK- und T-Flip-Flop im Zeitablaufdiagramm mit Störimpulsen zwischen den Flanken, T-Flip-Flop aus D-Flip-Flop und XOR (18 + 7 min)
  3. Setup-Zeit, Hold-Zeit, Takt-Ausgangs-Verzögerung, Zeitablaufdiagramm mit Fenster, Vertiefung zur Ursache des Zeitfensters im Stufenmodell (nicht prüfungsrelevant, bei Zeitmangel überspringen), Metastabilität, Synchronisieren, höchste Taktfrequenz, Hold-Bedingung, Kurzcheck (25 min) → Übung C, Aufgabe 3: Setup- und Hold-Verletzungen aus Zeitpunkten bestimmen, Folge für $Q$, Gültigkeit nach $t_\mathrm{co}$ (14 + 6 min)
  4. Im Abschluss: Flip-Flops in Digital (Bauteile, inverse Takteingänge, C im Testfall), Überleitung zum Selbststudium
- **Selbststudium:** Übungsblatt 9, Aufgaben 4–6, etwa 1 h (prüfungsnah D-, JK- und T-Flip-Flop am gemeinsamen Takt mit asynchronem Rücksetzen, ca. 20 min; höchste Taktfrequenz eines 8- und 16-Bit-Ripple-Carry-Addierers zwischen Registern mit Hold-Prüfung, ca. 20 min; Master-Slave-Flip-Flop aus den D-Latches von Übungsblatt 8 und T-Flip-Flop aus D-FlipFlop und XOR in Digital, ca. 20 min)
- **Fachliche Festlegungen:** Flip-Flops übernehmen an der steigenden Flanke, wenn nichts anderes angegeben ist, mit den Eingängen unmittelbar vor der Flanke; dargestellt wird $Q$ unmittelbar nach der Flanke; $Q^+$ bezeichnet den Zustand nach der nächsten aktiven Flanke. In den idealen Diagrammen ändern sich Eingänge nie gleichzeitig mit einer Taktflanke. Asynchrones Rücksetzen $R$ aktiv bei 1 mit Vorrang vor dem Takt, synchrones Rücksetzen als $D' = D \wedge \overline{R}$. Master-Slave-Flip-Flop mit Master bei $C = 0$ transparent (steigende Flanke), innerer Ausgang $Q_\mathrm{M}$ (in WaveDrom QM). Zeitgrößen $t_\mathrm{su}$, $t_\mathrm{h}$, $t_\mathrm{co}$; alle Zahlenwerte frei gewählte Beispielwerte, keine Datenblattwerte; Setup-Bedingung $T \geq t_\mathrm{co} + t_\mathrm{SN,max} + t_\mathrm{su}$, Hold-Bedingung $t_\mathrm{co} + t_\mathrm{SN,min} \geq t_\mathrm{h}$, vereinfachend mit einem Wert für $t_\mathrm{co}$ (genau: größter bzw. kleinster Wert), Taktversatz vernachlässigt. Getaktete Diagramme mit vier bzw. zwei Zeichen je Taktphase und `period: 0.5`; im Diagramm zu Setup und Hold ein Zeichen je Nanosekunde, fünf je Taktphase, mit einer Zeile „t in ns“ als Zeitachse. „Master-Slave-Flip-Flop“ bezeichnet im Kurs die flankengesteuerte Schaltung aus zwei D-Latches; die ältere Verwendung für zweiflankengesteuerte Schaltungen wird in den Notizen genannt. Alle Zeitablaufdiagramme, Tabellen, Gleichungen, Zeitberechnungen, Testfälle und Quizantworten berechnet bzw. prüft `code/pruefung/termin09_rechenpruefung.py` und vergleicht sie mit den WaveDrom-Blöcken in Folien und Übungsblatt. Die Abbildungen erzeugt und prüft `code/abbildungen/termin09_flipflops.py`; es simuliert das Master-Slave-Flip-Flop aus den Gattern der D-Latches im Stufenmodell: Übernahme an der steigenden Flanke; ein Wechsel von $D$ eine Gatterlaufzeit vor bzw. nach der Flanke liefert den neuen bzw. alten Wert, ein gleichzeitiger Wechsel lässt den Master schwingen (Folie „Warum es ein Zeitfenster gibt“). Die Digital-Testfälle wurden mit der Kommandozeile von Digital 0.31 ausgeführt, mit Gegenproben für die fallende Flanke und XNOR statt XOR (`code/pruefung/termin09_digital_tests.py`); ein X in einer Ausgangsspalte wird von Digital als nicht geprüft behandelt.
- **Begriffe:** „Takt-Ausgangs-Verzögerung“ und das Formelzeichen $t_\mathrm{co}$ sind Festlegungen des Kurses; Datenblätter verwenden unterschiedliche Bezeichnungen. Für Setup- und Hold-Zeit werden die englischen Bezeichnungen verwendet.
- **Literatur:** Fricke, „Asynchrone Schaltwerke“ (S. 71–92) und „Synchrone Schaltwerke“ (S. 93–110); Gehrke/Winzker, „Sequenzielle Schaltungen“ (S. 115–170); Digital-Dokumentation v0.31 (`docu/Documentation_de.pdf`), Abschnitte 8.3–8.7. Die Inhalte der Kapitel wurden nicht im Volltext geprüft; Aussagen zu Metastabilität bleiben qualitativ.
- **Prüfungsbezug:** Zeitablaufdiagramme mit mehreren Flip-Flop-Typen (Annahme, keine Klausurbeispiele vorhanden).

#### Termin 10 – Register & Zähler

- **Ablauf:** Quiz 15 · Einstiegsfrage 10 · Theorie 70 (Abschnitte 20/20/30) · Übungen 70 · Abschluss 15 min
- **Materialien:** [Folien](vorlesungen/10_register_zaehler.qmd), [Übungsblatt 10](labs/lab_10_register_zaehler.qmd), [Quiz zu Termin 10](quizacademy/termin_10.csv) (Einsatz zu Beginn von Termin 11)
- **Voraussetzungen:** Termin 9 (D- und T-Flip-Flop, Frequenzteiler, Register, $t_\mathrm{co}$, Setup-Bedingung), Termin 5 (KV-Diagramm mit Don't Cares), Termin 7 (2-zu-1-Multiplexer), Termin 8 (Kette mit Flip-Flops), Termin 3 (Gray-Code, im Selbststudium); Digital für Übung C und das Selbststudium
- **Inhalte:** Register mit Ladeeingang über Multiplexer; Schieberegister SIPO und PISO mit Zeitablaufdiagrammen, Übersicht SISO/SIPO/PISO/PIPO, Ringschieberegister; Asynchronzähler aus T-Flip-Flops (vorwärts mit $\overline{Q}$ an den nächsten Takt), Frequenzteilung durch $2^n$, Auflösung der Einstiegsfrage, Zwischenzustände im Stufenmodell, Störimpulse eines Decoders, Gültigkeit des Zählerstands nach $n \cdot t_\mathrm{co}$; synchroner Binärzähler mit T-Flip-Flops, Entwurfsverfahren in fünf Schritten, Modulo-5-Zähler mit D-Flip-Flops (Zustandstabelle, KV-Diagramme, Schaltung, Zeitablaufdiagramm), nicht vorgesehene Zustände und selbststartende Zähler, Ansteuertabelle für D-, T- und JK-Flip-Flop, höchste Taktfrequenz eines Synchronzählers; Register und Zähler in Digital
- **Lernziele:** Die Studierenden können
  - Aufbau und Zeitablauf von Schieberegistern (SIPO, PISO) beschreiben;
  - Asynchronzähler als Frequenzteiler analysieren und ihre Laufzeitprobleme (kurzzeitige Zwischenzustände) erklären;
  - einen synchronen Modulo-$m$-Zähler über Zustandstabelle, Ansteuergleichungen und KV-Diagramme entwerfen.
- **Wiederholungsquiz (Termin 9):** sechs Fragen in `quizacademy/termin_09.csv`: Ausgang eines D-Flip-Flops bei einem Impuls zwischen zwei Flanken, JK-Flip-Flop nach dreimal $J = K = 1$, Frequenz nach zwei T-Flip-Flops in Kette, Hold-Verletzung erkennen, Ausgang des Masters bei $C = 1$, Wirkung eines asynchronen Rücksetzeingangs.
- **Einstiegsfrage:** Der Quarz einer Armbanduhr schwingt mit $32\,768\,\mathrm{Hz}$. Wie kann eine Schaltung daraus einen Sekundentakt gewinnen, und warum hat man gerade diese Frequenz gewählt? (Im Ausblick von Termin 9 gestellt.)
  - Auflösung (Folie „Zurück zur Einstiegsfrage“ in Abschnitt 2): $32\,768 = 2^{15}$; ein Asynchronzähler mit 15 Stufen teilt durch $2^{15}$ und liefert an $Q_{14}$ $1\,\mathrm{Hz}$. Ein wesentlicher Grund für die Frequenz ist die Zweierpotenz: Sie erlaubt einen Teiler ohne Schaltnetz zum Erkennen und Zurücksetzen eines Zählerstands. Warum gerade der Exponent 15 gewählt wurde, hängt von weiteren Eigenschaften von Quarz und Uhr ab und wird nicht behandelt.
  - Typische Fehlvorstellung: Die Frequenz sei zufällig gewählt.
- **Theorie mit eingestreuten Übungen:**
  1. Register mit Ladeeingang, SIPO mit Zeitablaufdiagramm, PISO (Laden und Schieben) mit Zeitablaufdiagramm, Übersicht, Kurzcheck (20 min) → Übung A, Übungsblatt 10 Aufgabe 1: Inhalt eines Schieberegisters mit Ladeeingang über sechs Flanken, Ausgabereihenfolge, Übertragung PISO–SIPO mit frühestem Zeitpunkt für das nächste Laden (10 + 5 min)
  2. Asynchronzähler als Kette von Frequenzteilern, ideales Zeitablaufdiagramm, Auflösung der Einstiegsfrage, Übergang 3 → 4 im Stufenmodell, Decoder mit Störimpuls, Gültigkeit und höchste Auswertefrequenz, Kurzcheck (20 min) → Übung B, Aufgabe 2: Kette mit $Q$ an den nächsten Takt (Rückwärtszähler), Frequenz an $Q_2$, Zwischenzustände im Stufenmodell, Störimpulse eines Decoderausgangs (14 + 6 min)
  3. Synchroner Binärzähler mit Zeitablaufdiagramm, Entwurfsverfahren, Modulo-5-Zähler, nicht vorgesehene Zustände, Ansteuertabelle, höchste Taktfrequenz, Kurzcheck (30 min) → Übung C, Aufgabe 3: Modulo-6-Zähler mit T-Flip-Flops entwerfen, nicht vorgesehene Zustände prüfen, in Digital testen (27 + 8 min)
  4. Im Abschluss: Register und Zähler in Digital, Überleitung zum Selbststudium
- **Selbststudium:** Übungsblatt 10, Aufgaben 4–6, etwa 1 h (prüfungsnah synchroner Gray-Code-Zähler mit D-Flip-Flops und Bewertung von Zwischenzuständen, ca. 25 min; Asynchron- und Synchronzähler im Zeitvergleich: höchste Frequenz, höchste Stufenzahl eines Asynchronzählers bei 50 MHz, Synchronzähler mit UND-Kette und mit parallelen UND-Gattern, ca. 15 min; Schieberegister mit Ladeeingang in Digital mit Testfall und Erweiterung um Halten, ca. 20 min)
- **Fachliche Festlegungen:** Alle Flip-Flops übernehmen an der steigenden Flanke ihres Takteingangs mit den Eingängen unmittelbar vor der Flanke. Schieberegister mit $Q_1$ bis $Q_4$, $Q_1 \leftarrow s$, $Q_k \leftarrow Q_{k-1}$, serieller Ausgang $Q_4$; Ladeeingang $L$ synchron über 2-zu-1-Multiplexer ($L = 1$ laden, $L = 0$ schieben bzw. beim Register halten); Inhalt in der Reihenfolge $Q_1\,Q_2\,Q_3\,Q_4$. Zählerzustände als Dualzahl $Q_2\,Q_1\,Q_0$, Zählerstand $4\,Q_2 + 2\,Q_1 + Q_0$; Anfangszustand 0 über einen nicht gezeichneten asynchronen Rücksetzeingang. Asynchronzähler aus T-Flip-Flops mit $T = 1$; $\overline{Q}_{k-1}$ an den Takt der nächsten Stufe ergibt bei steigender Flanke einen Vorwärtszähler, $Q_{k-1}$ einen Rückwärtszähler. Stufenmodell: Jedes Flip-Flop schaltet $t_\mathrm{co}$ nach der steigenden Flanke an seinem Takteingang; Decoderausgänge (UND-Gatter) ohne eigene Laufzeit; in WaveDrom ein bzw. zwei Zeichen je $t_\mathrm{co}$, damit Datenfelder ihre Beschriftung behalten. Auswertung eines Asynchronzählers in jeder Periode: $T \geq n \cdot t_\mathrm{co} + t_\mathrm{su}$; Synchronzähler mit der Setup-Bedingung aus Termin 9. Entwurf: nicht vorgesehene Zustände als Don't Care, danach Folgezustände prüfen (selbststartend). Formelzeichen: $n$ Zahl der Flip-Flops bzw. Stufen, $m$ Zahl der Zustände (Modulo-$m$-Zähler). Den Steuereingang der Multiplexer bezeichnet die Abbildung des Schieberegisters wie Digital mit sel, um ihn vom seriellen Eingang $s$ zu unterscheiden. Alle Zahlenwerte sind frei gewählte Beispielwerte. Alle Zeitablaufdiagramme, Tabellen, Ansteuergleichungen (mit vollständiger Suche auf Minimalität), Zeitberechnungen, Testfälle und Quizantworten berechnet bzw. prüft `code/pruefung/termin10_rechenpruefung.py` und vergleicht sie mit den WaveDrom-Blöcken in Folien und Übungsblatt. Die Abbildungen erzeugt `code/abbildungen/termin10_register_zaehler.py`; es gewinnt aus den Schaltbildern die Verbindungslisten und simuliert sie (Schieberegister, Asynchronzähler vorwärts und rückwärts im Stufenmodell, synchroner Binärzähler, Modulo-5-Zähler mit allen acht Anfangszuständen). Die Digital-Testfälle wurden mit der Kommandozeile von Digital 0.31 an Referenzschaltungen ausgeführt, mit Gegenproben (Binärzähler statt Modulo-6-Zähler, vertauschte Multiplexereingänge, umgekehrte Schieberichtung; `code/pruefung/termin10_digital_tests.py`).
- **Begriffe:** „Zwischenzustand“ für kurzzeitig falsche Zählerstände und „Stufenmodell“ sind Bezeichnungen des Kurses. SIPO, PISO, SISO und PIPO werden mit den englischen Abkürzungen eingeführt.
- **Literatur:** Fricke, „Digitale Zähler“ (S. 121–128) und „Schieberegister“ (S. 129–138); Gehrke/Winzker, „Sequenzielle Schaltungen“ (S. 115–170); Digital-Dokumentation v0.31 (`docu/Documentation_de.pdf`), Abschnitte 7.1 (Multiplexer), 8.4 und 8.5 (D- und T-FlipFlop), 11.1 (Register) und 11.4 (Zähler). Die Inhalte der Kapitel wurden nicht im Volltext geprüft.
- **Prüfungsbezug:** Synchronzähler-Entwurf als Entwurfsaufgabe.

#### Termin 11 – Zustandsautomaten (FSM) I

- **Ablauf:** Quiz 15 · Einstiegsfrage 10 · Theorie 75 · Übungen 65 · Abschluss 15 min
- **Voraussetzungen:** Termin 10
- **Inhalte:** Moore- vs. Mealy-Automaten; Zustandsdiagramme entwerfen
- **Lernziele:** Die Studierenden können
  - Moore- und Mealy-Automaten in Struktur und zeitlichem Verhalten der Ausgaben unterscheiden;
  - aus einer verbalen Spezifikation einen Zustandsgraphen mit Zuständen, Übergangsbedingungen und Ausgaben entwerfen.
- **Wiederholungsquiz (Termin 10):** sechs Fragen in `quizacademy/termin_10.csv`: Inhalt eines SIPO nach drei Flanken, Ausgabereihenfolge eines PISO, Stufenzahl eines Asynchronzählers für den Teilerfaktor 1024, Zwischenzustand eines Asynchronzählers von 5 nach 6, Zahl der Flip-Flops eines Modulo-12-Zählers, Ansteuergleichung $D_2$ eines synchronen Binärzählers aus D-Flip-Flops.
- **Einstiegsfrage:** Ein Getränkeautomat nimmt 50-Cent- und 1-Euro-Münzen an und gibt bei 1,50 € ein Getränk aus. Was muss er sich merken, und wie viele verschiedene Situationen muss er unterscheiden?
  - Auflösung: Zu merken ist nur der bisher eingeworfene Betrag (0 €, 0,50 €, 1,00 €), nicht die Münzfolge. Wie viele Situationen es gibt, hängt von der Spezifikation ab, etwa vom Umgang mit Überzahlung; die Spezifikation muss daher präzisiert werden.
  - Typische Fehlvorstellung: Der Automat müsse die gesamte Münzfolge speichern.
- **Theorie mit eingestreuten Übungen:**
  1. Automatenmodell: Zustand, Übergang, Ausgabe, Zustandsgraph (30 min) → Übung: Zustandsgraph des Getränkeautomaten aus dem Text entwerfen (30 min)
  2. Moore- und Mealy-Automat, zeitliches Verhalten der Ausgaben (45 min) → Übung: Unterschied Moore/Mealy an einem Zeitablaufdiagramm herausarbeiten (35 min)
- **Literatur:** Fricke, „Synchrone Schaltwerke“ (S. 93–110); Gehrke/Winzker, „Sequenzielle Schaltungen“ (S. 115–170)
- **Prüfungsbezug:** Zustandsgraph aus Textspezifikation als erster Teil der Automatenaufgabe.

#### Termin 12 – Zustandsautomaten (FSM) II

- **Ablauf:** Quiz 15 · Einstiegsfrage 10 · Theorie 50 · Übungen 90 · Abschluss 15 min
- **Voraussetzungen:** Termine 5, 9 und 11
- **Inhalte:** Systematischer Entwurf: Zustandstabelle → Zustandscodierung → Ansteuermatrix (KV) → Schaltung
- **Lernziele:** Die Studierenden können
  - einen Automaten systematisch von der Zustandstabelle über die Zustandscodierung und die Ansteuergleichungen bis zur Schaltung entwerfen;
  - den Entwurf anhand einer Eingabefolge im Zeitablaufdiagramm überprüfen.
- **Wiederholungsquiz (Termin 11):** Moore- oder Mealy-Automat an einem Zustandsgraphen erkennen, nötige Zustandszahl für eine Spezifikation, Zeitpunkt einer Ausgabeänderung.
- **Einstiegsfrage:** Ein elektronisches Schloss öffnet nach der Eingabefolge 1-0-1. Wie viele Zustände braucht die Steuerung? Öffnet es nach der Eingabe 1-1-0-1?
  - Auflösung: Als Mealy-Automat genügen drei Zustände (nichts erkannt, „1“ erkannt, „10“ erkannt), als Moore-Automat ist ein vierter Zustand für die Ausgabe „offen“ nötig. Bei 1-1-0-1 ist die zweite 1 wieder der Anfang der gesuchten Folge; ein korrekter Entwurf öffnet.
  - Typische Fehlvorstellung: Nach einer falschen Eingabe beginne man immer im Anfangszustand. Dann wird die überlappende Folge verpasst.
- **Theorie mit eingestreuten Übungen:**
  1. Zustandstabelle und Zustandscodierung (20 min) → Übung: Zustandstabelle und Codierung für die Folgenerkennung aufstellen (25 min)
  2. Ansteuergleichungen mit KV-Diagrammen, Schaltung, unbenutzte Zustände (30 min) → Übung: kompletter Entwurf eines kleinen Automaten (Ampelsteuerung oder Folgenerkennung), Kontrolle mit dem Automateneditor und Testfällen in Digital (65 min)
- **Fachliche Festlegungen:** Takt, Reset, Anfangszustand und Umgang mit unbenutzten Zustandscodes festlegen. Zur Prüfungsvorbereitung zuletzt eine Aufgabe ohne vorgegebene Zwischenschritte.
- **Literatur:** Fricke, „Synchrone Schaltwerke“ (S. 93–110); Gehrke/Winzker, „Sequenzielle Schaltungen“ (S. 115–170)
- **Prüfungsbezug:** Zentraler Klausurinhalt laut Gliederung.

### Kapitel 3: Hardware, PLD und Systemaspekte

#### Termin 13 – Programmierbare Logik

- **Ablauf:** Quiz 15 · Einstiegsfrage 10 · Theorie 80 · Übungen 60 · Abschluss 15 min
- **Voraussetzungen:** Termine 4 (DNF), 7 (Decoder) und 12
- **Inhalte:** Von ROM/PROM zu PAL/GAL (Struktur); CPLD und FPGA (LUT-Struktur); Ausblick: rechnergestützter Entwurf heute
- **Lernziele:** Die Studierenden können
  - ROM/PROM, PAL und GAL als UND-ODER-Strukturen mit festen bzw. programmierbaren Matrizen unterscheiden;
  - eine Schaltfunktion in DNF in eine PLD-Matrix eintragen;
  - den Aufbau von CPLD und FPGA mit Lookup-Tabellen erklären und den Ablauf des rechnergestützten Entwurfs skizzieren.
- **Wiederholungsquiz (Termin 12):** Ansteuergleichung aus einer Zustandstabelle ablesen, Folgezustand bei einer Eingabe, Umgang mit unbenutzten Zustandscodes.
- **Einstiegsfrage:** Nach der Fertigung einer Platine mit 20 Logikbausteinen fällt ein Fehler in der Logik auf. Welche Möglichkeiten haben Sie, und wie könnte man Hardware „umprogrammierbar“ machen?
  - Auflösung: Ohne programmierbare Bausteine bleibt nur die Änderung der Platine. PLDs legen Verbindungen in programmierbaren Matrizen fest; FPGAs speichern Wahrheitstabellen in Lookup-Tabellen, ähnlich einem kleinen ROM.
  - Typische Fehlvorstellung: „Programmierbar“ bedeute, dass Befehle nacheinander ausgeführt werden. Programmiert wird hier die Schaltungsstruktur.
- **Theorie mit eingestreuten Übungen:**
  1. ROM/PROM als gespeicherte Wahrheitstabelle, Struktur von PAL und GAL (35 min) → Übung: Logik in eine PLD-Matrix einzeichnen (30 min)
  2. CPLD, FPGA mit Lookup-Tabellen, Entwurfsablauf heute mit Hardwarebeschreibungssprache, Synthese und Konfiguration (45 min) → Übung: Inhalt einer Lookup-Tabelle für eine Funktion angeben; Vorführung des JEDEC-Exports für einen GAL16V8 in Digital (30 min)
- **Fachliche Festlegungen:** PAL/GAL historisch-konzeptionell; Hardwarebeschreibungssprachen nur als Konzept, kein Programmieren.
- **Literatur:** Fricke, „Programmierbare Logikbausteine“ (S. 183–212), Ausblick „VHDL“ (S. 213–228); Gehrke/Winzker, „Programmierbare Logik“ (S. 267–293) und „Realisierung digitaler Systeme“ (S. 201–223)
- **Prüfungsbezug:** Eintragen einer Funktion in eine PLD-Matrix.

#### Termin 14 – Schaltkreisfamilien & Pegel

- **Ablauf:** Quiz 15 · Einstiegsfrage 10 · Theorie 80 · Übungen 60 · Abschluss 15 min
- **Voraussetzungen:** Termin 4; Grundlagen der Elektrotechnik (ohmsches Gesetz, Kondensator, elektrische Leistung), voraussichtlich aus dem parallel laufenden Grundlagenmodul (Annahme)
- **Inhalte:** Reale Gatter: CMOS-Inverter (Funktion und Verlustleistung), Pegel (High/Low, Schwellwerte), Störabstand
- **Lernziele:** Die Studierenden können
  - die Funktion eines CMOS-Inverters im Schaltermodell erklären und seine Übergangskennlinie interpretieren;
  - aus Datenblattwerten Störspannungsabstände berechnen und die Verträglichkeit zweier Logikbausteine beurteilen;
  - statische und dynamische Verlustleistung unterscheiden und die dynamische Verlustleistung mit dem Modell $P_\mathrm{dyn} = C_L\,V_{DD}^2\,f$ abschätzen ($C_L$: umgeladene Lastkapazität, $f$: Frequenz vollständiger Umladezyklen).
- **Wiederholungsquiz (Termin 13):** Feste und programmierbare Matrix bei ROM, PAL und GAL, Inhalt einer Lookup-Tabelle, Unterschied zwischen FPGA und Mikroprozessor.
- **Einstiegsfrage:** Ein Logikausgang liefert „1“. Welche Spannung messen Sie – genau die Versorgungsspannung? Darf der Ausgang eines mit $3{,}3\,\mathrm{V}$ versorgten Bausteins den Eingang eines mit $5\,\mathrm{V}$ versorgten ansteuern?
  - Auflösung: Logikpegel sind Spannungsbereiche; der Ausgangspegel hängt von der Last ab. Ob die Ansteuerung zulässig ist, entscheidet der Vergleich des garantierten Ausgangspegels des Treibers mit dem geforderten Eingangspegel des Empfängers. Die Auflösung erfolgt mit konkreten Datenblattwerten; Bausteine und Dokumentversionen werden bei der Ausarbeitung festgelegt.
  - Typische Fehlvorstellung: „1“ bedeute eine feste Spannung, und gleiche Logikwerte seien automatisch verträglich.
- **Theorie mit eingestreuten Übungen:**
  1. CMOS-Inverter im Schaltermodell, Übergangskennlinie, TTL-Pegel als historischer Bezug (30 min) → Übung: Übergangskennlinie interpretieren, Schwellwerte ablesen (15 min)
  2. Pegel und Störspannungsabstand, Datenblatt eines 74HC00 einschließlich Fan-Out und Gatterlaufzeit (30 min) → Übung: Störabstände berechnen, Verträglichkeit beurteilen (25 min)
  3. Statische und dynamische Verlustleistung (20 min) → Übung: Verlustleistung mit Zehnerpotenzen von Hand abschätzen (20 min)
- **Fachliche Festlegungen:** Datenblätter mit Hersteller, Dokumentkennung und Version zitieren. Ideales Schaltermodell und reale Kennwerte unterscheiden. TTL nur für Pegel und Open Collector, keine internen TTL-Transistorschaltungen (Gliederungshinweis).
- **Literatur:** Fricke, „Verhalten logischer Gatter“ (S. 31–38) und „Schaltungstechnik“ (S. 39–52); Gehrke/Winzker, „Halbleitertechnik“ (S. 295–322)
- **Prüfungsbezug:** Störabstands- und Verlustleistungsberechnung mit gegebenen Datenblattwerten und handrechenbaren Zahlen.

#### Termin 15 – Bussysteme & Abschluss

- **Ablauf:** Quiz 15 · Einstiegsfrage 10 · Theorie 55 · Übungen 35 · Abschluss 65 min (davon etwa 50 min Probeklausur)
- **Voraussetzungen:** Termin 14
- **Inhalte:** Open Collector, Tri-State, Bustreiber; Leitungseffekte: Reflexionen (Grobkonzept Wellenwiderstand) und Terminierung; Puffer und Prüfungsvorbereitung
- **Lernziele:** Die Studierenden können
  - Open-Collector- bzw. Open-Drain- und Tri-State-Ausgänge unterscheiden und begründen, warum gewöhnliche Gegentaktausgänge nicht parallel geschaltet werden dürfen;
  - eine Wired-AND-Verknüpfung mit Pull-up-Widerstand analysieren und den Widerstand innerhalb vorgegebener Grenzen dimensionieren;
  - Reflexionen auf Leitungen phänomenologisch erklären und einen zum Wellenwiderstand passenden Abschlusswiderstand wählen.
- **Wiederholungsquiz (Termin 14):** Störspannungsabstand aus gegebenen Pegeln, Verträglichkeit zweier Bausteine, Änderung der dynamischen Verlustleistung bei verdoppelter Versorgungsspannung.
- **Einstiegsfrage:** Mehrere Baugruppen sollen über eine gemeinsame Leitung senden. Was passiert, wenn zwei gewöhnliche Gatterausgänge verbunden sind und der eine 0, der andere 1 ausgibt?
  - Auflösung: Über die leitenden Transistoren beider Ausgänge fließt ein Querstrom von der Versorgung nach Masse; der Pegel ist undefiniert und die Bausteine können Schaden nehmen. Abhilfe schaffen Open-Drain- bzw. Open-Collector-Ausgänge mit Pull-up-Widerstand oder Tri-State-Ausgänge mit Buszuteilung.
  - Typische Fehlvorstellung: Ein Wert „gewinne“ ohne Folgen, oder es stelle sich harmlos ein Mittelwert ein.
- **Theorie mit eingestreuten Übungen:**
  1. Open Collector bzw. Open Drain, Wired-AND, Tri-State, Bustreiber (30 min) → Übung: Wired-AND/OR berechnen, Pull-up-Widerstand dimensionieren (20 min)
  2. Reflexionen phänomenologisch, Wellenwiderstand, Terminierung (25 min) → Übung: Abschlusswiderstand wählen (15 min)
- **Abschluss:** Besprechung der vorab im Selbststudium bearbeiteten Probeklausur, offene Fragen, Hinweise zur Klausur und zur Formelsammlung.
- **Literatur:** Fricke, „Schaltungstechnik“ (S. 39–52); Gehrke/Winzker, „Halbleitertechnik“ (S. 295–322)
- **Prüfungsbezug:** Pull-up-Dimensionierung als Rechenaufgabe; Busanschaltung als Begründungsaufgabe.

## Selbststudium (90 h laut Modulhandbuch)

Festlegung des Dozenten: Der im Modulhandbuch ausgewiesene Umfang von 90 h Selbststudium ist nicht realistisch. Jedes Übungsblatt enthält deshalb neben den Präsenzübungen Aufgaben für das Selbststudium im Umfang von etwa 1 h; zusätzliche Vertiefungsaufgaben entfallen. Die verplante Zeit beträgt damit etwa 60 h; der Rest ist freie Vertiefung nach Bedarf.

| Anteil | Umfang | Inhalt |
|--------|-------:|--------|
| Übungsblätter und Nachbereitung | 30 h | 2 h je Termin: etwa 1 h Aufgaben des Selbststudiums mit Musterlösung, etwa 1 h Nacharbeit von Folien und Handout |
| Simulationsaufgaben mit Digital | 10 h | 4-Bit-Addierer und Multiplexer (Termine 6–7), Zähler (Termin 10), Automat (Termin 12); im Rahmen des begleiteten Selbststudiums (laut Modulhandbuch bis 12 h) möglich |
| Probeklausur, Quiz zu Termin 15 und Klausurvorbereitung | 20 h | Probeklausur vor Termin 15 bearbeiten, Wiederholung der zentralen Aufgabentypen, Vorbereitung der Formelsammlung |
| Freie Vertiefung nach Bedarf | 30 h | Nachlesen in der zentralen Literatur, zusätzliche Übungsaufgaben aus den Lehrbüchern, Schließen individueller Lücken; nicht durch Übungsblätter verplant |
| **Summe** | **90 h** | |

Die Aufteilung ist eine Planungsannahme und anhand tatsächlicher Bearbeitungszeiten zu kalibrieren.

## Prüfungsbezug

Laut Modulhandbuch wird das Modul mit einer benoteten Klausur von 120 min geprüft. Zugelassen ist eine zweiseitige Formelsammlung, kein Taschenrechner. Die Gewichtung der Themen in der Klausur ist nicht festgelegt. Unter der Annahme, dass offene Rechen-, Entwurfs- und Analyseaufgaben überwiegen (die Gliederung nennt Zweierkomplement, KV-Diagramm und FSM-Entwurf als typische Klausuraufgaben), bereiten die Übungen auf folgende Aufgabentypen vor:

| Lernziel (README) | Termine | Aufgabentyp |
|-------------------|---------|-------------|
| 1 Zahlendarstellung und Zweierkomplement | 1, 2 | Rechnen mit fester Bitbreite, Übertrag/Überlauf beurteilen |
| 2 Codes und Fehlererkennung | 2, 3 | Hamming-Distanz bestimmen, Paritäts- bzw. Hamming-Code anwenden |
| 3 Schaltfunktionen entwerfen und minimieren | 3–5 | Text → Wahrheitstabelle → KV-Diagramm → Schaltung |
| 4 Kombinatorische Komponenten | 6, 7 | Funktion mit Multiplexer realisieren, Addierer/Decoder analysieren |
| 5 Speicherelemente und Zeitverhalten | 8, 9 | Zeitablaufdiagramm vervollständigen, Setup-/Hold-Verletzung erkennen |
| 6 Zähler und Automaten entwerfen | 10–12 | Zustandsgraph, Zustandstabelle, Ansteuergleichungen, Schaltung |
| 7 Programmierbare Logik | 13 | PLD-Matrix belegen, Struktur erklären |
| 8 Reale Logikbausteine und Busse | 14, 15 | Störabstand, Verlustleistung, Pull-up-Widerstand von Hand berechnen; Busanschaltung begründen |

Die Übungen in Präsenz und auf den Übungsblättern verlangen dieselben offenen Lösungswege wie die Klausur; innerhalb jeder Übungsfolge nehmen die Hilfen ab. Die Quizfragen dienen der Wiederholung und Begriffssicherung und ersetzen diese Aufgaben nicht. Das Simulationswerkzeug steht in der Klausur nicht zur Verfügung; Simulationsübungen ergänzen deshalb die Lösung von Hand, ersetzen sie aber nicht. Eine Probeklausur ist vorgesehen (Besprechung in Termin 15).

## Kursspezifische Festlegungen

Diese Festlegungen weichen von den allgemeinen Regeln in [AGENTS.md](AGENTS.md), [FACHREGELN.md](FACHREGELN.md), den Bereichsregeln und den Skills ab oder schärfen sie für diesen Kurs. Sie stehen hier, damit die allgemeinen Regeldateien dem Template entsprechen und spätere Template-Aktualisierungen ohne Konflikte übernommen werden können. Fachliche Korrektheit, Quellenbelege und die Trennung von Lösungen gelten unabhängig davon.

| Bereich | Festlegung | Begründung und Herkunft |
|---------|------------|-------------------------|
| Folienlayout | Folien sind in diesem Kurs einspaltig. Zweispaltige Layouts (`:::: {.columns}`) werden nicht verwendet. Was nicht gemeinsam lesbar auf eine Folie passt, wird auf aufeinanderfolgende Folien verteilt; Diagramme und Tabellen nutzen die volle Breite. | Schmale Spalten sind auf dem Beamer schlecht lesbar; bisher in `AGENTS.md`, Abschnitt „Platzknappheit & Layout“ |
| Schreibweise der Schaltalgebra | Logische Verknüpfungen in Formeln verbindlich mit $\wedge$ (UND), $\vee$ (ODER), Überstrich $\overline{a}$ (NICHT) und $\oplus$ (Exklusiv-Oder). $\cdot$, $+$ und bloßes Nebeneinanderschreiben wie $ab$ bleiben der arithmetischen Multiplikation und Addition vorbehalten, etwa bei Stellenwerten, Bitpositionen oder Generatorpolynomen. Vorrang NICHT vor UND vor ODER. | Unterscheidung von Arithmetik ($1 \vee 1 = 1$, aber $1 + 1 = 2$); bisher als Pflicht in `FACHREGELN.md`, dort jetzt als Empfehlung |
| Quiz | Antwortzeit 30 s je Frage. Obergrenzen 120 Zeichen für die Frage, 45 je Antwortoption und 200 für Frage und Optionen zusammen; der feste Hinweis „¬ steht für den Überstrich.“ zählt nicht mit. Im Validator als `MAX_OPTION = 45`, `MAX_TOTAL = 200` und `FIXED_NOTATION_HINTS` eingetragen. | Etwa 10 s Lesezeit, ein Drittel der Antwortzeit; strenger als der Template-Standard 120/60/300; bisher in `quizacademy/AGENTS.md` |
| Übungsblätter | Aufgaben für das Selbststudium umfassen etwa 1 h je Übungsblatt zusätzlich zu den Präsenzübungen; keine zusätzlichen Vertiefungsaufgaben darüber hinaus. | Siehe [Selbststudium](#selbststudium-90-h-laut-modulhandbuch); bisher im Skill `uebungsblatt-erstellen` |

## Begriffe

Die im Kurs bevorzugten Bezeichnungen und ihre Synonyme stehen im [Kursglossar](GLOSSAR.md). Gliederung, Modulhandbuch und zentrale Literatur verwenden teilweise unterschiedliche Bezeichnungen für dasselbe Konzept, etwa „Zeitablaufdiagramm“, „Impulsdiagramm“ und „Timing-Diagramm“ (Termine 8 und 9 bzw. Anpassungshinweise der Gliederung), „Störabstand“ (Gliederung) und „Störspannungsabstand“ (Modulhandbuch) oder „Schaltnetz“ (Fricke) und „kombinatorische Schaltung“ (Gehrke/Winzker). Das Glossar ordnet diese Bezeichnungen einander zu.

## Offene Punkte und nötige Entscheidungen

1. Fassung bzw. Stand des Modulhandbuchs ergänzen.
2. Termindaten und Pausenregelung; die Planung geht von 180 min reiner Lehrzeit je Termin aus.
3. Formelsammlung: selbst erstellt oder vorgegeben? Bei selbst erstellter Formelsammlung im Abschluss jedes Termins auf geeignete Inhalte hinweisen.
4. Digital in Präsenz (Termine 6, 10, 12, 13): Arbeiten die Studierenden an eigenen Laptops, oder wird vorgeführt? Entscheidung, ob begleitetes Selbststudium bzw. die Lehrform „Labor“ mit Digital umgesetzt wird.
5. Logikbaustein und Datenblatt (Hersteller, Dokumentversion) für die Termine 14 und 15 festlegen.
6. Vorkenntnisse aus Grundlagen der Elektrotechnik für die Termine 14 und 15 mit dem parallel laufenden Modul abstimmen. Durch die Verlagerung ins 1. Semester liegen diese Termine früher als bisher; der CMOS-Inverter wird deshalb im Schaltermodell ohne Transistorkennlinien behandelt.
7. Erledigt: Schreibweise „Flip-Flop“ wie in der Buchbeschreibung von Gehrke/Winzker auf der Verlagsseite; im Glossar festgehalten (Termin 8).
