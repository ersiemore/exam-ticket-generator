"""Генератор экзаменационных билетов."""

import random


def split_questions(questions: list[dict]) -> tuple[list[dict], list[dict]]:
    """Делит вопросы на теорию и практику."""
    theory = []
    practice = []
    for question in questions:
        if question["type"].lower() == "теория":
            theory.append(question)
        elif question["type"].lower() == "практика":
            practice.append(question)

    return theory, practice


def generate_tickets(questions: list[dict], count: int) -> list[list[dict]]:
    """Собирает билеты: 2 вопроса по теории и 1 по практике.

    Если вопросов не хватает, возвращает пустой список.
    """
    tickets = []
    theory, practice = split_questions(questions)
    if len(theory) < 2 or len(practice) < 1:
        print("Недостаточно вопросов для билета")
        return tickets

    for _ in range(count):
        ticket = random.sample(theory, 2) + random.sample(practice, 1)
        tickets.append(ticket)

    return tickets


def print_tickets(tickets: list[list[dict]]) -> None:
    """Выводит билеты в консоль."""
    for ticket_number, ticket in enumerate(tickets, start=1):
        print(f"Билет №{ticket_number}")
        for question_number, quest in enumerate(ticket, start=1):
            print(f"{question_number}. {quest['text']}")

        print()
