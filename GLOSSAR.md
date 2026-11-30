# Kursglossar

Dieses Glossar hält die im konkreten Kurs verwendeten Begriffe und ihre Bedeutung
fest. Es ergänzt die [Terminologieregeln](AGENTS.md#präzise-terminologie).
Übernehmen Sie nur Einträge, die zum Kurskontext in [README.md](README.md) passen.
Die Einträge unten gelten für Digitaltechnik (T4EIT1010); die Einführungsstellen
beziehen sich auf die geplanten Termine im [Kursplan](KURSPLAN.md).

## Pflege im konkreten Kurs

- Dokumentieren Sie je Eintrag den bevorzugten Begriff, Bedeutung und Kontext,
  zulässige Synonyme bzw. englische Namen und gegebenenfalls die Zuordnung zu
  Pseudocode oder einer konkreten API mit Sprache und Version.
- Ergänzen Sie die Stelle der Einführung, etwa Einheit und Folientitel, sowie
  eine geprüfte fachliche Fundstelle. Erfinden Sie keine bereits erfolgte
  Einführung oder Quellenangabe.
- Verwenden Sie die festgelegte Bezeichnung in Folien, Notizen, Aufgaben,
  Musterlösungen, Quizfragen und Codeerläuterungen. Erklären Sie benötigte
  abweichende Namen bei der Einführung und halten Sie ihre Zuordnung hier fest.
- Erhalten Sie tatsächliche API-Namen und unterscheiden Sie abweichende
  Bedeutungen. Ein Glossareintrag rechtfertigt keine pauschale Umbenennung von
  Code oder fachlich unterschiedlichen Konzepten.

## Digitaltechnik (T4EIT1010)

Für ausgearbeitete Termine nennt „Einführung“ Termin und Folientitel, für die
übrigen den geplanten Termin. Ergänzen Sie bei der Ausarbeitung den Folientitel
und eine geprüfte Fundstelle in der zentralen Literatur: Fricke, *Digitaltechnik*, 11. Auflage
2026, bzw. Gehrke/Winzker, *Digitaltechnik*, 8. Auflage 2022. Die Angaben zu
Fricke und Gehrke/Winzker in der Tabelle stammen aus den Kapiteltiteln der
Inhaltsverzeichnisse.

### Signale und Zahlendarstellung

| Bevorzugter Begriff | Bedeutung und Kontext | Zulässige Synonyme bzw. englische Bezeichnung | Einführung |
|--------------------|----------------------|----------------------------------------------|-----------|
| Abtastung | Erfassen der Signalwerte zu festen Zeitpunkten im Abstand $T_\mathrm{s}$; macht ein Signal zeitdiskret. | engl. sampling | Termin 1, „Zeit und Wert: zwei unabhängige Schritte“ |
| Abtastfrequenz | Anzahl der Abtastwerte pro Sekunde, $f_\mathrm{s} = 1/T_\mathrm{s}$. | Abtastrate; engl. sampling frequency, sampling rate | Termin 1, „Abtasten: Werte zu festen Zeitpunkten“ |
| Aliasing | Ein Signalanteil oberhalb von $f_\mathrm{s}/2$ erscheint nach der Abtastung als Anteil mit niedrigerer Frequenz. | engl. aliasing | Termin 1, „Wie oft muss man abtasten?“ |
| Quantisierung | Zuordnung eines Werts zu einer von endlich vielen Stufen; macht ein Signal wertdiskret. Im Kurs wird auf die nächstgelegene Stufe gerundet, sofern nichts anderes angegeben ist; ein Wert genau in der Mitte zwischen zwei Stufen wird aufgerundet. | engl. quantization | Termin 1, „Zeit und Wert: zwei unabhängige Schritte“ |
| Stufenbreite | Abstand $\Delta$ zweier benachbarter Quantisierungsstufen. Im Kursmodell gilt $N = (x_\mathrm{max} - x_\mathrm{min})/\Delta + 1$, sofern der Bereich ein ganzzahliges Vielfaches von $\Delta$ ist. | Auflösung (im Kurs nur in diesem Sinn); engl. quantization step. Datenblätter von A/D-Umsetzern nennen die Stufenbreite oft LSB und definieren sie teils als Referenzspannung geteilt durch $2^n$; „Auflösung“ bezeichnet dort meist die Bitzahl, etwa „12 Bit Auflösung“. | Termin 1, „Quantisieren: endlich viele Werte“ |
| Quantisierungsfehler | Abweichung $e = x_\mathrm{q} - x$ zwischen quantisiertem und tatsächlichem Wert; bei Rundung $\lvert e \rvert \le \Delta/2$. | engl. quantization error | Termin 1, „Der Quantisierungsfehler“ |
| Logikpegel | Spannungsbereich L (low) oder H (high), dem ein Signal zugeordnet wird; vom logischen Zustand 0 oder 1 zu unterscheiden. | Pegel; engl. logic level | Termin 1, „Vom Pegel zum Bit“; vertieft in Termin 14 |
| Positive Logik | Zuordnung L-Pegel ↦ 0 und H-Pegel ↦ 1; im Kurs Standard. | engl. positive logic | Termin 1, „Vom Pegel zum Bit“ |
| Wortbreite | Anzahl der Bits, die ein System gemeinsam verarbeitet oder in der ein Wert gespeichert wird. | Bitbreite (für einen einzelnen Wert); engl. word width | Termin 1, „Bit, Byte und Wort“ |
| Dualsystem | Stellenwertsystem zur Basis 2 mit den Ziffern 0 und 1; eine Dualzahl ist eine Zahl in diesem System. | Binärsystem, Binärzahl; engl. binary number system. „Binär“ bezeichnet im Kurs allgemein zweiwertige Größen. | Termin 1, „Das Dualsystem“ |
| Hexadezimalsystem | Stellenwertsystem zur Basis 16 mit den Ziffern 0–9 und A–F; eine Ziffer entspricht 4 Bit. Kennzeichnung mit Index 16 oder Präfix `0x`. | Sedezimalsystem; engl. hexadecimal | Termin 1, „Warum oktal und hexadezimal?“ |
| Binärvorsatz | Vorsätze Ki, Mi, Gi für $2^{10}$, $2^{20}$, $2^{30}$ nach IEC 80000-13:2025; nicht mit den SI-Vorsätzen k, M, G für Zehnerpotenzen verwechseln. | engl. binary prefix | Termin 1, „Binäre Vorsätze: Kibi statt Kilo“ |

### Schaltungsarten und Speicherelemente

| Bevorzugter Begriff | Bedeutung und Kontext | Zulässige Synonyme bzw. englische Bezeichnung | Einführung |
|--------------------|----------------------|----------------------------------------------|-----------|
| Schaltnetz | Digitale Schaltung ohne Speicher; die Ausgänge hängen nur von den aktuellen Eingängen ab. | kombinatorische Schaltung (Gehrke/Winzker, Kapitel „Kombinatorische Schaltungen“), kombinatorische Logik (Gliederung); engl. combinational logic | Termin 4 |
| Schaltwerk | Digitale Schaltung mit Speicherelementen; die Ausgänge hängen auch vom gespeicherten Zustand und damit von der Vorgeschichte ab. | sequenzielle Schaltung (Gehrke/Winzker, Kapitel „Sequenzielle Schaltungen“), sequenzielle Logik (Gliederung); engl. sequential logic. Fricke unterscheidet asynchrone und synchrone Schaltwerke. | Termin 8 |
| Zustandsautomat | Modell eines Schaltwerks aus Zuständen, Übergängen und Ausgaben, als Moore- oder Mealy-Automat. Das Schaltwerk ist eine Realisierung des Automaten. | Automat, endlicher Automat; engl. finite state machine (FSM) | Termin 11 |
| Latch | Zustandsgesteuertes Speicherelement: Solange der Steuereingang aktiv ist, folgt der Ausgang dem Eingang (transparent). | engl. latch. Teile der Literatur sprechen auch hier von einem Flipflop (etwa „RS-Flipflop“); im Kurs heißt das zustandsgesteuerte Element Latch. | Termin 8 |
| Flip-Flop | Flankengesteuertes Speicherelement: Es übernimmt den Eingangswert nur an der aktiven Taktflanke. | Schreibweisen Flipflop, Flip Flop (Modulhandbuch); engl. flip-flop. Schreibweise der zentralen Literatur bei der Ausarbeitung prüfen und gegebenenfalls angleichen. | Termin 8, Typen in Termin 9 |
| Zeitablaufdiagramm | Darstellung der Signalverläufe einer Schaltung über der Zeit. | Impulsdiagramm (Gliederung, Termin 8), Timing-Diagramm (Gliederung, Termin 9); engl. timing diagram | Termin 8 |

### Zahlendarstellung, Codes und Entwurf

| Bevorzugter Begriff | Bedeutung und Kontext | Zulässige Synonyme bzw. englische Bezeichnung | Einführung |
|--------------------|----------------------|----------------------------------------------|-----------|
| Vorzeichen-Betrag-Darstellung | Darstellung ganzer Zahlen, bei der das MSB das Vorzeichen (0 positiv, 1 negativ) und die übrigen Bits den Betrag angeben; Wertebereich $-(2^{n-1}-1)$ bis $2^{n-1}-1$ mit zwei Nullen. Im Kurs nur als Abgrenzung zum Zweierkomplement. | engl. sign-magnitude representation | Termin 2, „Erste Idee: Vorzeichen und Betrag“ |
| Zweierkomplement | Darstellung ganzer Zahlen mit fester Bitbreite $n$: $-x$ mit $0 < x \le 2^{n-1}$ wird durch das Bitmuster von $2^n - x$ dargestellt; gleichwertig hat das MSB das Gewicht $-2^{n-1}$. Wertebereich $-2^{n-1}$ bis $2^{n-1}-1$. Negieren durch Invertieren aller Bits und Addieren von 1. | engl. two's complement | Termin 2, „Das Zweierkomplement“ |
| Einerkomplement | Bitweise invertiertes Bitmuster $\overline{x}$; im Kurs nur als Zwischenschritt beim Negieren im Zweierkomplement, nicht als eigene Zahlendarstellung. | engl. ones' complement | Termin 2, „Negieren: invertieren und 1 addieren“ |
| Vorzeichenerweiterung | Erweitern einer Zahl im Zweierkomplement auf eine größere Wortbreite durch Kopieren des MSB in alle neuen Stellen; der Wert bleibt erhalten. Vorzeichenlose Zahlen werden dagegen mit Nullen aufgefüllt. | engl. sign extension | Termin 2, „Vorzeichenerweiterung“ |
| Übertrag | Bit, das bei der Addition in die nächsthöhere Stelle bzw. aus der höchsten Stelle heraus weitergegeben wird; der Übertrag aus der höchsten Stelle heißt im Kurs $C$ (Übertragsflag). Bei vorzeichenloser Addition zeigt $C = 1$ eine Bereichsüberschreitung an. Bei der Subtraktion als $a + \overline{b} + 1$ zeigt $C = 0$ das Borgen an; wie ein Prozessor dieses Bit nach einer Subtraktion ablegt, regelt seine Befehlssatzbeschreibung. | engl. carry; Borgen engl. borrow | Termin 2, „Feste Wortbreite: Rechnen im Kreis“; vertieft in „Übertrag aus der höchsten Stelle“ und „Übertrag beim Subtrahieren“ |
| Überlauf | Das Ergebnis liegt bei vorzeichenbehafteter Interpretation im Zweierkomplement außerhalb des mit der festen Bitbreite darstellbaren Bereichs; im Kurs $V$ (Überlaufflag). Bei der Addition erkennbar an gleichen Vorzeichen der Summanden und abweichendem Vorzeichen der Summe, bei der Subtraktion $a - b$ an verschiedenen Vorzeichen von $a$ und $b$ und einem Ergebnis mit anderem Vorzeichen als $a$; in beiden Fällen gleichwertig $c_n \ne c_{n-1}$ im Addierwerk. Nicht mit dem Übertrag gleichsetzen. | engl. overflow | Termin 2, „Der Zahlenkreis im Zweierkomplement“; vertieft in „Überlauf im Zweierkomplement“ und „Überlauf erkennen“ |
| Code | Vorschrift, die jedem Zeichen eines Zeichenvorrats umkehrbar eindeutig ein Codewort zuordnet. | engl. code; „Codierung“ bezeichnet im Kurs den Vorgang des Codierens | Termin 2, „Was ist ein Code?“ |
| Codewort | Bitmuster, das ein Code einem Zeichen zuordnet; bei BCD eine Tetrade, bei ASCII 7 Bit. Mehrstellige Dezimalzahlen bestehen in BCD aus mehreren Codewörtern und heißen im Kurs BCD-Darstellung bzw. BCD-Wert. | engl. code word | Termin 2, „Was ist ein Code?“ |
| Tetrade | Gruppe von vier Bit, etwa eine Hexadezimalziffer oder eine BCD-Ziffer. | Nibble; engl. nibble | Termin 2, „BCD: Dezimalziffern einzeln codieren“ |
| BCD-Code | Codierung jeder Dezimalziffer einzeln als 4-Bit-Dualzahl (Tetrade) mit den Gewichten 8, 4, 2, 1; zwei Ziffern pro Byte heißen gepackte BCD-Darstellung. Eine BCD-Darstellung ist gültig, wenn sie keine Pseudotetrade enthält. | binär codierte Dezimalziffer, 8421-Code; engl. binary-coded decimal (BCD) | Termin 2, „BCD: Dezimalziffern einzeln codieren“ |
| Pseudotetrade | Tetrade 1010 bis 1111, die im BCD-Code keiner Dezimalziffer entspricht und in gültigen BCD-Werten nicht vorkommt. | – | Termin 2, „Pseudotetraden“ |
| ASCII | 7-Bit-Code für 128 Zeichen nach ANSI X3.4-1986 (heute INCITS 4-1986) bzw. der internationalen Referenzversion (IRV) von ISO/IEC 646:1991; Normtexte im Kurs nicht im Volltext geprüft: Steuerzeichen `0x00`–`0x1F` und `0x7F`, Ziffern ab `0x30`, Großbuchstaben ab `0x41`, Kleinbuchstaben ab `0x61`. | American Standard Code for Information Interchange | Termin 2, „ASCII: 7 Bit für Zeichen“ |
| Zeichencodierung | Vorschrift, wie Zeichen bzw. ihre Nummern (Codepunkte) als Bytefolge gespeichert werden, etwa ASCII, ISO 8859-1 oder UTF-8. | engl. character encoding | Termin 2, „Ausblick: Unicode und UTF-8“ |
| Hamming-Distanz | Anzahl der Bitstellen, in denen sich zwei Codewörter gleicher Länge unterscheiden. Die minimale Hamming-Distanz eines Codes bestimmt, wie viele Bitfehler erkannt bzw. korrigiert werden können. | engl. Hamming distance | Termin 3 |
| KV-Diagramm | Karnaugh-Veitch-Diagramm: tabellarische Darstellung einer Schaltfunktion, deren Felder so angeordnet sind, dass sich benachbarte Felder in genau einer Variablen unterscheiden. | Karnaugh-Diagramm; engl. Karnaugh map | Termin 5 |
| Don't-Care | Eingangskombination, deren Ausgangswert nicht festgelegt ist, weil sie nicht auftritt oder ihr Ausgang ohne Bedeutung ist. Der Wert darf bei der Minimierung frei gewählt werden. | engl. don't care; Kennzeichnung im KV-Diagramm mit X | Termin 5 |

### Reale Logikbausteine und Busse

| Bevorzugter Begriff | Bedeutung und Kontext | Zulässige Synonyme bzw. englische Bezeichnung | Einführung |
|--------------------|----------------------|----------------------------------------------|-----------|
| Übergangskennlinie | Statische Ausgangsspannung eines Gatters in Abhängigkeit von seiner Eingangsspannung. | Übertragungskennlinie; engl. voltage transfer characteristic | Termin 14 |
| Störspannungsabstand | Spannungsreserve zwischen garantiertem Ausgangspegel des Treibers und gefordertem Eingangspegel des Empfängers, getrennt für Low und High: $\mathrm{NM}_L = V_{IL,\max} - V_{OL,\max}$, $\mathrm{NM}_H = V_{OH,\min} - V_{IH,\min}$. | Störabstand (Gliederung); engl. noise margin | Termin 14 |
| Open-Drain-Ausgang | Ausgang, der die Leitung nur aktiv auf Low zieht; den High-Pegel stellt ein externer Pull-up-Widerstand her. Bei bipolaren Bausteinen (TTL) heißt die entsprechende Stufe Open-Collector-Ausgang. | Open Collector (Gliederung, bei TTL); engl. open drain, open collector | Termin 15 |
| Tri-State-Ausgang | Ausgang mit den Zuständen Low, High und hochohmig (Z), sodass mehrere Ausgänge an einer Busleitung betrieben werden können, von denen jeweils höchstens einer aktiv ist. | Three-State-Ausgang; engl. tri-state output, three-state output | Termin 15 |

Spannungsbezeichnungen wie $V_{IL}$ und $V_{OH}$ folgen der Schreibweise in
Datenblättern. Deutschsprachige Lehrbücher schreiben teilweise $U$ statt $V$;
ordnen Sie diese Schreibweise bei der Einführung ausdrücklich zu.
