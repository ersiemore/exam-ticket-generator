"""Хранение вопросов в файле."""

import json

FILENAME = "questions.json"


def load_questions() -> list[dict]:
    """Читает вопросы из файла."""
    try:
        with open(FILENAME, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_questions(questions: list[dict]) -> None:
    """Записывает вопросы в файл."""
    with open(FILENAME, "w", encoding="utf-8") as file:
        json.dump(questions, file, ensure_ascii=False, indent=4)
