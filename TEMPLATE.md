# DHBW Quarto Vorlesungstemplate — Einrichtung

> **Hinweis:** Dies ist ein **inoffizielles Dozenten-Template**, keine offizielle DHBW-Software.

GitHub-Template-Repository für Vorlesungswebsites an der **DHBW Stuttgart**: Quarto-Website, Reveal.js-Folien (Apple-/DHBW-Design), PDF-Handouts, Übungsblätter und Publish über GitHub Actions.

Die [`README.md`](README.md) besteht aus zwei Teilen: oben eine fertige Beschreibung des Templates mit Funktionsüberblick, Quickstart und KI-Skills; darunter die Homepage-Vorlage für eine konkrete Veranstaltung ab `# [Modulname] ([Modulkürzel])`. Diese Datei (`TEMPLATE.md`) beschreibt die technische Einrichtung und die Autoren- und Build-Konventionen im Detail.

Der obere, zusammenhängende Template-Teil ist durch `<!-- TODO TEMPLATE-TEIL BEGINN: … -->` und `<!-- TODO TEMPLATE-TEIL ENDE: … -->` begrenzt. Ein sichtbarer TODO-Hinweis darin benennt den Löschbereich. Beim Einrichten einer Veranstaltung kann der gesamte Block einschließlich beider Markierungen entfernt werden; der untere Kursabschnitt bleibt erhalten.

`index.qmd` übernimmt weiterhin die gesamte README unverändert mit `{{< include README.md >}}` als **GitHub-Pages-Startseite**. Bis zum Löschen des Template-Teils zeigt die Website beide Teile, danach ausschließlich die Veranstaltung (Kursübersicht wie bei [mct1](https://dantschi.github.io/mct1/)). Dafür ist keine Änderung an `index.qmd` erforderlich.

## Was enthalten ist

| Bereich | Inhalt |
|---------|--------|
| Website | Quarto-Projekt (`_quarto.yml`); Startseite = `README.md` via `index.qmd` |
| Folien | Reveal.js unter `vorlesungen/*.qmd`, Design in `assets/styles/` |
| Diagramme | Mermaid, WaveDrom/PlantUML sowie Schaltpläne und berechnete Plots (siehe [Diagramm-Entscheidungsbaum](AGENTS.md#diagramm-entscheidungsbaum)) |
| Handout | Profil `handout` (`_quarto-handout.yml`) → PDF mit Folie + Dozentennotizen |
| Übungsblätter | `labs/*.qmd` mit Profil `solution`; Vorlage: `labs/lab_template.qmd` |
| Programmieraufgaben | Optionale Startcode-Projekte unter `code/labs/`; geprüfte ZIP-Downloads zum Aufgabenblatt |
| Build und CI/CD | Gemeinsame Skripte in `scripts/`; GitHub Actions prüft Website und PDFs, veröffentlicht auf `gh-pages` |
| Kursplanung | [`KURSPLAN.md`](KURSPLAN.md) für die ausführliche Planung und kursspezifische Festlegungen; Kurzfassung für Studierende in der `README.md` |
| KI-Kontext | Toolübergreifende Regeln in [`AGENTS.md`](AGENTS.md), ergänzt durch [`FACHREGELN.md`](FACHREGELN.md) sowie Regeln in `vorlesungen/` und `quizacademy/` |

## Neues Modul anlegen

1. Auf GitHub **Use this template** → neues Repository erstellen.
2. Repository klonen und die unten beschriebene [Build-Umgebung einrichten](#build-umgebung-einrichten).
3. Alle `[…]`-Platzhalter in `_quarto.yml`, im unteren Veranstaltungsteil der `README.md`, in `KURSPLAN.md` und in der ersten Vorlesung unter `vorlesungen/` (im Template `01_kickoff.qmd`) ersetzen. Den vorbereiteten Kursrahmen samt Lernzielen ausfüllen und Kursübersicht, Literatur, Tools sowie Glossar anpassen. Die ausführliche Planung und kursspezifische Abweichungen von den allgemeinen Regeln gehören in `KURSPLAN.md`; `AGENTS.md`, Bereichsregeln und Skills bleiben unverändert.
4. Für die konkrete Kurswebsite den oberen Template-Block der README zwischen den TODO-Kommentaren vollständig einschließlich beider Markierungen löschen. Der Kursabschnitt ab `# [Modulname] ([Modulkürzel])` bleibt als Homepage erhalten; `index.qmd` behält seinen README-Include.
5. Weitere Vorlesungen als `vorlesungen/0N_….qmd` anlegen (`format: revealjs`, jede Folie mit `## Titel`, Notizen in `::: notes`). Nach der Titelfolie mit einer [aktivierenden Vorwissensfrage](vorlesungen/AGENTS.md#aktivierende-einstiegsfrage-je-vorlesung) beginnen; die Einstiegsfrage passend zum jeweiligen Thema wählen und später auflösen.
6. Übungsblätter als `labs/lab_NN_….qmd` anlegen (Vorlage: `labs/lab_template.qmd`). Die Kursübersicht führt Übungsblätter in der Tabelle „Vorlesung mit Übungen“ und Laboranleitungen in einer eigenen Labortabelle. Gibt es beide Arten, können die Übungsblätter in einem Unterordner wie `labs/uebungen/` liegen, damit sich ihre Nummern nicht mit denen der Labore überschneiden; Blätter mit Programmierprojekt bleiben direkt unter `labs/`.
7. Design/Livefigures möglichst unverändert lassen.

| Datei | Aktion |
|-------|--------|
| `_quarto.yml` | **Ersetzen:** `[Modulname]`, `[Modulkürzel]`, `[GITHUB-USER]`, `[REPO]` |
| `README.md` | **Anpassen:** unteren Kursabschnitt mit Kursrahmen, Lernzielen, den Tabellen für Vorlesung mit Übungen und gegebenenfalls Labor, Literatur und Tools ausfüllen; oberen Template-Block samt TODO-Markierungen löschen |
| `KURSPLAN.md` | **Ausfüllen:** Grundlagen der Planung, Zeitbudget, Abdeckung des Modulhandbuchs, Einheiten, Selbststudium, Prüfungsbezug, kursspezifische Festlegungen und offene Punkte |
| `GLOSSAR.md` | **Anpassen:** Template-Beispiele durch die im Kurs eingeführten Begriffe, Synonyme und API-Zuordnungen ersetzen |
| `index.qmd` | **Beibehalten:** `{{< include README.md >}}` übernimmt die gesamte aktuelle README |
| Beispielvorlesung `vorlesungen/01_kickoff.qmd` | **Ersetzen** durch die eigenen Vorlesungen mit eigenen Dateinamen |
| Beispielblatt `labs/lab_01_beispiel.qmd` | **Ersetzen** durch eigene Blätter, abgeleitet aus `lab_template.qmd` |
| `labs/lab_02_suchen.qmd`, `code/labs/lab_02_suchen/` | In diesem Kurs [entfernt](#programmierbeispiel-entfernen); Digitaltechnik enthält derzeit kein Programmierprojekt |
| `AGENTS.md`, `FACHREGELN.md`, Bereichsregeln wie `vorlesungen/AGENTS.md`, Skills | **Beibehalten:** kursspezifische Abweichungen im Abschnitt „Kursspezifische Festlegungen“ von `KURSPLAN.md` festhalten |

## Kurskontext festlegen

Vor dem Entwurf einer konkreten EIT-Vorlesung im unteren Veranstaltungsteil der `README.md` den vorbereiteten Abschnitt „Kursrahmen und Lernziele“ pflegen. Darin Modulname und -kürzel, Semester bzw. Studienrichtung, Vorkenntnisse, Präsenz- und Selbstlernzeit, Prüfungsform, Literatur und Werkzeuge für Studierende knapp festhalten. Die ausführliche Planung mit Quellen, Zeitbudget, Abdeckung des Modulhandbuchs, Einheiten, Selbststudium und Prüfungsbezug steht in [`KURSPLAN.md`](KURSPLAN.md); die Datei gehört nicht zur Website. Vorgaben aus einem vorliegenden Modulhandbuch mit dessen Fassung benennen; offene Angaben und Annahmen kenntlich machen.

Weicht ein Kurs bewusst von allgemeinen Regeln ab, etwa beim Folienlayout, beim Umfang der Übungsblätter oder bei Tests in Programmierprojekten, gehört die Festlegung in den Abschnitt „Kursspezifische Festlegungen“ von `KURSPLAN.md`. Die allgemeinen Regeldateien bleiben dadurch gleich und lassen sich bei Template-Aktualisierungen übernehmen.

Für informationstechnische Inhalte je nach Bedarf außerdem Programmiersprache und Standard bzw. Laufzeitversion, Zielplattform mit Controller/Kern und Architekturvariante, Toolchainversion mit relevanten Compileroptionen sowie das Zeitmodell dokumentieren. Die passenden Abschnitte der [Fachregeln](FACHREGELN.md) nach dem Inhalt der Einheit wählen; beispielsweise können bei einem Scheduling-Thema in Mikrocomputertechnik beide Fachabschnitte gelten.

Für jede Einheit wenige überprüfbare Lernziele formulieren und passende Übungen bzw. Verständnisprüfungen sowie ein Zeitbudget zuordnen. Die [Projektregeln](AGENTS.md#kurskontext-und-lernziele) beschreiben die Anforderungen an Lernziele, Quellen, Rechenprüfungen und reproduzierbare Laboraufgaben.

### Aufgaben für Verständnis und Prüfungsvorbereitung

Die [didaktischen Aufgabenregeln](AGENTS.md#verständnis-transfer-und-prüfungsvorbereitung) verlangen je Aufgabe ein Lernziel und einen eigenständigen Denkschritt sowie einen Abgleich mit den Folien. Halten Sie die Zuordnung und die Einschätzung von Anspruch, Hilfen und Bearbeitungszeit für Lehrende knapp in vorhandenen Notizen oder im Abschlussbericht fest; zusätzliche Dateien oder Quiz-CSV-Spalten sind dafür nicht nötig. Planen Sie eine zum Kurs passende Folge aus Einstieg, selbstständiger Anwendung bzw. Analyse und gegebenenfalls zusätzlicher Vertiefung. Die Erstellungs- und Review-Skills prüfen diese Kriterien ausdrücklich.

Dokumentierte Prüfungsvorgaben bestimmen die passenden Aufgabenarten und die erwartete Selbstständigkeit. Fehlende Vorgaben werden als offen oder als begründete Annahme ausgewiesen. Multiple-Choice-Fragen werden für offene Prüfungsaufgaben durch entsprechende Übungen ergänzt. Geschätzte Schwierigkeit und Zeiten sollten später anhand tatsächlicher Bearbeitungen und Rückmeldungen angepasst werden; ein erfolgreicher Materialbuild ist dafür kein Nachweis.

### Begriffe kursweit festlegen

Das in der README verlinkte [Kursglossar](GLOSSAR.md) ist die gemeinsame Quelle für bevorzugte Bezeichnungen, Bedeutung, Synonyme und die Zuordnung zu konkreten APIs. Die enthaltenen Beispiele beim Anlegen des Kurses ersetzen oder passend übernehmen; weitere wiederkehrende und leicht verwechselbare Begriffe bei ihrer Einführung ergänzen. Die [Terminologieregel](AGENTS.md#präzise-terminologie) gilt für sämtliche Materialien und wird von den Erstellungs- und Review-Skills berücksichtigt. Reale API-Namen bleiben erhalten; abweichende Bezeichnungen werden erklärt und fachlich zugeordnet.

## Mit KI-Tools arbeiten

Die Projektregeln stehen in normalen Markdown-Dateien im verbreiteten `AGENTS.md`-Format. KI-Tools mit entsprechender Unterstützung, einschließlich Cursor, können sie als Projektanweisungen einlesen:

| Datei | Geltungsbereich |
|-------|----------------|
| [`AGENTS.md`](AGENTS.md) | Kurskontext und Lernziele, akademische Genauigkeit, EIT-Rechen- und Laboraufgaben, Tech-Stack, Diagramme und lesbares Design |
| [`FACHREGELN.md`](FACHREGELN.md) | Je nach Inhalt zusätzliche Modellannahmen und Prüfungen für Informatik, Digitaltechnik, Mikrocomputertechnik und Realzeitsysteme |
| [`GLOSSAR.md`](GLOSSAR.md) | Kursbezogene Begriffsfestlegungen und Zuordnung von Synonymen und API-Namen |
| [`vorlesungen/AGENTS.md`](vorlesungen/AGENTS.md) | Zusätzlich für Vorlesungsfolien: vollständige Notizen und UTF-8-Prüfungen |
| [`quizacademy/AGENTS.md`](quizacademy/AGENTS.md) | Zusätzlich für Quiz-CSV-Dateien: Format, Lernzielbezug, Schwierigkeit und Antwortgestaltung |
| [`code/labs/AGENTS.md`](code/labs/AGENTS.md) | Zusätzlich für Programmieraufgaben: Startcode, Referenzlösung, Prüfvertrag und Studierendenpaket |

Die zentralen Regeln gelten immer zusätzlich zu den Regeln im jeweiligen Unterordner. `AGENTS.md` weist das KI-Tool an, für fachliche Inhalte die passenden Abschnitte aus `FACHREGELN.md` zu lesen. Bei einem KI-Tool ohne automatische `AGENTS.md`-Unterstützung die zentrale Datei und die für die Aufgabe relevanten ergänzenden Dateien ausdrücklich als Kontext übergeben. Die Regeln werden nur hier gepflegt; es sind keine separaten Cursor-Regeldateien erforderlich.

### Projekt-Skills verwenden

Unter `.agents/skills/` liegen sechs Aufgabenanleitungen im `SKILL.md`-Format. Die zentralen Regeln legen Qualitätsanforderungen fest; Skills beschreiben dazu Eingaben, Arbeitsschritte, Ergebnisse und Abschlussprüfungen.

| Skill | Beispielauftrag |
|-------|-----------------|
| [einheit-erstellen](.agents/skills/einheit-erstellen/SKILL.md) | „Erstelle eine Einheit zu endlichen Automaten mit vollständigen Lernnotizen.“ |
| [material-review](.agents/skills/material-review/SKILL.md) | „Prüfe diese Timer-Beispiele fachlich und didaktisch.“ |
| [uebungsblatt-erstellen](.agents/skills/uebungsblatt-erstellen/SKILL.md) | „Erstelle zur Einheit ein Übungsblatt samt Musterlösung.“ |
| [quiz-erstellen](.agents/skills/quiz-erstellen/SKILL.md) | „Erzeuge acht QuizAcademy-Fragen zur vorhandenen Vorlesung.“ |
| [kurs-planen](.agents/skills/kurs-planen/SKILL.md) | „Plane die Einheitenfolge aus diesen Modulvorgaben und dem Zeitbudget.“ |
| [material-validieren](.agents/skills/material-validieren/SKILL.md) | „Baue und prüfe alle Ausgabeformate des Kurses.“ |

Die automatische Erkennung von `.agents/skills/` hängt vom KI-Tool ab. Bei Bedarf die jeweilige `SKILL.md` ausdrücklich als Anleitung übergeben; sämtliche Verweise gelten relativ zu dieser Datei. Es ist keine automatische Aktivierung weiterer Skills erforderlich: Deren Prüfabläufe können direkt gelesen und die vorhandenen Skripte aufgerufen werden.

Bei Überarbeitungen erhalten die Skills standardmäßig die vorhandene Struktur und die Inhalte. Größere didaktische Umstrukturierungen werden begründet vorgeschlagen; bereits beauftragte Änderungen werden ohne zusätzliche Freigabeschritte bearbeitet. Die [gemeinsame Arbeitsweise](.agents/skills/references/arbeitsweise.md) beschreibt auch den Umgang mit fehlenden Kursangaben. Es müssen nicht für jeden Aufruf alle Kursdaten erneut eingegeben werden.

Der Quiz-Skill enthält einen Formatvalidator für eine oder mehrere CSV-Dateien:

```bash
python3 .agents/skills/quiz-erstellen/scripts/validate_quiz.py quizacademy/datei.csv
```

Dieser prüft das Dateiformat, die formalen Antwortbedingungen, Leerzeichen und Sonderzeichen, die QuizAcademy nicht wie geschrieben anzeigt, sowie die Zeichengrenzen für die Antwortzeit aus [quizacademy/AGENTS.md](quizacademy/AGENTS.md#länge-und-bearbeitungszeit). Standard sind 120 Zeichen für die Frage, 60 je Option und 300 insgesamt; `--max-frage`, `--max-option` und `--max-gesamt` setzen andere Grenzen, `--ohne-laengen` schaltet die Längenprüfung für Quizze ohne Zeitlimit ab. Ob Fragen, Optionen und Erläuterungen fachlich richtig und didaktisch geeignet sind, wird gesondert geprüft. Die Skripttests laufen mit `python3 -m unittest discover -s tests -v`.

Für größere Materialreviews gibt es eine [ausfüllbare Prüfpaket-Vorlage](.agents/skills/material-review/references/pruefpaket-vorlage.md). Das Paket grenzt Quellen, Lernziele, Voraussetzungen, Materialstand und Prüfaufträge ab. Wenn das KI-Tool neue Agenten ohne bisherigen Chatverlauf unterstützt, können Fachprüfung und Lernwegprüfung getrennt erfolgen; andernfalls benennt der Review diese Grenze. Paketvorbereitung ist noch keine ausgeführte Prüfung. Der [Review-Skill](.agents/skills/material-review/SKILL.md#optionales-review-mit-abgegrenztem-prüfpaket) beschreibt Ablauf und Zusammenführung.

## Programmieraufgaben mit Startcode

Ein Übungsblatt kann optional ein Programmierprojekt enthalten. Aufgabenblatt und Code verwenden dieselbe Blattkennung; [Code-Regeln](code/labs/AGENTS.md) und der erweiterte Skill [uebungsblatt-erstellen](.agents/skills/uebungsblatt-erstellen/SKILL.md) beschreiben die Autorenanforderungen.

Unterstützt werden derzeit Projektordner direkt unter `code/labs/` mit der Kennung `lab_NN_thema` und dem zugehörigen Blatt direkt unter `labs/`. `NN` ist zweistellig; für das Thema sind ASCII-Buchstaben, Ziffern, Unterstriche und Bindestriche erlaubt. Kennungen mit `template` bleiben Vorlagen und sind nicht als Programmierprojekt zulässig.

```text
labs/lab_NN_thema.qmd
code/labs/lab_NN_thema/
  README.md
  lab.json
  starter/
  solution/
  tests/        (optional)
```

Der Kurs Digitaltechnik enthält derzeit kein Programmierprojekt; das Python-Beispiel des Templates wurde entfernt (siehe [Programmierbeispiel entfernen](#programmierbeispiel-entfernen)). Ein neues Projekt wird nach den folgenden Konventionen angelegt. Die Aufgaben-PDF enthält dann denselben Downloadlink wie die Kursübersicht.

### Anleitung und Ausgangszustand

Die Projekt-README muss auch im entpackten Studierendenpaket verständlich sein: Sprache und Version, Einrichtung, konkrete Start-/Testbefehle, zu bearbeitende Dateien und erwartete Ergebnisse angeben. TODOs müssen eindeutig zu Teilaufgaben passen. Der Startcode ist standardmäßig baubar bzw. importierbar; fehlende Funktionen dürfen die ausdrücklich vorgesehenen Tests noch scheitern lassen. Falls Übersetzungsfehler selbst das Lernziel sind, müssen auch diese gezielt beschrieben und überprüft werden.

Die Referenzlösung erfüllt die Aufgabenstellung und besteht alle deklarierten Prüfungen. Sie ist mit den Erläuterungen im PDF synchron zu halten. Ein Validierungslauf ergänzt beabsichtigte TODOs nicht selbstständig.

### Manifest und Prüfvertrag

Jedes unterstützte Projekt besitzt eine `lab.json` mit Schema-Version `1`:

| Feld | Bedeutung |
|------|-----------|
| `version`, `language` | Manifestversion und Programmiersprache |
| `runtime.command`, `runtime.output_pattern` | Argumentliste der Versionsabfrage und regulärer Ausdruck für die gesamte, außen getrimmte Ausgabe |
| `student_files` | Ausdrückliche Liste der auszuliefernden Dateien relativ zum Projektordner, einschließlich README, Startcode und öffentlicher Tests |
| `solution_files` | Ergänzende Dateien unter `solution/` für die Referenzprüfung; sie kommen nicht in das ZIP |
| `checks` | Benannte Befehle als Argumentlisten mit getrennten Erwartungen für `starter` und `solution` |

Die Befehle laufen ohne Shell in isolierten Arbeitskopien mit `starter/` bzw. `solution/` als Arbeitsverzeichnis und einem Zeitlimit von 60 Sekunden pro Aufruf. Shell-Operatoren wie `&&` werden nicht ausgewertet; mehrere Prüfschritte als getrennte Einträge oder als eigenes Prüfskript deklarieren. Die Versionsabfrage prüft die tatsächliche Laufzeit; ein Quarto-Build ersetzt beispielsweise keinen C-Compiler oder eine Java-Laufzeit. Für eine neue Lehrsprache müssen die passende Version und ihre Einrichtung auch in der Cloud und in GitHub Actions festgelegt werden.

Dateilisten enthalten einzelne relative Dateipfade, keine Verzeichnisse oder Platzhaltermuster. Symlinks, versteckte Dateien und Verzeichnisse (etwa `.gitignore` oder `.vscode/`) sowie erkannte Cache- und Buildartefakte werden abgelehnt. `student_files` muss `README.md` und mindestens eine Datei unter `starter/` enthalten; `solution_files` enthält ausschließlich Dateien unter `solution/`. Öffentliche Tests unter `tests/` sind optional. Ohne sie kontrollieren die Studierenden ihre Ergebnisse an erwarteten Ausgaben, die das Aufgabenblatt angibt; `checks` prüft dann etwa Übersetzen und Programmläufe von Startcode und Referenzlösung.

Jede Prüf-Erwartung enthält `exit_code`. Falls zusätzlich `json` angegeben ist, muss die Standardausgabe genau dieses JSON-Ergebnis liefern. Ein erwarteter Rückgabecode ungleich null benötigt stets ein solches Ergebnisprotokoll, etwa mit Testanzahl sowie den konkreten Fehlerkennungen. Dadurch wird ein Absturz oder zusätzlicher unerwarteter Fehler nicht pauschal als erwartetes Starterverhalten akzeptiert. Die Referenzlösung muss erfolgreiche Prüfungen deklarieren und bestehen.

### ZIP und gemeinsamer Build

```bash
source scripts/activate.sh
python3 scripts/build-materials.py labs
# oder vollständig wie in CI:
python3 scripts/build-materials.py all
# nur Codeprüfungen und ZIPs, ohne Quarto-Aufruf:
python3 scripts/build-materials.py code
```

`labs` und `all` prüfen vorhandene Programmierprojekte zusätzlich zu den PDF-Ausgaben; `code` prüft und paketiert nur die Projekte. Nur ausdrücklich in `student_files` genannte Dateien kommen in das Archiv; keine ungefilterten Verzeichnisse, Referenzlösungen, internen Tests, Caches oder Buildreste übernehmen. Das ZIP erhält den obersten Ordner `<lab_id>/`, wird frisch entpackt und erneut mit dem Startervertrag geprüft. Versionierte Quellen werden durch diese Prüfläufe nicht verändert. Fehlende Dateien, unpassende Laufzeiten und unerwartete Ergebnisse lassen den Build fehlschlagen.

Das öffentliche Paket eines Projekts liegt unter `_site/labs/<lab_id>-startcode.zip`. Auf der Website wird es relativ als `labs/<lab_id>-startcode.zip` verlinkt; aus dem direkt unter `labs/` liegenden Aufgabenblatt als `<lab_id>-startcode.zip`. Referenzcode erhält kein automatisches Downloadpaket.

Ein öffentliches Git-Repository macht auch `solution/` lesbar. Getrennte ZIPs und das Quarto-Profil `solution` steuern die ausgelieferten Artefakte, verbergen aber keine Repository-Dateien. Sollen Lösungen erst später oder nur für Lehrende zugänglich sein, brauchen sie eine dafür geeignete getrennte Ablage.

### Programmierbeispiel entfernen

Enthält ein Kurs kein Programmierprojekt, entfernen Sie das Beispiel vollständig, damit keine Verweise ins Leere zeigen:

1. `labs/lab_02_suchen.qmd` und den Ordner `code/labs/lab_02_suchen/` löschen.
2. In der Labortabelle der `README.md` die Beispielzeile mit den Links auf `lab_02_suchen` ersetzen. Ohne Labor entfallen die Labortabelle und der Abschnitt „Programmieraufgaben mit Startcode“ der Homepage; hat das Labor keine Programmieraufgaben, entfällt nur die Spalte „Startcode“ samt diesem Abschnitt. Die übrigen Erwähnungen stehen im oberen Template-Teil und entfallen mit ihm.
3. Das Beispielprüfpaket `.agents/skills/material-review/examples/pruefpaket-lab-02-suchen.md` löschen und die Verweise darauf in `.agents/skills/material-review/SKILL.md` und `.agents/skills/material-review/references/pruefpaket-vorlage.md` entfernen.
4. Den Hinweis „Beispiel: lab_02_suchen.qmd“ im Kommentar von `labs/lab_template.qmd` entfernen und in diesem Dokument die als Beispiel gekennzeichneten Verweise auf `lab_02_suchen` streichen.
5. Python 3.12 in GitHub Actions und `tests/test_programming_labs.py` beibehalten: Build-Skripte und Tests benötigen Python, und die Tests arbeiten mit eigenen Testdaten.
6. Mit `python3 scripts/build-materials.py all` prüfen, dass der vollständige Build ohne Programmierprojekt gelingt. `grep -rnE --exclude-dir=.git 'lab_02_suchen|lab-02-suchen' .` zeigt verbliebene Verweise; Treffer in `tests/` (eigene Testdaten) und in dieser Checkliste sind beabsichtigt.

## Build-Umgebung einrichten

Cloud-Umgebung und GitHub Actions verwenden dieselben Setup- und Build-Skripte. Das Setup unterstützt Linux x86_64 mit Debian 13 oder Ubuntu 24.04. Es benötigt `curl`, `python3`, `tar`, `xz`, `sha256sum` und `dpkg-deb`; die Systemabhängigkeiten für den Browser und die SVG-Konvertierung installiert der erste Aufruf mit Root-Rechten bzw. `sudo`:

```bash
bash scripts/setup.sh --system-deps
bash scripts/setup.sh
source scripts/activate.sh
```

Das Setup prüft die Downloads mit SHA-256 und installiert folgende festgelegte Versionen im nicht versionierten Verzeichnis `.tools/` des Repositorys. Versionen und Prüfsummen werden zentral in [`scripts/toolchain.env`](scripts/toolchain.env) gepflegt:

| Werkzeug | Version |
|----------|---------|
| Quarto | 1.11.9 |
| Node.js | 24.22.1 |
| Chrome Headless Shell für Mermaid-PDFs | 157.0.8103.38 |
| TinyTeX (Standardbündel mit rund 320 Paketen, nicht das vollständige TeX Live) | 2026.11 |
| Zusätzliche TeX-Live-Pakete für `lang: de` (`ctablestack`, `luatexbase`, `selnolig`, `hyphen-german`, `babel-german`) und für Zeilenumbrüche in Codeblöcken (`fvextra`) | tlnet-Momentaufnahme vom 28.10.2026 |
| `rsvg-convert` für SVGs in PDFs | 2.60.0 |

`source scripts/activate.sh` in jeder neuen Shell ausführen. Die Aktivierung wählt die installierten Werkzeuge einschließlich Browser und TeX und berücksichtigt die Proxy-Konfiguration der Cloud-Umgebung. Das Setup kann erneut ausgeführt werden. Für eine gemeinsame Installation außerhalb des Checkouts kann vor Setup und Aktivierung `DHBW_TOOLCHAIN_DIR` auf ein beschreibbares Verzeichnis gesetzt werden. Im Build werden fehlende TeX-Pakete nicht automatisch nachinstalliert; nötige Änderungen am Paketbestand gehören zur gemeinsamen Toolchain.

Die Projekte setzen `lang: de` (in `_quarto.yml` und, weil die Übungsblätter ein eigenes Quarto-Projekt bilden, zusätzlich in `labs/_quarto.yml`). Quarto erzeugt damit deutsche Beschriftungen wie „Abbildung“ und „Tabelle“, `lang="de"` im HTML und PDFs mit Babel und deutscher Silbentrennung. Die dafür nötigen Pakete fehlen im TinyTeX-Bündel, ebenso `fvextra`, mit dem die PDF-Konfigurationen lange Codezeilen mit einem Fortsetzungspfeil umbrechen, statt sie am Rand abzuschneiden. Das Setup lädt diese Pakete aus der datierten tlnet-Momentaufnahme auf `www.texlive.info`, deren Paketstände dem Bündel entsprechen, und prüft sie mit den in `TEXLIVE_EXTRA_PACKAGES` festgehaltenen SHA-256-Summen. Ändert sich eine Prüfsumme, installiert das Setup das Paket neu. `librsvg2-bin` stammt aus dem dauerhaften Archiv `snapshot.debian.org`, weil das reguläre Debian-Paketverzeichnis ersetzte Versionen entfernt; `RSVG_SNAPSHOT` hält den Archivzeitpunkt fest.

Downloads werden bei kurzen Serverausfällen mehrfach mit Pause wiederholt; GitHub Actions speichert die geprüften Archive unter `.tools/downloads` zwischen. Eine Cloud-Umgebung mit eingeschränktem Netzwerk muss die Download-Quellen aus `scripts/setup.sh` zulassen: GitHub-Releases (Quarto, TinyTeX), `nodejs.org`, `storage.googleapis.com` (Chrome for Testing), `snapshot.debian.org` und `www.texlive.info`.

Die festgelegten Renderwerkzeuge verringern Unterschiede zwischen Cloud und CI. Betriebssystem und Systembibliotheken bleiben Teil der Umgebung; bytegleiche Ausgaben über verschiedene Betriebssysteme hinweg sind damit nicht garantiert. PlantUML benötigt bei einem Cache-Miss weiterhin Zugriff auf den konfigurierten Kroki-Dienst.

## Lokal arbeiten

```bash
# Vollständige Prüfung wie in GitHub Actions
python3 scripts/build-materials.py all

# Bei der Bearbeitung gezielt einen Bereich bauen
python3 scripts/build-materials.py website
python3 scripts/build-materials.py handouts
python3 scripts/build-materials.py labs
# Kompatibler Kurzaufruf für beide Lab-Versionen
bash build_labs.sh

# Vorschau nach Aktivierung der Build-Umgebung
quarto preview
quarto preview vorlesungen/<NN_thema>.qmd
```

Der gemeinsame Build erstellt die Website, zu allen Vorlesungen unter `vorlesungen/` ein PDF-Handout und zu nummerierten Übungsblättern sowie `probeklausur.qmd` beide PDF-Versionen. Bei Programmieraufgaben prüft er zusätzlich die deklarierten Codevarianten und entpackten Startcode-Pakete. Er berücksichtigt bei den Quarto-Quellen auch Unterordner; Vorlagen sowie versteckte und interne Verzeichnisse bleiben ausgenommen. Er rendert in ein frisches Arbeitsverzeichnis und übernimmt die Ergebnisse erst, wenn alle angeforderten Renderläufe und Codeprüfungen erfolgreich waren. Fehlende, leere oder fehlgeschlagene Pflichtausgaben führen zu einem Fehler.

Die veröffentlichbaren Dateien liegen gemeinsam in `_site/`:

| Ausgabe | Pfad (im Template etwa `01_kickoff` bzw. `lab_01_beispiel`) |
|--------------------------------|------|
| Folien | `_site/vorlesungen/<NN_thema>.html` |
| PDF-Handout | `_site/vorlesungen/<NN_thema>-handout.pdf` |
| Übungsblatt für Studierende | `_site/labs/<lab_NN_thema>.pdf` |
| Musterlösung | `_site/labs/<lab_NN_thema>-musterloesung.pdf` |
| Startcode-Paket (nur bei Programmierprojekten) | `_site/labs/<lab_id>-startcode.zip` |

Für bestehende lokale Abläufe werden Handouts zusätzlich unter `_handout/vorlesungen/` und Lab-PDFs mit den Suffixen `-studierende.pdf` bzw. `-musterloesung.pdf` unter `labs/_output/` abgelegt. Vorhandene PDFs im Quellordner sind kein Nachweis für einen erfolgreichen Build. Nach einem fehlgeschlagenen Build können dort noch Ergebnisse eines früheren erfolgreichen Laufs liegen; veröffentlicht werden darf nur nach erfolgreichem vollständigem Build.

Das reguläre Handout verwendet das Profil `handout` und PDF als Zielformat. Optional erzeugt `quarto render vorlesungen/<NN_thema>.qmd --profile handout --to revealjs` ein HTML-Handout mit sichtbaren Notizen; es gehört nicht zum vollständigen Pflicht-Build. Vortrag und Handouts haben eigene Layoutvorgaben; das Erweiterungsformat `handout-revealjs` ist eine zusätzliche Variante. Details und Prüfungen stehen unter [Ausgabeformate und Prüfung](AGENTS.md#ausgabeformate-und-prüfung), die Werkzeugwahl unter [Diagramm-Entscheidungsbaum](AGENTS.md#diagramm-entscheidungsbaum).

## Publish mit GitHub Actions

Workflow: [`.github/workflows/publish.yml`](.github/workflows/publish.yml)

**Trigger:** Pull Request, Push auf `main` oder manuell (*Actions* → *Build and publish Quarto materials*).

Der Build-Job prüft die Build-Skripte, richtet die gemeinsame Toolchain ein und führt `python3 scripts/build-materials.py all` aus. Website, PDF-Handouts und beide Versionen der Übungsblätter müssen erfolgreich entstehen; vorhandene Programmierprojekte müssen ihren getrennten Starter-/Referenzvertrag und den Test des entpackten ZIPs erfüllen. Die vollständige Website einschließlich PDFs und Startcode-Paketen steht bei einem erfolgreichen Lauf 14 Tage als Artefakt `course-materials` zum Herunterladen bereit; Pull Requests veröffentlichen nichts.

Ein eigener Deploy-Job veröffentlicht nur auf `main` und nur nach erfolgreichem Build die bereits geprüften Dateien auf **`gh-pages`**. Er rendert nicht erneut und installiert über `scripts/setup.sh --quarto-only` nur das dafür benötigte Quarto. Nur dieser Job erhält Schreibrechte auf Repository-Inhalte.

**Einmalig:** Fehlt der Branch `gh-pages`, legt ihn der Deploy-Job beim ersten Lauf auf `main` als leeren, von `main` unabhängigen Branch an und veröffentlicht anschließend die Website darauf. Danach unter *Settings → Pages* die Quelle *Deploy from a branch* mit Branch `gh-pages` und Ordner `/ (root)` auswählen. Die Repository-Richtlinien müssen dem Deploy-Job die angeforderten Schreibrechte erlauben (*Settings → Actions → General → Workflow permissions*). Für öffentliche Kursseiten das Repository **public** stellen.

**Hinweis:** Hochschullogos und Marken sind nicht Teil der CC-BY-Lizenz — siehe [`LICENSE`](LICENSE) und den Abschnitt *OER und Lizenz* in der `README.md`.
