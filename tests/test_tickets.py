import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from docx import Document

import storage
from exporter import save_tickets, save_tickets_word
from generator import generate_tickets


QUESTIONS = [
    {"type": "теория", "text": "Что такое список?"},
    {"type": "теория", "text": "Что делает оператор &?"},
    {"type": "практика", "text": "Выведите все x < 10."},
]


class TicketTests(unittest.TestCase):
    def test_ticket_composition(self):
        tickets = generate_tickets(QUESTIONS, 5)
        self.assertEqual(len(tickets), 5)
        for ticket in tickets:
            self.assertCountEqual(ticket[:2], QUESTIONS[:2])
            self.assertEqual(ticket[2:], QUESTIONS[2:])

    def test_incomplete_question_bank(self):
        with patch("builtins.print"):
            self.assertEqual(generate_tickets(QUESTIONS[:2], 1), [])
            self.assertEqual(generate_tickets(QUESTIONS[1:], 1), [])

    def test_question_storage(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "questions.json"
            with patch.object(storage, "FILENAME", path):
                self.assertEqual(storage.load_questions(), [])
                storage.save_questions(QUESTIONS)
                self.assertEqual(storage.load_questions(), QUESTIONS)

    def test_text_export(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "tickets.txt"
            save_tickets([QUESTIONS], str(path))
            text = path.read_text(encoding="utf-8")
        self.assertIn("Билет №1", text)
        self.assertIn("3. Выведите все x < 10.", text)

    def test_word_export_preserves_special_characters(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "tickets.docx"
            save_tickets_word([QUESTIONS, QUESTIONS], str(path))
            paragraphs = [p.text for p in Document(path).paragraphs]
        self.assertIn("Билет №2", paragraphs)
        self.assertEqual(paragraphs.count("2. Что делает оператор &?"), 2)
        self.assertEqual(paragraphs.count("3. Выведите все x < 10."), 2)

    def test_question_parser_offline(self):
        with patch("dotenv.load_dotenv"):
            from ai_service import parse_questions

        answer = """1. Теория | Что такое список?
        лишняя строка
        пример | Пропустить
        теория |
        - практика | Выведите все x < 10."""
        self.assertEqual(parse_questions(answer), [QUESTIONS[0], QUESTIONS[2]])
