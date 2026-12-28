import os

import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "openrouter/free"
SYSTEM_PROMPT = (
    "Ты преподаватель Python на 3 курсе. "
    "Придумываешь экзаменационные вопросы средней сложности на русском языке. "
    "Пиши только вопросы, без ответов."
)


def ask_ai(prompt: str) -> str:
    """Отправляет запрос ИИ и возвращает текст ответа."""
    response = requests.post(
        URL,
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": MODEL,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ],
        },
        timeout=40,
    )
    response.raise_for_status()
    data = response.json()
    return data["choices"][0]["message"]["content"] or ""


def parse_questions(answer: str) -> list[dict]:
    """Превращает ответ ИИ в список вопросов."""
    questions = []
    for line in answer.splitlines():
        if "|" not in line:
            continue
        question_type, text = line.split("|", 1)
        question_type = question_type.strip(" *-.0123456789").lower()
        text = text.strip()
        if question_type in ("теория", "практика") and text:
            questions.append({"text": text, "type": question_type})
    return questions


def generate_questions(filename: str) -> list[dict]:
    """Придумывает вопросы по тексту лекции из файла."""
    with open(filename, encoding="utf-8") as file:
        lecture = file.read()

    prompt = (
        "Составь по лекции 6 вопросов по теории и 4 практических задания. "
        "Каждый вопрос пиши одной строкой, без нумерации, в таком виде:\n"
        "теория | текст вопроса\n"
        "практика | текст задания\n\n"
        "Вопрос должен быть коротким, до 15 слов. "
        "Не добавляй в него объяснения, подсказки и ответы.\n"
        "Плохо: теория | Объясните метод append(), который добавляет элемент в конец\n"
        "Хорошо: теория | Что делает метод append()?\n"
        "Хорошо: практика | Напишите функцию, которая находит максимум в списке\n\n"
        f"Лекция:\n{lecture}"
    )
    for _ in range(3):
        try:
            questions = parse_questions(ask_ai(prompt))
        except (requests.RequestException, KeyError):
            print("ИИ не ответил, пробую ещё раз...")
            continue
        if questions:
            return questions
        print("ИИ ответил не по формату, пробую ещё раз...")

    return []


def approve_questions(questions: list[dict]) -> list[dict]:
    """Показывает вопросы и оставляет только одобренные."""
    approved = []
    for number, question in enumerate(questions, start=1):
        print(f"\n{number}. [{question['type']}] {question['text']}")
        answer = input("Добавить? (да/нет): ").strip().lower()
        if answer == "да":
            approved.append(question)
    return approved
