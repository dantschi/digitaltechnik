# Quizfragen für quizacademy

Diese Regeln ergänzen die [zentralen Projektregeln](../AGENTS.md).

Gilt beim Erstellen und Überarbeiten von CSV-Dateien in `quizacademy/` (`quizacademy/**/*.csv`). Zielgruppe: Bachelor EIT, DHBW Stuttgart, mit den im Kurskontext dokumentierten Vorkenntnissen. Fragen, Antwortoptionen und Erläuterungen müssen auf den behandelten Konzepten und Lernzielen der zugehörigen Vorlesung beruhen. Falsche Optionen dürfen gezielt falsche Kombinationen oder Verallgemeinerungen dieser Konzepte enthalten; unbekanntes Zusatzwissen darf nicht über die Lösung entscheiden. Keine Messwerte, APIs oder Hardwareläufe erfinden. Rechenfragen mit ausdrücklich angegebenen didaktischen Ausgangsdaten sind erlaubt; Ergebnisse müssen rechnerisch geprüft sein.

## Syntax nicht ändern

Semikolon, eine Kopfzeile, genau vier Optionen, genau eine richtige Antwort:

```text
Frage;Typ;Antwort 1;Korrekt 1;Antwort 2;Korrekt 2;Antwort 3;Korrekt 3;Antwort 4;Korrekt 4;Erläuterung
```

`Typ` bleibt `Multiple Choice`. Korrektheit nur `correct` oder `incorrect`. Kein Semikolon in Frage, Antwort oder Erläuterung. Spalten weder ergänzen noch umbenennen. Bestehende Dateien behalten ihre Fragenzahl, sofern nicht ausdrücklich anders verlangt.

QuizAcademy zeigt manchen Text nicht so an, wie er in der CSV-Datei steht:

- Führende, abschließende und mehrfache Leerzeichen sowie Tabulatoren übernimmt QuizAcademy nicht. Kommt es auf Leerzeichen an, etwa bei Feldbreiten in `printf`, schreibe jedes als `␣` (U+2423) und erkläre das Zeichen in der Frage, zum Beispiel `|␣␣-2.5|` mit dem Zusatz „(␣ steht für ein Leerzeichen)“.
- Zwei aufeinanderfolgende senkrechte Striche zeigt QuizAcademy nicht an. Schreibe das logische ODER als `‖` (U+2016) und ergänze in der Frage „(‖ steht für das logische ODER)“; in Erläuterungen genügt das Wort ODER.
- Trenne Listen von Dezimalzahlen nicht mit Kommas, weil das Dezimalkomma sie mehrdeutig macht. Schreibe etwa „17,5 → 19 → 20,5 °C“ für eine Messwertfolge oder die Einheit an jeden Wert.

Der [Formatvalidator](../.agents/skills/quiz-erstellen/scripts/validate_quiz.py) meldet Leerzeichen, Tabulatoren und `||`; Listen von Dezimalzahlen sind beim Lesen zu prüfen.

## Schwierigkeit

Wende die zentralen Regeln zu [Verständnis, Transfer und Prüfungsvorbereitung](../AGENTS.md#verständnis-transfer-und-prüfungsvorbereitung) an. Lege für jede Frage Lernziel und erforderliche eigenständige Denkleistung fest. Begriffsfragen bleiben für grundlegende Lernziele zulässig. Prüfe bei Anwendungs- und Transferzielen, ob die Frage mehr als das Wiederfinden einer Folienaussage verlangt: Auch eine Paraphrase oder ein bloßer Zahlen- bzw. Synonymwechsel kann dieselbe Routine abfragen.

Nutze dafür neue, mit dem eingeführten Wissen lösbare Situationen, etwa einen Ablauf herleiten, einen Fehler diagnostizieren, eine geänderte Bedingung beurteilen oder eine Begründung auswählen. Mögliche Unterscheidungen sind notwendige gegen hinreichende Aussage, zwei ähnlich benannte Größen oder erlaubter Sonderfall gegen verbotene Verallgemeinerung. Behalte die eingeführte Terminologie gemäß [Kursglossar](../GLOSSAR.md) bei; neue Benennungen erzeugen keinen fachlichen Transfer. Falsche Optionen bilden typische Fehlvorstellungen aus derselben Vorlesung ab, keine absurden Außenseiter.

Plane im Fragensatz wenige passende Einstiegsfragen und einen Schwerpunkt auf selbstständiger Anwendung und Analyse, soweit dies den Lernzielen entspricht. Kennzeichne gegebenenfalls weiterführende Vertiefungen. Verwende keine starre Quote; erhalte bei Überarbeitungen die beauftragte Struktur und Fragenzahl.

Schätze den Anspruch anhand von Vorwissen, Denk- und Rechenschritten, verfügbaren Hilfen und Bearbeitungszeit begründet ein. Zusätzliche Rechenlast, komplizierte Formulierungen und Fangfragen ersetzen keine fachliche Denkleistung. Nutze vorhandene studentische Rückmeldungen und Bearbeitungszeiten zur Kalibrierung; ohne solche Daten bleibt die Schwierigkeit eine begründete Einschätzung.

Beziehe die Prüfungsvorbereitung auf tatsächlich vorliegende Vorgaben und Aufgabenbeispiele; erfinde weder Prüfungsanforderungen noch eine garantierte Prüfungsnähe. Multiple-Choice-Fragen können Verständnis und Lösungsentscheidungen prüfen, ersetzen aber keine offenen Rechen-, Begründungs- oder Programmieraufgaben, wenn deren selbstständige Bearbeitung zum Lernziel gehört.

Formuliere die nötigen Voraussetzungen so, dass unter ihnen genau eine Option richtig ist. Die Erläuterung begründet in einem oder zwei Sätzen die richtige Antwort und die maßgebliche Abgrenzung zu den falschen Optionen. Halte Fragestellungen eindeutig und vermeide unnötige Verneinungen und sprachliche Fangfragen.

Prüfe fachabhängige Annahmen nach den [einschlägigen Fachregeln](../FACHREGELN.md). Nenne insbesondere Wortbreite, Vorzeicheninterpretation, Anfangszustand oder Zeitmodell, wenn sie über die richtige Antwort entscheiden und nicht bereits im Kurskontext eindeutig festgelegt sind. Code mit undefiniertem Verhalten darf keine vermeintlich eindeutig vorhersagbare Ausgabe als richtige Antwort voraussetzen.

## Antwortgestaltung

Richtige Antworten dürfen nicht systematisch durch Länge, Detailgrad, Grammatik oder wiederkehrende Zusätze erkennbar sein. Formuliere alle Optionen als vergleichbar präzise, in sich abgeschlossene Aussagen. Nutze keine feste Längenquote und verlängere falsche Optionen nicht künstlich. Verteile die Positionen der richtigen Antworten ohne auffälliges Muster.

## Länge und Bearbeitungszeit

Im Präsenzeinsatz steht je Frage nur eine begrenzte Antwortzeit zur Verfügung. Halte den im Kurs verwendeten Wert im Kursrahmen der `README.md` fest. Das Lesen von Frage und Optionen soll möglichst nur etwa ein Drittel davon beanspruchen, damit die Zeit auf die fachliche Denkleistung entfällt. Für 30 s je Frage gelten folgende Grenzen, gezählt in Zeichen einschließlich Leer- und Satzzeichen:

| Bestandteil | Obergrenze | Richtwert |
|-------------|------------|-----------|
| Fragetext | 120 Zeichen | – |
| jede einzelne Antwortoption | 60 Zeichen | möglichst unter 45 Zeichen |
| Fragetext und alle vier Optionen zusammen | 300 Zeichen | möglichst unter 200 Zeichen |

Bei geschätzten 150 bis 200 Wörtern je Minute für Fachtext entsprechen 200 Zeichen, etwa 30 Wörter, rund 10 s Lesezeit und damit einem Drittel der Antwortzeit; 300 Zeichen, etwa 45 Wörter, benötigen rund 14 bis 18 s. Die Obergrenzen lassen Platz für Fragen mit kurzen Codeausdrücken oder Formeln, deren Optionen sich nicht weiter kürzen lassen; reine Textfragen bleiben beim Richtwert. Die Lesegeschwindigkeit ist eine Annahme; zeigen QuizAcademy-Auswertungen viele Zeitüberschreitungen bei einer Frage, wird sie weiter gekürzt.

Kurse mit anderer Antwortzeit oder strengeren Grenzen ändern die Standardwerte `MAX_QUESTION`, `MAX_OPTION` und `MAX_TOTAL` im Validator gemeinsam mit dieser Tabelle und halten die Festlegung im Kursrahmen fest. Einzelne Aufrufe können sie mit `--max-frage`, `--max-option` und `--max-gesamt` überschreiben; für ein Quiz ohne Zeitlimit schaltet `--ohne-laengen` die Längenprüfung ab.

- Ein fester, in allen Quizzen des Kurses gleichlautender Notationshinweis am Anfang oder Ende des Fragetextes, etwa „¬ steht für den Überstrich.“ oder „(␣ steht für ein Leerzeichen)“, zählt nicht mit, sofern er im Validator unter `FIXED_NOTATION_HINTS` eingetragen ist. Setze ihn nur, wenn die Notation in Frage, Optionen oder Erläuterung vorkommt.
- Die Erläuterung ist nicht begrenzt, weil sie erst nach der Antwort erscheint. Sie begründet weiterhin in einem oder zwei Sätzen.
- Der Lösungsweg umfasst höchstens zwei Denk- oder Rechenschritte, die ohne Notizen im Kopf gelingen. Mehrstellige Rechnungen mit Zwischenergebnissen, längeres Abzählen und das Nachbauen größerer Tabellen oder Schaltungen aus einer Textbeschreibung gehören in Übungsaufgaben.
- Gib Kontext nur an, soweit er die Lösung bestimmt. Formuliere Begründungen in Optionen kurz und untereinander vergleichbar lang.
- Die Grenzen sind Obergrenzen, keine Zielwerte. Kürzen darf weder nötige Annahmen entfernen noch den Anspruch senken; wird eine Frage nur durch Weglassen notwendiger Angaben kurz genug, teile den Inhalt auf eine andere Fragestellung auf.

Der Formatvalidator prüft die drei Obergrenzen; Richtwerte und die Zahl der Denkschritte sind fachlich zu prüfen.

## Qualitätsprüfung

Prüfe vor dem Abschluss die unveränderte Kopfzeile, elf Spalten je Zeile, `Multiple Choice`, vier nichtleere und unterschiedliche Antwortoptionen, genau ein `correct` und drei `incorrect`, die Darstellung von Leerzeichen und Sonderzeichen sowie die Zeichengrenzen aus [Länge und Bearbeitungszeit](#länge-und-bearbeitungszeit). Prüfe außerdem fachliche Eindeutigkeit, Bezug zu Vorlesung und Lernziel, Rechenergebnisse und unbeabsichtigte Lösungshinweise. Prüfe ausdrücklich die erforderliche Denkleistung und den Abstand zum vorgerechneten bzw. erklärten Folienbeispiel sowie Anspruch und Abdeckung des gesamten Fragensatzes.

Halte für Lehrende je Frage knapp Lernziel, Denkschritt und begründeten Anspruch fest; bei Anwendungs- und Transferfragen auch, was gegenüber der Vorlage selbstständig übertragen werden muss. Eine kompakte Prüfnotiz im Arbeitsbericht genügt; keine zusätzlichen CSV-Spalten oder gesonderten Dateien erzwingen. Berichte nur Prüfungen, die tatsächlich durchgeführt wurden.
