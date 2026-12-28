"""Запуск программы и меню."""

from ai_service import approve_questions, generate_questions
from exporter import save_tickets, save_tickets_word
from generator import generate_tickets, print_tickets
from storage import load_questions, save_questions




def ask_count() -> int:
    """Спрашивает количество билетов, пока не введут число больше нуля."""
    while True:
        try:
            count = int(input("Введите количество билетов: "))
        except ValueError:
            print("Нужно ввести целое число")
            continue
        if count > 0:
            return count
        print("Число должно быть больше нуля!")


def create_tickets() -> None:
    """Создаёт билеты, печатает их и сохраняет в файл."""
    tickets = generate_tickets(load_questions(), ask_count())
    if tickets:
        print_tickets(tickets)
        filename = "tickets.txt"
        save_tickets(tickets, filename)
        save_tickets_word(tickets, "tickets.docx")
        print(f"Билеты сохранены в файлы {filename} и tickets.docx")



def show_questions() -> None:
    """Печатает все сохранённые вопросы."""
    questions = load_questions()
    if not questions:
        print("Вопросов пока нет")
    for number, question in enumerate(questions, start=1):
        print(f"{number}. [{question['type']}] {question['text']}")


def add_ai_questions() -> None:
    """Получает вопросы от ИИ и сохраняет те, что одобрил преподаватель."""
    print("ИИ читает лекцию, это может занять пару минут...")
    try:
        new_questions = generate_questions("lecture.txt")
    except FileNotFoundError:
        print("Не найден файл lecture.txt")
        return
    if not new_questions:
        print("Не удалось получить вопросы от ИИ. Остальные функции работают.")
        return

    approved = approve_questions(new_questions)
    save_questions(load_questions() + approved)
    print(f"Добавлено вопросов: {len(approved)}")


def main() -> None:
    """Показывает меню и выполняет выбранное действие."""
    while True:
        print("\n1. Создать билеты")
        print("2. Показать вопросы")
        print("3. Добавить вопросы с помощью ИИ")
        print("0. Выход")
        choice = input("Выберите действие: ").strip()

        if choice == "1":
            create_tickets()
        elif choice == "2":
            show_questions()
        elif choice == "3":
            add_ai_questions()
        elif choice == "0":
            break
        else:
            print("Такого пункта нет")



if __name__ == "__main__":
    main()
