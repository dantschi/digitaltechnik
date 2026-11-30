# Kursplan Digitaltechnik (T4EIT1010)

Planungsentwurf für Lehrende, Stand 30.11.2026. Die Kursstartseite fasst Kursrahmen, Lernziele und Einheitenfolge zusammen ([README.md](README.md#kursrahmen-und-lernziele)); dieses Dokument enthält die Einheitenplanung mit Zeitbudget, Einstiegsfragen, Übungs- und Prüfungsbezug.

## Grundlagen der Planung

| Quelle bzw. Entscheidung | Inhalt | Status |
|--------------------------|--------|--------|
| Modulhandbuch T4EIT1010 „Digitaltechnik“, Studienbereich Technik, Elektrotechnik und Informationstechnik, Studienrichtung Elektronik, DHBW Stuttgart | Workload 150 h (5 ECTS), davon Präsenz 60 und Selbststudium 90 h; Lehrformen Vorlesung, Übung, Labor; Klausur 120 min, benotet; Qualifikationsziele, Inhaltsliste, Literatur; begleitetes Selbststudium bis 12 h möglich | Verbindliche Vorgabe; Fassung bzw. Stand im vorliegenden Auszug nicht angegeben |
| Angabe des Lehrenden | Alle 60 Präsenzstunden als Unterrichtseinheiten (UE) à 45 min im 1. Semester, abweichend von der Moduldauer von zwei Semestern im Modulhandbuch | Verbindliche Vorgabe für diesen Kurs |
| Gliederung des Vorjahres (Vorlesungsplan Digitaltechnik, bereitgestellte Tabelle) | Drei Kapitel, 15 Termine mit Themen, Inhalten, Übungsvorschlägen und Anpassungshinweisen; bisher Termine 1–9 im 1. und 10–15 im 2. Semester | Verbindliche Struktur; Themen, Inhalte und Reihenfolge unverändert übernommen |
| Gewichtung der Einheiten, Lernziele, Einstiegsfragen, Zeitaufteilung, Selbststudium | Ausarbeitung in diesem Dokument | Didaktische Planung, anpassbar |

Die Anpassungshinweise der Gliederung sind Teil der Planung: PAL/GAL nur konzeptionell als Vorläufer von CPLD/FPGA, Hardwarebeschreibungssprachen nur als Konzept, Schwerpunkt CMOS statt TTL-Transistorschaltungen, Reflexionen nur phänomenologisch, ein Simulationswerkzeug ab Einheit 6 sowie die Arbeit mit dem Datenblatt eines 74HC00 in Einheit 14.

## Zeitmodell

- Präsenz: 60 UE × 45 min = 2700 min = 45 Zeitstunden.
- Die Nummern 1–15 der Einheiten entsprechen den Terminen der Gliederung. Die Einheiten sind unterschiedlich lang und werden nach Vorliegen des Stundenplans auf die tatsächlichen Termine verteilt; eine Einheit darf über eine Termingrenze reichen.
- Jede Einheit beginnt mit einer aktivierenden Einstiegsfrage (10 min einschließlich Denk- und Austauschphase). Die übrige Zeit teilt sich in Erarbeitung, aktive Übung in Präsenz sowie Besprechung und Fragen.
- Selbststudium: 90 h laut Modulhandbuch, Aufteilung siehe [Selbststudium](#selbststudium-90-h).

## Einheiten und Zeitbudget

| Nr. | Thema | UE | min | Einstieg | Erarbeitung | Übung | Besprechung | Selbststudium (h) |
|----:|-------|---:|----:|---------:|------------:|------:|------------:|------------------:|
| | **Kapitel 1: Grundlagen und kombinatorische Logik** | | | | | | | |
| 1 | Einführung & Zahlensysteme | 3 | 135 | 10 | 65 | 40 | 20 | 3 |
| 2 | Binäre Arithmetik & Codes | 5 | 225 | 10 | 85 | 95 | 35 | 5 |
| 3 | Fehlererkennung & Boolesche Algebra | 4 | 180 | 10 | 85 | 60 | 25 | 4 |
| 4 | Logische Funktionen & Normalformen | 4 | 180 | 10 | 75 | 65 | 30 | 4 |
| 5 | Systematische Vereinfachung | 5 | 225 | 10 | 70 | 110 | 35 | 5 |
| 6 | Kombinatorische Schaltungskomponenten I | 3 | 135 | 10 | 55 | 50 | 20 | 3 |
| 7 | Kombinatorische Schaltungskomponenten II | 4 | 180 | 10 | 75 | 65 | 30 | 4 |
| | *Summe Kapitel 1* | *28* | *1260* | | | | | *28* |
| | **Kapitel 2: Sequenzielle Logik (Schaltwerke)** | | | | | | | |
| 8 | Speicherelemente (Flip-Flops I) | 4 | 180 | 10 | 80 | 60 | 30 | 4 |
| 9 | Flip-Flops II & Zeitverhalten | 4 | 180 | 10 | 80 | 60 | 30 | 4 |
| 10 | Register & Zähler | 5 | 225 | 10 | 90 | 90 | 35 | 5 |
| 11 | Zustandsautomaten (FSM) I | 3 | 135 | 10 | 60 | 45 | 20 | 3 |
| 12 | Zustandsautomaten (FSM) II | 5 | 225 | 10 | 65 | 115 | 35 | 5 |
| | *Summe Kapitel 2* | *21* | *945* | | | | | *21* |
| | **Kapitel 3: Hardware, PLD und Systemaspekte** | | | | | | | |
| 13 | Programmierbare Logik | 3 | 135 | 10 | 65 | 40 | 20 | 3 |
| 14 | Schaltkreisfamilien & Pegel | 4 | 180 | 10 | 85 | 60 | 25 | 4 |
| 15 | Bussysteme & Abschluss | 4 | 180 | 10 | 60 | 40 | 70 | 4 |
| | *Summe Kapitel 3* | *11* | *495* | | | | | *11* |
| | **Gesamt** | **60** | **2700** | **150** | **1095** | **995** | **460** | **60** |

Die Besprechung in Einheit 15 umfasst rund 50 min für die Besprechung der Probeklausur und dient zugleich als Zeitpuffer. Die übrigen 30 h Selbststudium sind keiner einzelnen Einheit zugeordnet.

### Begründung der Gewichtung

Ausgangspunkt ist die gleichmäßige Verteilung von 4 UE je Einheit (60 UE / 15 Einheiten).

- Je 1 UE mehr erhalten die rechen- und entwurfsintensiven Einheiten 2 (Zweierkomplement), 5 (KV-Diagramm), 10 (Zähler) und 12 (Automatenentwurf). Die Gliederung nennt Zweierkomplement-Rechnung, KV-Diagramme und FSM-Entwurf ausdrücklich als typische Klausuraufgaben; der Synchronzähler-Entwurf ist das erste vollständige Schaltwerksbeispiel und bereitet Einheit 12 vor.
- Je 1 UE weniger erhalten Einheit 1 (Zahlensysteme sind teilweise aus der Schule bekannt; Umrechnungen werden in Einheit 2 fortlaufend geübt), Einheit 6 (kompakter Stoff; der Aufbau des 4-Bit-Addierers im Simulator wird im Selbststudium vertieft), Einheit 11 (Automatentheorie, deren Entwurfsübung in Einheit 12 fortgesetzt wird) und Einheit 13 (PAL/GAL laut Gliederung nur konzeptionell).

Kapitel 1 erhält damit 28 UE (47 %), Kapitel 2 21 UE (35 %) und Kapitel 3 11 UE (18 %). Kapitel 3 deckt etwa die Hälfte der Stichpunkte des Modulhandbuchs ab; die Gewichtung folgt den Reduktionshinweisen der Gliederung (TTL, PAL/GAL, Leitungstheorie). Soll die Hardwareseite mehr Gewicht erhalten, wären die Kürzungen in Kapitel 1 vorzunehmen, etwa bei Einheit 3 (CRC) oder Einheit 7.

## Abdeckung des Modulhandbuchs

| Inhalt laut Modulhandbuch | Einheit(en) | Hinweis |
|---------------------------|-------------|---------|
| Grundbegriffe, Quantisierung | 1 | |
| Binäre Zahlensysteme | 1, 2 | |
| Codes mit und ohne Fehlerkorrektur | 2, 3 | BCD, ASCII, Gray-Code, Parität, Hamming-Code, CRC als Konzept |
| Logische Verknüpfungen, Schaltalgebra | 3, 4 | |
| Rechenregeln | 3 | Axiome, De-Morgan-Regeln |
| Methoden des Entwurfs und der Vereinfachung | 4, 5 | |
| Anwendungen (Decoder, Multiplexer, etc.) | 6, 7 | |
| Speicherschaltungen, Schaltwerke | 8 | |
| Flip Flop und Register | 8, 9, 10 | |
| Entwurfstechniken für Schaltwerke | 10, 11, 12 | |
| Anwendung (Zähler, Teiler, etc.) | 10 | „Teiler“ steht nicht wörtlich in der Gliederung; die Einstiegsfrage zu Einheit 10 behandelt den Asynchronzähler als Frequenzteiler. |
| Programmierbare Logik (nur PLD); Einführung in PAL, GAL | 13 | |
| Rechnergestützter Entwurf | 6–12, 13 | Simulationsübungen ab Einheit 6; Entwurfsablauf heute als Ausblick in Einheit 13. Werkzeug noch festzulegen. |
| Schaltkreistechnik und -familien (TTL, CMOS) | 14, 15 | Schwerpunkt CMOS; TTL für historische Pegel und Open Collector |
| Pegel, Störspannungsabstand | 14 | |
| Übergangskennlinie | 14 | In der Gliederung als Funktion des CMOS-Inverters und Schwellwerte enthalten; bei der Ausarbeitung ausdrücklich benennen |
| Verlustleistung | 14 | |
| Zeitverhalten | 6, 9, 10, 14 | Ripple-Laufzeit, Setup/Hold, Laufzeiten im Asynchronzähler; Vorschlag: Gatterlaufzeit aus dem Datenblatt in Einheit 14 ablesen |
| Hinweise zum Einsatz in der Schaltung | 14, 15 | Datenblattarbeit, Fan-Out, Busanschaltung |
| Interfacetechniken, Bussysteme; Bustreiberschaltungen | 15 | |
| Abschlüsse, Reflexionen | 15 | Phänomenologisch mit Grobkonzept Wellenwiderstand |

Die Lehrform „Labor“ ist in der Gliederung nicht als eigener Termin vorgesehen. Vorschlag: Simulationsübungen in Präsenz und im begleiteten Selbststudium als Laboranteil nutzen (siehe [Offene Punkte](#offene-punkte-und-nötige-entscheidungen)).

## Einheiten im Detail

Die Inhalte und Übungsvorschläge stammen aus der Gliederung. Lernziele, Einstiegsfragen, Selbststudium und Prüfungsbezug sind ergänzende Planung. Die Einstiegsfragen werden in der jeweiligen Einheit gestellt, Antworten mit Begründung gesammelt und im Verlauf bzw. am Ende fachlich aufgelöst.

### Kapitel 1: Grundlagen und kombinatorische Logik

#### Einheit 1 – Einführung & Zahlensysteme

- **Umfang:** 3 UE (Einstieg 10 · Erarbeitung 65 · Übung 40 · Besprechung 20 min)
- **Voraussetzungen:** Schulmathematik (Potenzen, Logarithmen)
- **Inhalte:** Analog vs. Digital, Quantisierung, Abtastung (Nyquist grob), Dual-, Oktal-, Hexadezimalsystem, Umrechnungen
- **Lernziele:** Die Studierenden können
  - analoge und digitale Signale unterscheiden und für eine geforderte Auflösung die benötigte Bitanzahl sowie den maximalen Quantisierungsfehler berechnen;
  - natürliche Zahlen zwischen Dual-, Oktal-, Dezimal- und Hexadezimalsystem umrechnen.
- **Einstiegsfrage:** Ein digitales Thermometer zeigt Temperaturen von $-20\,^\circ\mathrm{C}$ bis $+50\,^\circ\mathrm{C}$ in Schritten von $0{,}5\,\mathrm{K}$ an. Wie viele verschiedene Anzeigewerte gibt es, und wie viele Ja/Nein-Speicherstellen braucht es mindestens?
  - Auflösung: $\frac{70\,\mathrm{K}}{0{,}5\,\mathrm{K}} + 1 = 141$ Werte; wegen $2^7 = 128 < 141 \le 256 = 2^8$ sind 8 Bit nötig. Unter der Annahme, dass auf den nächsten Anzeigewert gerundet wird, beträgt der maximale Quantisierungsfehler $\pm 0{,}25\,\mathrm{K}$.
  - Typische Fehlvorstellungen: 140 statt 141 Werte (Intervalle statt Stützstellen gezählt); $\log_2 141 \approx 7{,}14$ auf 7 Bit abgerundet.
- **Übung:** Konvertierung zwischen den Systemen von Hand, auch Dual ↔ Hexadezimal über Vierergruppen; Abschätzen von Quantisierungsfehlern. Verständnisprüfung mit neuer Situation: Bitanzahl und Fehler für einen anderen Sensorbereich bestimmen.
- **Prüfungsbezug:** Umrechnungen und Quantisierung als kurze Rechenteilaufgaben.

#### Einheit 2 – Binäre Arithmetik & Codes

- **Umfang:** 5 UE (Einstieg 10 · Erarbeitung 85 · Übung 95 · Besprechung 35 min)
- **Voraussetzungen:** Einheit 1
- **Inhalte:** Vorzeichenbehaftete Zahlen (Zweierkomplement), Addition, Subtraktion; Codes: BCD, ASCII
- **Lernziele:** Die Studierenden können
  - ganze Zahlen mit fester Bitbreite im Zweierkomplement darstellen, addieren und subtrahieren;
  - Übertrag und Überlauf unterscheiden und für vorzeichenlose bzw. vorzeichenbehaftete Interpretation beurteilen;
  - Dezimalziffern in BCD sowie Zeichen in ASCII codieren und decodieren.
- **Einstiegsfrage:** Ein vierstelliger mechanischer Kilometerzähler steht auf 0000. Das Fahrzeug fährt 1 km rückwärts. Was zeigt der Zähler an, und wie könnte man diese Anzeige als „minus 1“ deuten und damit weiterrechnen?
  - Auflösung: Anzeige 9999, weil der Zähler modulo $10^4$ rechnet. Deutet man 9999 als $-1$, liefert die gewöhnliche Addition richtige Ergebnisse (Zehnerkomplement); im Dualsystem mit 4 Bit entspricht dem 1111 als $-1$ im Zweierkomplement.
  - Typische Fehlvorstellung: Ein Vorzeichenbit vor dem Betrag genüge. Diese Darstellung hat zwei Nullen und erlaubt keine direkte Addition mit demselben Addierwerk.
- **Übung:** Rechnen im Zweierkomplement mit 4 und 8 Bit, Überlauf vs. Übertrag erkennen; BCD-Codierung. Bitbreite und Interpretation sind in jeder Aufgabe anzugeben.
- **Prüfungsbezug:** Zentraler Klausurinhalt laut Gliederung; im Selbststudium Aufgaben mit wechselnden Bitbreiten und ohne Zwischenschritte.

#### Einheit 3 – Fehlererkennung & Boolesche Algebra

- **Umfang:** 4 UE (Einstieg 10 · Erarbeitung 85 · Übung 60 · Besprechung 25 min)
- **Voraussetzungen:** Einheiten 1–2
- **Inhalte:** Gray-Code (wichtig für KV-Diagramme), Parität, Hamming-Distanz, CRC (Konzept); Axiome der Schaltalgebra, De-Morgan-Regeln
- **Lernziele:** Die Studierenden können
  - einen Gray-Code bilden und seinen Einsatz bei Positionsgebern begründen;
  - Paritätsbits berechnen und aus der minimalen Hamming-Distanz eines Codes ableiten, wie viele Bitfehler erkannt bzw. korrigiert werden können;
  - Ausdrücke mit den Axiomen der Schaltalgebra und den De-Morgan-Regeln umformen.
- **Einstiegsfrage:** Ein Drehgeber meldet seine Winkelposition über drei Schleifkontakte als Dualzahl. Was kann die Auswertung beim Übergang von Position 3 (011) zu Position 4 (100) kurzzeitig lesen, wenn die Kontakte nicht exakt gleichzeitig umschalten?
  - Auflösung: Alle drei Bits wechseln; je nach Schaltreihenfolge sind kurzzeitig beliebige andere Codewörter lesbar, etwa 111 (Position 7) oder 000. Beim Gray-Code ändert sich zwischen benachbarten Positionen genau ein Bit, sodass keine fremde Position entstehen kann.
  - Typische Fehlvorstellung: Mechanische Kontakte schalten gleichzeitig.
- **Übung:** Gray-Code-Rad zeichnen, Hamming-Code-Beispiel rechnen, Terme mit De Morgan vereinfachen.
- **Fachliche Festlegungen:** Gerade oder ungerade Parität ausdrücklich festlegen. Für den Hamming-Code Variante und Bitpositionen festlegen. Bei mehr als zwei Eingängen Paritätsfunktion und Genau-eins-Funktion unterscheiden ([Fachregeln Digitaltechnik](FACHREGELN.md#digitaltechnik)). CRC nur konzeptionell.
- **Prüfungsbezug:** Hamming-Distanz und Parität als Kurzaufgabe; De-Morgan-Umformungen als Teil von Entwurfsaufgaben.

#### Einheit 4 – Logische Funktionen & Normalformen

- **Umfang:** 4 UE (Einstieg 10 · Erarbeitung 75 · Übung 65 · Besprechung 30 min)
- **Voraussetzungen:** Einheit 3 (Schaltalgebra)
- **Inhalte:** DNF, KNF, Wahrheitstabellen, Gatter (AND, OR, NOT, NAND, NOR, XOR), NAND/NOR-Universalität
- **Lernziele:** Die Studierenden können
  - aus einer verbalen Spezifikation eine Wahrheitstabelle aufstellen und daraus DNF und KNF ableiten;
  - Gatterschaltungen mit Schaltzeichen nach IEC 60617 lesen und zeichnen;
  - eine gegebene Schaltung ausschließlich mit NAND- bzw. NOR-Gattern realisieren.
- **Einstiegsfrage:** Eine Treppenhausbeleuchtung lässt sich unten und oben schalten. Beschreiben Sie vollständig, wann die Lampe leuchtet.
  - Auflösung: Die Lampe leuchtet genau dann, wenn die beiden Schalterstellungen ungleich (bzw. je nach Festlegung der Stellungen gleich) sind; das ist die XOR- bzw. XNOR-Funktion. Die Beschreibung über die Stellungen ist vollständig, ohne die Bedienreihenfolge zu kennen.
  - Typische Fehlvorstellung: Beschreibung über Vorgänge („wenn man umschaltet“) statt über die aktuellen Eingangszustände. Das bereitet die spätere Unterscheidung von Schaltnetz und Schaltwerk vor.
- **Übung:** Wahrheitstabellen aus Textaufgaben erstellen; Schaltungen auf reine NAND-Logik umbauen. Gleichung, Tabelle und Schaltung über alle Eingangskombinationen gegeneinander prüfen.
- **Prüfungsbezug:** Text → Wahrheitstabelle als erster Schritt jeder Entwurfsaufgabe.

#### Einheit 5 – Systematische Vereinfachung

- **Umfang:** 5 UE (Einstieg 10 · Erarbeitung 70 · Übung 110 · Besprechung 35 min)
- **Voraussetzungen:** Einheiten 3 (Gray-Code) und 4
- **Inhalte:** KV-Diagramme (Karnaugh-Veitch) bis 4 Variablen, Bündelminimierung, Don't-Care-Zustände
- **Lernziele:** Die Studierenden können
  - Schaltfunktionen bis vier Variablen mit dem KV-Diagramm minimieren und als minimale disjunktive bzw. konjunktive Form angeben;
  - Don't-Care-Zustände begründet nutzen;
  - bei Funktionen mit mehreren Ausgängen gemeinsame Terme erkennen (Bündelminimierung).
- **Einstiegsfrage:** Für dieselbe Alarmfunktion liegen zwei Ausdrücke vor: $y_1 = \overline{a}\,\overline{b}\,c + \overline{a}\,b\,c + a\,\overline{b}\,c + a\,b\,c$ und $y_2 = c$. Beschreiben beide dieselbe Funktion? Wie würden Sie bei einer größeren Funktion sicher die kürzeste Form finden?
  - Auflösung: Ja, durch Ausklammern von $c$ ergibt sich $y_1 = c\,(\overline{a}\,\overline{b} + \overline{a}\,b + a\,\overline{b} + a\,b) = c$. Die algebraische Vereinfachung hängt von Geschick ab; das KV-Diagramm macht zusammenfassbare Terme systematisch sichtbar.
  - Typische Fehlvorstellung: Die längere Form sei „genauer“.
- **Übung:** Intensive Übung von der Textaufgabe zur Wahrheitstabelle, zum KV-Diagramm und zur minimalen Schaltung. Verwendete Don't-Care-Annahmen begründen, Ergebnis über alle Eingangskombinationen prüfen.
- **Prüfungsbezug:** Zentraler Klausurinhalt laut Gliederung; im Selbststudium Aufgabenserie mit Don't-Cares und mehreren Ausgängen.

#### Einheit 6 – Kombinatorische Schaltungskomponenten I

- **Umfang:** 3 UE (Einstieg 10 · Erarbeitung 55 · Übung 50 · Besprechung 20 min)
- **Voraussetzungen:** Einheiten 2 und 5
- **Inhalte:** Halbaddierer, Volladdierer, Ripple-Carry-Addierer, Komparatoren
- **Lernziele:** Die Studierenden können
  - Halb- und Volladdierer aus Wahrheitstabellen herleiten und zu einem n-Bit-Ripple-Carry-Addierer verschalten;
  - begründen, warum die Laufzeit eines Ripple-Carry-Addierers mit der Bitbreite wächst;
  - einen Komparator für kleine Bitbreiten analysieren bzw. entwerfen.
- **Einstiegsfrage:** Addieren Sie schriftlich 0110 + 0111. Welche Information muss von Stelle zu Stelle weitergegeben werden, und was folgt daraus für die Rechendauer bei 64 Bit?
  - Auflösung: Ergebnis 1101; der Übertrag wandert von Stelle zu Stelle. Im vereinfachten Modell mit gleicher Laufzeit je Stufe wächst die Rechendauer linear mit der Bitbreite.
  - Typische Fehlvorstellung: Alle Stellen sind gleichzeitig fertig.
- **Übung:** Aufbau eines 4-Bit-Addierers auf Papier oder im Simulator; Einführung des Simulationswerkzeugs (Gliederungshinweis zu Termin 6 oder 7). Die ideale Simulation zeigt die logische Funktion, nicht das reale Zeitverhalten.
- **Prüfungsbezug:** Herleitung des Volladdierers als Entwurfsaufgabe.

#### Einheit 7 – Kombinatorische Schaltungskomponenten II

- **Umfang:** 4 UE (Einstieg 10 · Erarbeitung 75 · Übung 65 · Besprechung 30 min)
- **Voraussetzungen:** Einheiten 4 und 5
- **Inhalte:** Multiplexer, Demultiplexer, Decoder/Encoder, 7-Segment-Ansteuerung
- **Lernziele:** Die Studierenden können
  - die Funktion von Multiplexer, Demultiplexer, Decoder und Encoder anhand von Wahrheitstabelle und Schaltung erklären;
  - eine gegebene Schaltfunktion mit einem Multiplexer realisieren;
  - die Ansteuerfunktion eines Segments einer 7-Segment-Anzeige mit Don't-Cares entwerfen.
- **Einstiegsfrage:** Eine Aufzuganzeige zeigt die Stockwerke 0–9 auf einer 7-Segment-Anzeige. Wie viele Eingangsleitungen braucht die Ansteuerung mindestens, und nach welcher Regel leuchtet das Segment unten links?
  - Auflösung: Mindestens 4 Leitungen (BCD). Das Segment unten links leuchtet bei den Ziffern 0, 2, 6 und 8; die Codes 1010–1111 kommen nicht vor und sind Don't-Cares (Bezug zu Einheit 5).
  - Typische Fehlvorstellung: Je Ziffer sei eine eigene Leitung nötig. Diese 1-aus-10-Codierung ist möglich, aber aufwendiger; die Umsetzung zwischen beiden Codes leisten Encoder und Decoder.
- **Übung:** Multiplexer als Funktionsgenerator nutzen.
- **Prüfungsbezug:** Realisierung einer Funktion mit Multiplexer als Klausuraufgabe.

### Kapitel 2: Sequenzielle Logik (Schaltwerke)

#### Einheit 8 – Speicherelemente (Flip-Flops I)

- **Umfang:** 4 UE (Einstieg 10 · Erarbeitung 80 · Übung 60 · Besprechung 30 min)
- **Voraussetzungen:** Einheit 4 (NAND, NOR)
- **Inhalte:** Rückkopplung, RS-Latch (NOR/NAND), zustandsgesteuert vs. flankengesteuert, das Taktproblem
- **Lernziele:** Die Studierenden können
  - das Speicherverhalten eines RS-Latches aus NOR- bzw. NAND-Gattern in einem Zeitablaufdiagramm herleiten, einschließlich der kritischen Eingangskombination;
  - zustandsgesteuerte Latches und flankengesteuerte Flip-Flops unterscheiden und das Taktproblem erklären;
  - die Wirkung eines prellenden Tasters auf ein Speicherelement analysieren.
- **Einstiegsfrage:** Ein Taster soll eine Lampe einschalten, ein zweiter sie ausschalten. Nach dem Loslassen beider Taster soll die Lampe ihren Zustand behalten. Lässt sich das mit den bisherigen Gattern ohne Rückführung bauen?
  - Auflösung: Nein. Bei losgelassenen Tastern sind die Eingänge gleich, der Ausgang soll aber je nach Vorgeschichte 0 oder 1 sein. Ein Schaltnetz hängt nur von den aktuellen Eingängen ab; erst die Rückkopplung ermöglicht Speicher und damit ein Schaltwerk.
  - Typische Fehlvorstellung: Mit genügend Gattern lasse sich jede Funktion als Schaltnetz bauen.
- **Übung:** Zeitablaufdiagramme zeichnen; Verhalten bei prellenden Tastern untersuchen.
- **Fachliche Festlegungen:** Anfangszustand, aktive Pegel der Eingänge und Darstellung vor bzw. nach einer Flanke angeben ([Fachregeln Digitaltechnik](FACHREGELN.md#digitaltechnik)). Zeitablaufdiagramme in den Materialien mit WaveDrom.
- **Prüfungsbezug:** Vervollständigen von Zeitablaufdiagrammen.

#### Einheit 9 – Flip-Flops II & Zeitverhalten

- **Umfang:** 4 UE (Einstieg 10 · Erarbeitung 80 · Übung 60 · Besprechung 30 min)
- **Voraussetzungen:** Einheit 8
- **Inhalte:** D-, JK-, T-Flip-Flop; Master-Slave-Prinzip (kurz); Setup- und Hold-Zeit
- **Lernziele:** Die Studierenden können
  - das Verhalten von D-, JK- und T-Flip-Flops aus Funktionstabellen bzw. charakteristischen Gleichungen in Zeitablaufdiagrammen bestimmen;
  - das Master-Slave-Prinzip als Weg zur Flankensteuerung erklären;
  - Setup- und Hold-Zeit in einem Zeitablaufdiagramm ablesen und Verletzungen erkennen.
- **Einstiegsfrage:** Ein zustandsgesteuertes D-Latch ist transparent, solange der Takt 1 ist, also die Hälfte der Zeit. Was speichert es, wenn sich D in dieser Phase mehrmals ändert? Was geschieht, wenn zwei solche Latches mit demselben Takt hintereinandergeschaltet werden?
  - Auflösung: Gespeichert wird der letzte Wert vor dem Ende der transparenten Phase. In der Kette laufen Daten während derselben Phase durch beide Latches; ein Schieberegister funktioniert so nicht. Flankensteuerung, etwa nach dem Master-Slave-Prinzip, löst das Problem.
  - Typische Fehlvorstellung: Ein Latch übernimmt genau einmal pro Takt einen Wert.
- **Übung:** Analyse von Zeitablaufdiagrammen; Verletzung von Setup-Zeiten erkennen. Metastabilität nur qualitativ als Folge einer Verletzung.
- **Prüfungsbezug:** Zeitablaufdiagramme mit mehreren Flip-Flop-Typen.

#### Einheit 10 – Register & Zähler

- **Umfang:** 5 UE (Einstieg 10 · Erarbeitung 90 · Übung 90 · Besprechung 35 min)
- **Voraussetzungen:** Einheiten 5 und 9
- **Inhalte:** Schieberegister (PISO, SIPO), Asynchronzähler (Ripple Counter), Synchronzähler
- **Lernziele:** Die Studierenden können
  - Aufbau und Zeitablauf von Schieberegistern (SIPO, PISO) beschreiben;
  - Asynchronzähler als Frequenzteiler analysieren und ihre Laufzeitprobleme (kurzzeitige Zwischenzustände) erklären;
  - einen synchronen Modulo-n-Zähler über Zustandstabelle, Ansteuergleichungen und KV-Diagramme entwerfen.
- **Einstiegsfrage:** Der Quarz einer Armbanduhr schwingt mit $32\,768\,\mathrm{Hz}$. Wie kann eine Schaltung daraus einen Sekundentakt gewinnen?
  - Auflösung: $32\,768 = 2^{15}$; 15 hintereinandergeschaltete Frequenzhalbierungen, etwa durch T-Flip-Flops in einem Asynchronzähler, liefern $1\,\mathrm{Hz}$.
  - Typische Fehlvorstellung: Die Frequenz sei zufällig gewählt. Die Zweierpotenz ermöglicht den einfachen Teiler.
- **Übung:** Entwurf eines Modulo-X-Zählers; Laufzeitprobleme beim Asynchronzähler analysieren; Zähler im Simulator aufbauen.
- **Fachliche Festlegungen:** Anfangszustand, Reset (synchron oder asynchron, aktive Polarität), aktive Taktflanke und Verhalten in nicht vorgesehenen Zuständen angeben.
- **Prüfungsbezug:** Synchronzähler-Entwurf als Entwurfsaufgabe.

#### Einheit 11 – Zustandsautomaten (FSM) I

- **Umfang:** 3 UE (Einstieg 10 · Erarbeitung 60 · Übung 45 · Besprechung 20 min)
- **Voraussetzungen:** Einheit 10
- **Inhalte:** Moore- vs. Mealy-Automaten; Zustandsdiagramme entwerfen
- **Lernziele:** Die Studierenden können
  - Moore- und Mealy-Automaten in Struktur und zeitlichem Verhalten der Ausgaben unterscheiden;
  - aus einer verbalen Spezifikation einen Zustandsgraphen mit Zuständen, Übergangsbedingungen und Ausgaben entwerfen.
- **Einstiegsfrage:** Ein Getränkeautomat nimmt 50-Cent- und 1-Euro-Münzen an und gibt bei 1,50 € ein Getränk aus. Was muss er sich merken, und wie viele verschiedene Situationen muss er unterscheiden?
  - Auflösung: Zu merken ist nur der bisher eingeworfene Betrag (0 €, 0,50 €, 1,00 €), nicht die Münzfolge. Wie viele Situationen es gibt, hängt von der Spezifikation ab, etwa vom Umgang mit Überzahlung; die Spezifikation muss daher präzisiert werden.
  - Typische Fehlvorstellung: Der Automat müsse die gesamte Münzfolge speichern.
- **Übung:** Vom Text („Getränkeautomat“) zum Zustandsgraphen; Unterschied Moore/Mealy herausarbeiten.
- **Prüfungsbezug:** Zustandsgraph aus Textspezifikation als erster Teil der Automatenaufgabe.

#### Einheit 12 – Zustandsautomaten (FSM) II

- **Umfang:** 5 UE (Einstieg 10 · Erarbeitung 65 · Übung 115 · Besprechung 35 min)
- **Voraussetzungen:** Einheiten 5, 9 und 11
- **Inhalte:** Systematischer Entwurf: Zustandstabelle → Zustandscodierung → Ansteuermatrix (KV) → Schaltung
- **Lernziele:** Die Studierenden können
  - einen Automaten systematisch von der Zustandstabelle über die Zustandscodierung und die Ansteuergleichungen bis zur Schaltung entwerfen;
  - den Entwurf anhand einer Eingabefolge im Zeitablaufdiagramm überprüfen.
- **Einstiegsfrage:** Ein elektronisches Schloss öffnet nach der Eingabefolge 1-0-1. Wie viele Zustände braucht die Steuerung? Öffnet es nach der Eingabe 1-1-0-1?
  - Auflösung: Als Mealy-Automat genügen drei Zustände (nichts erkannt, „1“ erkannt, „10“ erkannt), als Moore-Automat ist ein vierter Zustand für die Ausgabe „offen“ nötig. Bei 1-1-0-1 ist die zweite 1 wieder der Anfang der gesuchten Folge; ein korrekter Entwurf öffnet.
  - Typische Fehlvorstellung: Nach einer falschen Eingabe beginne man immer im Anfangszustand. Dann wird die überlappende Folge verpasst.
- **Übung:** Kompletter Entwurf eines kleinen Automaten, z. B. Ampelsteuerung oder Folgenerkennung. Zur Prüfungsvorbereitung zuletzt eine Aufgabe ohne vorgegebene Zwischenschritte.
- **Fachliche Festlegungen:** Takt, Reset, Anfangszustand und Umgang mit unbenutzten Zustandscodes festlegen.
- **Prüfungsbezug:** Zentraler Klausurinhalt laut Gliederung.

### Kapitel 3: Hardware, PLD und Systemaspekte

#### Einheit 13 – Programmierbare Logik

- **Umfang:** 3 UE (Einstieg 10 · Erarbeitung 65 · Übung 40 · Besprechung 20 min)
- **Voraussetzungen:** Einheiten 4 (DNF), 7 (Decoder) und 12
- **Inhalte:** Von ROM/PROM zu PAL/GAL (Struktur); CPLD und FPGA (LUT-Struktur); Ausblick: rechnergestützter Entwurf heute
- **Lernziele:** Die Studierenden können
  - ROM/PROM, PAL und GAL als UND-ODER-Strukturen mit festen bzw. programmierbaren Matrizen unterscheiden;
  - eine Schaltfunktion in DNF in eine PLD-Matrix eintragen;
  - den Aufbau von CPLD und FPGA mit Lookup-Tabellen erklären und den Ablauf des rechnergestützten Entwurfs skizzieren.
- **Einstiegsfrage:** Nach der Fertigung einer Platine mit 20 Logikbausteinen fällt ein Fehler in der Logik auf. Welche Möglichkeiten haben Sie, und wie könnte man Hardware „umprogrammierbar“ machen?
  - Auflösung: Ohne programmierbare Bausteine bleibt nur die Änderung der Platine. PLDs legen Verbindungen in programmierbaren Matrizen fest; FPGAs speichern Wahrheitstabellen in Lookup-Tabellen, ähnlich einem kleinen ROM.
  - Typische Fehlvorstellung: „Programmierbar“ bedeute, dass Befehle nacheinander ausgeführt werden. Programmiert wird hier die Schaltungsstruktur.
- **Übung:** Implementierung einer Logik in eine PLD-Matrix (Verbindungspunkte einzeichnen). PAL/GAL historisch-konzeptionell, Hardwarebeschreibungssprachen nur als Konzept.
- **Prüfungsbezug:** Eintragen einer Funktion in eine PLD-Matrix.

#### Einheit 14 – Schaltkreisfamilien & Pegel

- **Umfang:** 4 UE (Einstieg 10 · Erarbeitung 85 · Übung 60 · Besprechung 25 min)
- **Voraussetzungen:** Einheit 4; Grundlagen der Elektrotechnik (ohmsches Gesetz, Kondensator, elektrische Leistung), voraussichtlich aus dem parallel laufenden Grundlagenmodul (Annahme)
- **Inhalte:** Reale Gatter: CMOS-Inverter (Funktion und Verlustleistung), Pegel (High/Low, Schwellwerte), Störabstand
- **Lernziele:** Die Studierenden können
  - die Funktion eines CMOS-Inverters im Schaltermodell erklären und seine Übergangskennlinie interpretieren;
  - aus Datenblattwerten Störspannungsabstände berechnen und die Verträglichkeit zweier Logikbausteine beurteilen;
  - statische und dynamische Verlustleistung unterscheiden und die dynamische Verlustleistung mit dem Modell $P_\mathrm{dyn} = C_L\,V_{DD}^2\,f$ abschätzen ($C_L$: umgeladene Lastkapazität, $f$: Frequenz vollständiger Umladezyklen).
- **Einstiegsfrage:** Ein Logikausgang liefert „1“. Welche Spannung messen Sie – genau die Versorgungsspannung? Darf der Ausgang eines mit $3{,}3\,\mathrm{V}$ versorgten Bausteins den Eingang eines mit $5\,\mathrm{V}$ versorgten ansteuern?
  - Auflösung: Logikpegel sind Spannungsbereiche; der Ausgangspegel hängt von der Last ab. Ob die Ansteuerung zulässig ist, entscheidet der Vergleich des garantierten Ausgangspegels des Treibers mit dem geforderten Eingangspegel des Empfängers. Die Auflösung erfolgt mit konkreten Datenblattwerten; Bausteine und Dokumentversionen werden bei der Ausarbeitung festgelegt.
  - Typische Fehlvorstellung: „1“ bedeute eine feste Spannung, und gleiche Logikwerte seien automatisch verträglich.
- **Übung:** Berechnung von Störabständen; statische und dynamische Verlustleistung abschätzen; Datenblatt eines 74HC00 lesen ($V_{IL}$, $V_{IH}$, Fan-Out). Vorschlag zur Abdeckung „Zeitverhalten“: Gatterlaufzeit aus dem Datenblatt ablesen.
- **Fachliche Festlegungen:** Datenblätter mit Hersteller, Dokumentkennung und Version zitieren. Ideales Schaltermodell und reale Kennwerte unterscheiden. TTL nur für Pegel und Open Collector, keine internen TTL-Transistorschaltungen (Gliederungshinweis).
- **Prüfungsbezug:** Störabstands- und Verlustleistungsberechnung mit gegebenen Datenblattwerten.

#### Einheit 15 – Bussysteme & Abschluss

- **Umfang:** 4 UE (Einstieg 10 · Erarbeitung 60 · Übung 40 · Besprechung 70 min, davon etwa 50 min Probeklausur)
- **Voraussetzungen:** Einheit 14
- **Inhalte:** Open Collector, Tri-State, Bustreiber; Leitungseffekte: Reflexionen (Grobkonzept Wellenwiderstand) und Terminierung; Puffer und Prüfungsvorbereitung
- **Lernziele:** Die Studierenden können
  - Open-Collector- bzw. Open-Drain- und Tri-State-Ausgänge unterscheiden und begründen, warum gewöhnliche Gegentaktausgänge nicht parallel geschaltet werden dürfen;
  - eine Wired-AND-Verknüpfung mit Pull-up-Widerstand analysieren und den Widerstand innerhalb vorgegebener Grenzen dimensionieren;
  - Reflexionen auf Leitungen phänomenologisch erklären und einen zum Wellenwiderstand passenden Abschlusswiderstand wählen.
- **Einstiegsfrage:** Mehrere Baugruppen sollen über eine gemeinsame Leitung senden. Was passiert, wenn zwei gewöhnliche Gatterausgänge verbunden sind und der eine 0, der andere 1 ausgibt?
  - Auflösung: Über die leitenden Transistoren beider Ausgänge fließt ein Querstrom von der Versorgung nach Masse; der Pegel ist undefiniert und die Bausteine können Schaden nehmen. Abhilfe schaffen Open-Drain- bzw. Open-Collector-Ausgänge mit Pull-up-Widerstand oder Tri-State-Ausgänge mit Buszuteilung.
  - Typische Fehlvorstellung: Ein Wert „gewinne“ ohne Folgen, oder es stelle sich harmlos ein Mittelwert ein.
- **Übung:** Wired-AND/OR berechnen; Abschlusswiderstände dimensionieren; Probeklausur besprechen. Bei Zeitverzug der vorherigen Einheiten wird die Besprechung der Probeklausur gekürzt und die Musterlösung im Selbststudium bearbeitet.
- **Prüfungsbezug:** Pull-up-Dimensionierung als Rechenaufgabe; Busanschaltung als Begründungsaufgabe.

## Selbststudium (90 h)

| Anteil | Umfang | Inhalt |
|--------|-------:|--------|
| Nachbereitung und Übungsblätter | 60 h | 1 h je Präsenz-UE, Verteilung siehe Tabelle [Einheiten und Zeitbudget](#einheiten-und-zeitbudget) |
| Simulationsaufgaben | 10 h | 4-Bit-Addierer und Multiplexer (Einheiten 6–7), Zähler (Einheit 10), Automat (Einheit 12); im Rahmen des begleiteten Selbststudiums (laut Modulhandbuch bis 12 h) möglich |
| Probeklausur und Klausurvorbereitung | 20 h | Bearbeitung der Probeklausur vor Einheit 15; Wiederholung der zentralen Aufgabentypen |
| **Summe** | **90 h** | |

Die Aufteilung ist eine Planungsannahme und anhand tatsächlicher Bearbeitungszeiten zu kalibrieren.

## Prüfungsbezug

Laut Modulhandbuch wird das Modul mit einer benoteten Klausur von 120 min geprüft; zugelassene Hilfsmittel und die Gewichtung der Themen sind nicht festgelegt. Unter der Annahme, dass offene Rechen-, Entwurfs- und Analyseaufgaben überwiegen (die Gliederung nennt Zweierkomplement, KV-Diagramm und FSM-Entwurf als typische Klausuraufgaben), bereiten die Übungen auf folgende Aufgabentypen vor:

| Lernziel (README) | Einheiten | Aufgabentyp |
|-------------------|-----------|-------------|
| 1 Zahlendarstellung und Zweierkomplement | 1, 2 | Rechnen mit fester Bitbreite, Übertrag/Überlauf beurteilen |
| 2 Codes und Fehlererkennung | 2, 3 | Hamming-Distanz bestimmen, Paritäts- bzw. Hamming-Code anwenden |
| 3 Schaltfunktionen entwerfen und minimieren | 3–5 | Text → Wahrheitstabelle → KV-Diagramm → Schaltung |
| 4 Kombinatorische Komponenten | 6, 7 | Funktion mit Multiplexer realisieren, Addierer/Decoder analysieren |
| 5 Speicherelemente und Zeitverhalten | 8, 9 | Zeitablaufdiagramm vervollständigen, Setup-/Hold-Verletzung erkennen |
| 6 Zähler und Automaten entwerfen | 10–12 | Zustandsgraph, Zustandstabelle, Ansteuergleichungen, Schaltung |
| 7 Programmierbare Logik | 13 | PLD-Matrix belegen, Struktur erklären |
| 8 Reale Logikbausteine und Busse | 14, 15 | Störabstand, Verlustleistung, Pull-up-Widerstand berechnen; Busanschaltung begründen |

Zur Prüfungsvorbereitung nehmen die Hilfen innerhalb jeder Übungsfolge ab; Multiple-Choice-Fragen dienen nur der Begriffssicherung und ergänzen die offenen Aufgaben. Eine Probeklausur ist vorgesehen (Besprechung in Einheit 15).

## Begriffe

Die im Kurs bevorzugten Bezeichnungen und ihre Synonyme stehen im [Kursglossar](GLOSSAR.md). Die Gliederung und das Modulhandbuch verwenden teilweise unterschiedliche Bezeichnungen für dasselbe Konzept, etwa „Zeitablaufdiagramm“, „Impulsdiagramm“ und „Timing-Diagramm“ (Termine 8 und 9 bzw. Anpassungshinweise der Gliederung) oder „Störabstand“ (Gliederung) und „Störspannungsabstand“ (Modulhandbuch). Das Glossar ordnet diese Bezeichnungen einander zu.

## Offene Punkte und nötige Entscheidungen

1. Fassung bzw. Stand des Modulhandbuchs ergänzen.
2. Stundenplan: Anzahl und Länge der Termine; danach Zuordnung der Einheiten zu Terminen.
3. Zugelassene Hilfsmittel in der Klausur.
4. Simulationswerkzeug festlegen (Vorschläge der Gliederung: Logisim Evolution oder Digital) und entscheiden, ob begleitetes Selbststudium bzw. die Lehrform „Labor“ damit umgesetzt wird.
5. Zentrale Literaturreferenz und Ausgaben der Literatur aus dem Modulhandbuch festlegen; Fundstellen bei der Ausarbeitung der Einheiten ergänzen.
6. Logikbaustein und Datenblatt (Hersteller, Dokumentversion) für die Einheiten 14 und 15 festlegen.
7. Vorkenntnisse aus Grundlagen der Elektrotechnik für die Einheiten 14 und 15 mit dem parallel laufenden Modul abstimmen. Durch die Verlagerung ins 1. Semester liegen diese Einheiten früher als bisher; der CMOS-Inverter wird deshalb im Schaltermodell ohne Transistorkennlinien behandelt.
8. Gewichtung von Kapitel 3 (11 UE) bestätigen oder zulasten von Kapitel 1 erhöhen.
