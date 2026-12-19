"""Behavioral tests for the read-only QuizAcademy format validator."""

import contextlib
import csv
import importlib.util
import io
from pathlib import Path
import tempfile
import unittest
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".agents/skills/quiz-erstellen/scripts/validate_quiz.py"
SPEC = importlib.util.spec_from_file_location("validate_quiz", SCRIPT)
quiz = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(quiz)


def valid_question():
    return [
        'Welche Aussage zu „Überlauf" ist richtig?', "Multiple Choice",
        "Eine richtige Aussage", "correct", "Verwechslung A", "incorrect",
        "Verwechslung B", "incorrect", "Verwechslung C", "incorrect",
        'Die Antwort erläutert das Beispiel mit "Anführungszeichen".',
    ]


class ValidateQuizTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.directory = Path(self.temporary.name)

    def write(self, rows=None, name="quiz.csv", encoding="utf-8"):
        path = self.directory / name
        with path.open("w", encoding=encoding, newline="") as handle:
            csv.writer(handle, delimiter=";").writerows(
                [quiz.HEADER, valid_question()] if rows is None else rows
            )
        return path

    def test_valid_utf8_quotes_and_input_is_unchanged(self):
        path = self.write()
        before = path.read_bytes()
        self.assertEqual(quiz.validate_file(path), (1, []))
        self.assertEqual(path.read_bytes(), before)

    def test_utf8_bom_and_quoted_multiline_are_supported(self):
        row = valid_question()
        row[0] = "Eine Frage\nmit Kontext in einer zweiten Zeile?"
        path = self.write([quiz.HEADER, row], encoding="utf-8-sig")
        self.assertEqual(quiz.validate_file(path), (1, []))

    def test_exact_header_is_required(self):
        header = list(quiz.HEADER)
        header[10] = "Erklärung"
        _, errors = quiz.validate_file(self.write([header, valid_question()]))
        self.assertTrue(any("Kopfzeile" in e and "Datensatz 1, Zeile 1" in e for e in errors))

    def test_wrong_column_count_and_blank_record_fail(self):
        for row in [valid_question()[:-1], valid_question() + ["Zusatz"], []]:
            with self.subTest(row=row):
                _, errors = quiz.validate_file(self.write([quiz.HEADER, row]))
                self.assertTrue(any("elf Spalten" in e for e in errors))

    def test_nonempty_question_answers_and_explanation_are_required(self):
        for index in [0, 2, 4, 6, 8, 10]:
            with self.subTest(index=index):
                row = valid_question()
                row[index] = " \t"
                _, errors = quiz.validate_file(self.write([quiz.HEADER, row]))
                self.assertTrue(errors)

    def test_duplicate_options_fail_without_collapsing_case(self):
        row = valid_question()
        row[4] = " Eine richtige Aussage "
        _, errors = quiz.validate_file(self.write([quiz.HEADER, row]))
        self.assertTrue(any("unterschiedlich" in e for e in errors))
        row[2], row[4] = "variable", "Variable"
        self.assertEqual(quiz.validate_file(self.write([quiz.HEADER, row])), (1, []))

    def test_type_and_correctness_flags_are_exact(self):
        for index, value in [(1, "Single Choice"), (3, "true"), (5, "correct"), (3, "incorrect")]:
            with self.subTest(index=index, value=value):
                row = valid_question()
                row[index] = value
                self.assertTrue(quiz.validate_file(self.write([quiz.HEADER, row]))[1])

    def test_semicolons_inside_quoted_fields_are_rejected(self):
        for index in [0, 2, 10]:
            with self.subTest(index=index):
                row = valid_question()
                row[index] = "Text; trotz korrektem CSV-Quoting unzulässig"
                _, errors = quiz.validate_file(self.write([quiz.HEADER, row]))
                self.assertTrue(any("Semikolon" in e for e in errors))

    def test_malformed_quoting_fails_with_location(self):
        path = self.directory / "broken.csv"
        path.write_text(";".join(quiz.HEADER) + '\n"nicht abgeschlossen', encoding="utf-8")
        _, errors = quiz.validate_file(path)
        self.assertTrue(any("Ungültiges CSV" in e and "Datensatz 2, Zeile 2" in e for e in errors))

    def test_record_start_line_tracks_quoted_multiline(self):
        row = valid_question()
        row[0] = "Kontext\nFortsetzung"
        invalid = valid_question()
        invalid[1] = "wrong"
        _, errors = quiz.validate_file(self.write([quiz.HEADER, row, invalid]))
        self.assertTrue(any("Datensatz 3, Zeile 4" in e for e in errors))

    def test_empty_and_header_only_files_do_not_validate_a_quiz(self):
        for rows in [[], [quiz.HEADER]]:
            with self.subTest(rows=rows):
                count, errors = quiz.validate_file(self.write(rows))
                self.assertEqual(count, 0)
                self.assertTrue(errors)

    def test_unreadable_missing_and_non_utf8_inputs_fail(self):
        invalid = self.directory / "invalid.csv"
        invalid.write_bytes(b"\xff\xfe")
        for path in [self.directory / "missing.csv", self.directory, invalid]:
            with self.subTest(path=path):
                _, errors = quiz.validate_file(path)
                self.assertTrue(any(str(path) in e and "gelesen" in e for e in errors))

    def test_cli_processes_multiple_files_and_returns_nonzero_on_any_failure(self):
        good = self.write(name="good.csv")
        bad = self.write([quiz.HEADER], name="bad.csv")
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            result = quiz.main([str(bad), str(good)])
        self.assertEqual(result, 1)
        self.assertIn(str(good), stdout.getvalue())
        self.assertIn(str(bad), stderr.getvalue())

    def test_question_longer_than_limit_fails(self):
        row = valid_question()
        row[0] = "x" * (quiz.MAX_QUESTION + 1)
        _, errors = quiz.validate_file(self.write([quiz.HEADER, row]))
        self.assertTrue(any("Fragetext hat" in e for e in errors))
        row[0] = "x" * quiz.MAX_QUESTION
        self.assertEqual(quiz.validate_file(self.write([quiz.HEADER, row])), (1, []))

    def test_fixed_notation_hint_is_not_counted_when_configured(self):
        hint = "¬ steht für den Überstrich."
        row = valid_question()
        row[0] = f"{hint} " + "x" * quiz.MAX_QUESTION
        with mock.patch.object(quiz, "FIXED_NOTATION_HINTS", ()):
            _, errors = quiz.validate_file(self.write([quiz.HEADER, row]))
        self.assertTrue(any("Fragetext hat" in e for e in errors), "ohne Konfiguration zählt der Hinweis mit")
        with mock.patch.object(quiz, "FIXED_NOTATION_HINTS", (hint,)):
            self.assertEqual(quiz.validate_file(self.write([quiz.HEADER, row])), (1, []))
            row[0] = "Vorab: " + row[0]
            _, errors = quiz.validate_file(self.write([quiz.HEADER, row]))
            self.assertTrue(any("Fragetext hat" in e for e in errors), "nur ein Hinweis am Anfang entfällt")

    def test_option_and_total_limits_fail(self):
        row = valid_question()
        row[6] = "y" * (quiz.MAX_OPTION + 1)
        _, errors = quiz.validate_file(self.write([quiz.HEADER, row]))
        self.assertTrue(any("Antwort 3 hat" in e for e in errors))
        row = valid_question()
        row[0] = "x" * quiz.MAX_QUESTION
        rest = quiz.MAX_TOTAL - quiz.MAX_QUESTION + 1
        parts = [rest // 4 + (1 if i < rest % 4 else 0) for i in range(4)]
        self.assertLessEqual(max(parts), quiz.MAX_OPTION)
        row[2], row[4], row[6], row[8] = ("a" * parts[0], "b" * parts[1], "c" * parts[2], "d" * parts[3])
        _, errors = quiz.validate_file(self.write([quiz.HEADER, row]))
        self.assertEqual(len(errors), 1)
        self.assertIn(f"zusammen {quiz.MAX_TOTAL + 1} Zeichen", errors[0])

    def test_limits_default_to_course_constants(self):
        # Kurse dürfen die Standardwerte ändern; Limits() und CLI folgen ihnen.
        self.assertEqual(tuple(quiz.Limits()), (quiz.MAX_QUESTION, quiz.MAX_OPTION, quiz.MAX_TOTAL))
        self.assertTrue(all(value > 0 for value in quiz.Limits()))

    @mock.patch.multiple(quiz, MAX_QUESTION=120, MAX_OPTION=60, MAX_TOTAL=300)
    def test_custom_limits_via_argument_and_cli(self):
        row = valid_question()
        row[0] = "x" * 100
        row[2] = "y" * 50
        path = self.write([quiz.HEADER, row])
        self.assertEqual(quiz.validate_file(path), (1, []))
        _, errors = quiz.validate_file(path, limits=quiz.Limits(120, 45, 200))
        self.assertTrue(any("Antwort 1 hat 50" in e for e in errors))
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(quiz.main([str(path)]), 0)
            self.assertEqual(quiz.main(["--max-option", "45", str(path)]), 1)
            self.assertEqual(quiz.main(["--max-frage", "99", str(path)]), 1)
            self.assertEqual(quiz.main(["--max-gesamt", "150", str(path)]), 1)
            with self.assertRaises(SystemExit):
                quiz.main(["--max-gesamt", "0", str(path)])

    def test_trailing_notation_hint_is_not_counted_when_configured(self):
        hint = "(␣ steht für ein Leerzeichen)"
        row = valid_question()
        row[0] = "x" * quiz.MAX_QUESTION + " " + hint
        with mock.patch.object(quiz, "FIXED_NOTATION_HINTS", ()):
            _, errors = quiz.validate_file(self.write([quiz.HEADER, row]))
        self.assertTrue(any("Fragetext hat" in e for e in errors))
        with mock.patch.object(quiz, "FIXED_NOTATION_HINTS", (hint,)):
            self.assertEqual(quiz.validate_file(self.write([quiz.HEADER, row])), (1, []))

    def test_significant_whitespace_must_be_visible(self):
        for index, value in [(4, "|  -2.5|"), (6, "-2.5 "), (2, " Antwort"), (0, "Frage\tmit Tab?"), (10, "Zwei  Leerzeichen")]:
            with self.subTest(index=index, value=value):
                row = valid_question()
                row[index] = value
                _, errors = quiz.validate_file(self.write([quiz.HEADER, row]))
                self.assertTrue(any("Leerzeichen" in e and "␣" in e for e in errors))
        row = valid_question()
        row[0] = "Ausgabe? (␣ steht für ein Leerzeichen)"
        row[4] = "|␣␣-2.5|"
        self.assertEqual(quiz.validate_file(self.write([quiz.HEADER, row])), (1, []))

    def test_double_pipe_must_be_replaced(self):
        for index in [0, 2, 10]:
            with self.subTest(index=index):
                row = valid_question()
                row[index] = "Wert von a || b?"
                _, errors = quiz.validate_file(self.write([quiz.HEADER, row]))
                self.assertTrue(any("||" in e and "‖" in e for e in errors))
        row = valid_question()
        row[0] = "Wert von a ‖ b? (‖ steht für das logische ODER)"
        self.assertEqual(quiz.validate_file(self.write([quiz.HEADER, row])), (1, []))

    def test_explanation_length_is_not_limited(self):
        row = valid_question()
        row[10] = ("Lange Erläuterung. " * 40).strip()
        self.assertEqual(quiz.validate_file(self.write([quiz.HEADER, row])), (1, []))

    def test_length_check_can_be_disabled(self):
        row = valid_question()
        row[0] = "x" * (quiz.MAX_TOTAL + 1)
        path = self.write([quiz.HEADER, row])
        self.assertEqual(quiz.validate_file(path, check_length=False), (1, []))
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(quiz.main([str(path)]), 1)
            self.assertEqual(quiz.main(["--ohne-laengen", str(path)]), 0)

    def test_cli_valid_file_returns_zero(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(quiz.main([str(self.write())]), 0)


if __name__ == "__main__":
    unittest.main()
