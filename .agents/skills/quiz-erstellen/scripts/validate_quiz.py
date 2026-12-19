#!/usr/bin/env python3
"""Prüfe QuizAcademy-CSV-Dateien auf Format und Zeichengrenzen dieses Templates (nur Standardbibliothek)."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
import sys
from typing import NamedTuple


HEADER = (
    "Frage", "Typ", "Antwort 1", "Korrekt 1", "Antwort 2", "Korrekt 2",
    "Antwort 3", "Korrekt 3", "Antwort 4", "Korrekt 4", "Erläuterung",
)
ANSWER_COLUMNS = (2, 4, 6, 8)
CORRECT_COLUMNS = (3, 5, 7, 9)
TEXT_COLUMNS = (0, *ANSWER_COLUMNS, 10)

# Obergrenzen in Zeichen für 30 s Antwortzeit je Frage, siehe quizacademy/AGENTS.md,
# Abschnitt „Länge und Bearbeitungszeit“. Ein Kurs mit anderen Grenzen ändert diese
# Standardwerte; einzelne Aufrufe können sie mit --max-frage, --max-option und
# --max-gesamt überschreiben. Die Erläuterung erscheint erst nach der Antwort und
# ist daher nicht begrenzt.
MAX_QUESTION = 120
# Kurs Digitaltechnik: strengere Grenzen 45/200, siehe KURSPLAN.md, Kursspezifische Festlegungen.
MAX_OPTION = 45
MAX_TOTAL = 200
# Feste, in allen Quizzen eines Kurses gleichlautende Notationshinweise am Anfang
# oder Ende des Fragetextes zählen nicht mit. Ein Kurs trägt sie hier ein, zum
# Beispiel ("¬ steht für den Überstrich.", "(␣ steht für ein Leerzeichen)");
# das Template legt keinen Hinweis fest.
FIXED_NOTATION_HINTS: tuple[str, ...] = ("¬ steht für den Überstrich.",)


class Limits(NamedTuple):
    """Character limits for one question record."""

    question: int = MAX_QUESTION
    option: int = MAX_OPTION
    total: int = MAX_TOTAL


def question_length(question: str) -> int:
    """Return the counted length of a question without leading or trailing fixed notation hints."""
    text = question.strip()
    stripped = True
    while stripped:
        stripped = False
        for hint in FIXED_NOTATION_HINTS:
            if not hint:
                continue
            if text.startswith(hint):
                text = text[len(hint):].strip()
                stripped = True
            if text.endswith(hint):
                text = text[:-len(hint)].strip()
                stripped = True
    return len(text)


def length_errors(row: list[str], limits: Limits | None = None) -> list[str]:
    """Return diagnostics for the reading-length limits of one question record."""
    limits = limits or Limits(MAX_QUESTION, MAX_OPTION, MAX_TOTAL)
    messages = []
    question = question_length(row[0])
    options = [len(row[index].strip()) for index in ANSWER_COLUMNS]
    if question > limits.question:
        messages.append(f"Fragetext hat {question} Zeichen, erlaubt sind höchstens {limits.question}.")
    for number, length in enumerate(options, start=1):
        if length > limits.option:
            messages.append(f"Antwort {number} hat {length} Zeichen, erlaubt sind höchstens {limits.option}.")
    total = question + sum(options)
    if total > limits.total:
        messages.append(f"Frage und Optionen haben zusammen {total} Zeichen, erlaubt sind höchstens {limits.total}.")
    return messages


def display_errors(index: int, value: str) -> list[str]:
    """Return diagnostics for text that QuizAcademy does not display as written."""
    if index not in TEXT_COLUMNS or not value.strip():
        return []
    messages = []
    if value != value.strip() or "  " in value or "\t" in value:
        messages.append(
            f"Feld {HEADER[index]!r} enthält führende, abschließende oder mehrfache Leerzeichen bzw. "
            "Tabulatoren, die QuizAcademy nicht übernimmt. Bedeutsame Leerzeichen als ␣ schreiben "
            "und in der Frage erklären."
        )
    if "||" in value:
        messages.append(
            f"Feld {HEADER[index]!r} enthält ||, das QuizAcademy nicht anzeigt. Das logische ODER als ‖ "
            "schreiben und in der Frage erklären."
        )
    return messages


def validate_file(path: Path, check_length: bool = True, limits: Limits | None = None) -> tuple[int, list[str]]:
    """Return question count and diagnostics without modifying the source file.

    Record numbers include the header. Line numbers identify the first physical
    line of a record; quoted multiline fields are valid CSV and remain supported.
    This checks serialization, explicit structural rules, text that QuizAcademy
    does not display as written and, unless disabled, the character limits for
    the answer time; it does not check factual accuracy.
    """
    path = Path(path)
    errors: list[str] = []
    records = 0

    def report(record: int, line: int, message: str) -> None:
        errors.append(f"{path}: Datensatz {record}, Zeile {line}: {message}")

    try:
        with path.open(encoding="utf-8-sig", newline="") as handle:
            reader = csv.reader(handle, delimiter=";", strict=True)
            while True:
                line = reader.line_num + 1
                try:
                    row = next(reader)
                except StopIteration:
                    break
                except csv.Error as error:
                    report(records + 1, line, f"Ungültiges CSV: {error}")
                    break
                records += 1
                if records == 1:
                    if tuple(row) != HEADER:
                        report(records, line, "Kopfzeile stimmt nicht mit dem vorgeschriebenen Elf-Spalten-Format überein.")
                    continue
                if len(row) != len(HEADER):
                    report(records, line, f"Erwartet sind elf Spalten, gefunden wurden {len(row)}.")
                    continue
                for index, value in enumerate(row):
                    if ";" in value:
                        report(records, line, f"Feld {HEADER[index]!r} enthält ein nicht erlaubtes Semikolon.")
                    for message in display_errors(index, value):
                        report(records, line, message)
                if not row[0].strip():
                    report(records, line, "Frage ist leer.")
                if row[1] != "Multiple Choice":
                    report(records, line, "Typ muss exakt 'Multiple Choice' sein.")
                answers = [row[index].strip() for index in ANSWER_COLUMNS]
                if not all(answers):
                    report(records, line, "Alle vier Antwortoptionen müssen nichtleer sein.")
                if len(set(answers)) != 4:
                    report(records, line, "Die vier Antwortoptionen müssen unterschiedlich sein.")
                flags = [row[index] for index in CORRECT_COLUMNS]
                if flags.count("correct") != 1 or flags.count("incorrect") != 3:
                    report(records, line, "Erwartet sind genau ein 'correct' und drei 'incorrect'.")
                if not row[10].strip():
                    report(records, line, "Erläuterung ist leer.")
                if check_length:
                    for message in length_errors(row, limits):
                        report(records, line, message)
    except (OSError, UnicodeError) as error:
        errors.append(f"{path}: Datei kann nicht als UTF-8-CSV gelesen werden: {error}")
        return max(0, records - 1), errors

    if records == 0:
        errors.append(f"{path}: CSV ist leer; Kopfzeile und Fragen fehlen.")
    elif records == 1:
        errors.append(f"{path}: Keine Fragen vorhanden; eine Kopfzeile allein validiert kein Quiz.")
    return max(0, records - 1), errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Dateien werden nicht verändert. Eine erfolgreiche Formatprüfung ersetzt kein fachliches Review.",
    )
    parser.add_argument("files", type=Path, nargs="+", metavar="CSV", help="eine oder mehrere Quiz-CSV-Dateien")
    parser.add_argument(
        "--ohne-laengen",
        action="store_true",
        help="Zeichengrenzen nicht prüfen, etwa für Quizze ohne Zeitlimit",
    )
    parser.add_argument("--max-frage", type=int, default=MAX_QUESTION, metavar="N",
                        help=f"höchstens N Zeichen im Fragetext (Standard {MAX_QUESTION})")
    parser.add_argument("--max-option", type=int, default=MAX_OPTION, metavar="N",
                        help=f"höchstens N Zeichen je Antwortoption (Standard {MAX_OPTION})")
    parser.add_argument("--max-gesamt", type=int, default=MAX_TOTAL, metavar="N",
                        help=f"höchstens N Zeichen für Frage und alle Optionen zusammen (Standard {MAX_TOTAL})")
    args = parser.parse_args(argv)
    if min(args.max_frage, args.max_option, args.max_gesamt) < 1:
        parser.error("Zeichengrenzen müssen positiv sein.")
    limits = Limits(args.max_frage, args.max_option, args.max_gesamt)
    failed = False
    for path in args.files:
        count, errors = validate_file(path, check_length=not args.ohne_laengen, limits=limits)
        if errors:
            failed = True
            for error in errors:
                print(error, file=sys.stderr)
        else:
            print(f"{path}: Formatprüfung OK ({count} Frage(n)).")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
