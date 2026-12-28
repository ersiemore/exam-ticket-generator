from docxtpl import DocxTemplate

def save_tickets(tickets: list[list[dict]], filename: str) -> None:
    """Сохраняет билеты в текстовый файл."""
    with open(filename, "w", encoding="utf-8") as file:
        for ticket_number, ticket in enumerate(tickets, start=1):
            file.write(f"Билет №{ticket_number}\n")
            for question_number, quest in enumerate(ticket, start=1):
                file.write(f"{question_number}. {quest['text']}\n")
            file.write("\n")


def save_tickets_word(tickets: list[list[dict]], filename: str) -> None:
    """Сохраняет билеты в Word по шаблону."""
    data = []
    for ticket_number, ticket in enumerate(tickets, start=1):
        data.append({"number": ticket_number, "questions": ticket})

    document = DocxTemplate("template.docx")
    document.render({"tickets": data}, autoescape=True)
    document.save(filename)
