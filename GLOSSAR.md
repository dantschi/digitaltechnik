# Kursglossar

Dieses Glossar hält die im konkreten Kurs verwendeten Begriffe und ihre Bedeutung
fest. Es ergänzt die [Terminologieregeln](AGENTS.md#präzise-terminologie).
Übernehmen Sie nur Einträge, die zum Kurskontext in [README.md](README.md) passen.
Die Einträge unten gelten für Digitaltechnik (T4EIT1010); die Einführungsstellen
beziehen sich auf die geplanten Einheiten im [Kursplan](KURSPLAN.md).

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

Die Einheiten sind noch nicht ausgearbeitet; „Einführung“ nennt die geplante
Einheit. Ergänzen Sie bei der Ausarbeitung den Folientitel und eine geprüfte
Fundstelle in der Kursliteratur.

### Schaltungsarten und Speicherelemente

| Bevorzugter Begriff | Bedeutung und Kontext | Zulässige Synonyme bzw. englische Bezeichnung | Einführung |
|--------------------|----------------------|----------------------------------------------|-----------|
| Schaltnetz | Digitale Schaltung ohne Speicher; die Ausgänge hängen nur von den aktuellen Eingängen ab. | kombinatorische Schaltung, kombinatorische Logik (Gliederung); engl. combinational logic | Einheit 4 |
| Schaltwerk | Digitale Schaltung mit Speicherelementen; die Ausgänge hängen auch vom gespeicherten Zustand und damit von der Vorgeschichte ab. | sequenzielle Schaltung, sequenzielle Logik (Gliederung); engl. sequential logic | Einheit 8 |
| Zustandsautomat | Modell eines Schaltwerks aus Zuständen, Übergängen und Ausgaben, als Moore- oder Mealy-Automat. Das Schaltwerk ist eine Realisierung des Automaten. | Automat; engl. finite state machine (FSM) | Einheit 11 |
| Latch | Zustandsgesteuertes Speicherelement: Solange der Steuereingang aktiv ist, folgt der Ausgang dem Eingang (transparent). | engl. latch. Teile der Literatur sprechen auch hier von einem Flipflop (etwa „RS-Flipflop“); im Kurs heißt das zustandsgesteuerte Element Latch. | Einheit 8 |
| Flip-Flop | Flankengesteuertes Speicherelement: Es übernimmt den Eingangswert nur an der aktiven Taktflanke. | Schreibweisen Flipflop, Flip Flop (Modulhandbuch); engl. flip-flop | Einheit 8, Typen in Einheit 9 |
| Zeitablaufdiagramm | Darstellung der Signalverläufe einer Schaltung über der Zeit. | Impulsdiagramm (Gliederung, Termin 8), Timing-Diagramm (Gliederung, Termin 9); engl. timing diagram | Einheit 8 |

### Zahlendarstellung, Codes und Entwurf

| Bevorzugter Begriff | Bedeutung und Kontext | Zulässige Synonyme bzw. englische Bezeichnung | Einführung |
|--------------------|----------------------|----------------------------------------------|-----------|
| Zweierkomplement | Darstellung ganzer Zahlen mit fester Bitbreite $n$ und dem Wertebereich $-2^{n-1}$ bis $2^{n-1}-1$. | engl. two's complement | Einheit 2 |
| Übertrag | Bit, das bei der Addition in die nächsthöhere Stelle bzw. aus der höchsten Stelle heraus weitergegeben wird. Bei vorzeichenloser Interpretation zeigt ein Übertrag aus der höchsten Stelle eine Bereichsüberschreitung an. | engl. carry | Einheit 2 |
| Überlauf | Das Ergebnis liegt bei vorzeichenbehafteter Interpretation im Zweierkomplement außerhalb des mit der festen Bitbreite darstellbaren Bereichs. Nicht mit dem Übertrag gleichsetzen. | engl. overflow | Einheit 2 |
| Hamming-Distanz | Anzahl der Bitstellen, in denen sich zwei Codewörter gleicher Länge unterscheiden. Die minimale Hamming-Distanz eines Codes bestimmt, wie viele Bitfehler erkannt bzw. korrigiert werden können. | engl. Hamming distance | Einheit 3 |
| KV-Diagramm | Karnaugh-Veitch-Diagramm: tabellarische Darstellung einer Schaltfunktion, deren Felder so angeordnet sind, dass sich benachbarte Felder in genau einer Variablen unterscheiden. | Karnaugh-Diagramm; engl. Karnaugh map | Einheit 5 |
| Don't-Care | Eingangskombination, deren Ausgangswert nicht festgelegt ist, weil sie nicht auftritt oder ihr Ausgang ohne Bedeutung ist. Der Wert darf bei der Minimierung frei gewählt werden. | engl. don't care; Kennzeichnung im KV-Diagramm mit X | Einheit 5 |

### Reale Logikbausteine und Busse

| Bevorzugter Begriff | Bedeutung und Kontext | Zulässige Synonyme bzw. englische Bezeichnung | Einführung |
|--------------------|----------------------|----------------------------------------------|-----------|
| Übergangskennlinie | Statische Ausgangsspannung eines Gatters in Abhängigkeit von seiner Eingangsspannung. | Übertragungskennlinie; engl. voltage transfer characteristic | Einheit 14 |
| Störspannungsabstand | Spannungsreserve zwischen garantiertem Ausgangspegel des Treibers und gefordertem Eingangspegel des Empfängers, getrennt für Low und High: $\mathrm{NM}_L = V_{IL,\max} - V_{OL,\max}$, $\mathrm{NM}_H = V_{OH,\min} - V_{IH,\min}$. | Störabstand (Gliederung); engl. noise margin | Einheit 14 |
| Open-Drain-Ausgang | Ausgang, der die Leitung nur aktiv auf Low zieht; den High-Pegel stellt ein externer Pull-up-Widerstand her. Bei bipolaren Bausteinen (TTL) heißt die entsprechende Stufe Open-Collector-Ausgang. | Open Collector (Gliederung, bei TTL); engl. open drain, open collector | Einheit 15 |
| Tri-State-Ausgang | Ausgang mit den Zuständen Low, High und hochohmig (Z), sodass mehrere Ausgänge an einer Busleitung betrieben werden können, von denen jeweils höchstens einer aktiv ist. | Three-State-Ausgang; engl. tri-state output, three-state output | Einheit 15 |

Spannungsbezeichnungen wie $V_{IL}$ und $V_{OH}$ folgen der Schreibweise in
Datenblättern. Deutschsprachige Lehrbücher schreiben teilweise $U$ statt $V$;
ordnen Sie diese Schreibweise bei der Einführung ausdrücklich zu.
