"""Окно программы."""


from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QSpinBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
    QMessageBox,
    QTextEdit,
)

from exporter import save_tickets_word
from generator import generate_tickets
from storage import load_questions



class MainWindow(QWidget):
    """Главное окно."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Генератор экзаменационных билетов")
        self.resize(600, 500)

        self.count_input = QSpinBox()
        self.count_input.setRange(1, 100)
        self.count_input.setValue(5)


        self.create_button = QPushButton("Создать билеты")
        self.create_button.clicked.connect(self.create_tickets)
        self.questions_button = QPushButton("Показать вопросы")
        self.questions_button.clicked.connect(self.show_questions)
        self.exit_button = QPushButton("Выход")
        self.exit_button.clicked.connect(self.close)



        self.result_text = QTextEdit()
        self.result_text.setReadOnly(True)

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Количество билетов:"))
        layout.addWidget(self.count_input)
        layout.addWidget(self.create_button)
        layout.addWidget(self.questions_button)
        layout.addWidget(self.result_text)
        layout.addWidget(self.exit_button)

    def create_tickets(self) -> None:
        """Создаёт билеты и сохраняет их в Word документ"""
        count = self.count_input.value()
        tickets = generate_tickets(load_questions(), count)
        if not tickets:
            QMessageBox.warning(self, "Ошибка", "Недостаточно вопросов для билета")
            return
        self.show_tickets(tickets)
        save_tickets_word(tickets, "tickets.docx")
        QMessageBox.information(self, "Готово", "Билеты сохранены в tickets.docx")


    def show_tickets(self, tickets: list[list[dict]]) -> None:
        """Показывает билеты в окне"""
        lines = []
        for ticket_number, ticket in enumerate(tickets, start=1):
            lines.append(f"Билет №{ticket_number}")
            for question_number, quest in enumerate(ticket, start=1):
                lines.append(f"{question_number}. {quest['text']}")
            lines.append("")

        self.result_text.setPlainText("\n".join(lines))

    def show_questions(self) -> None:
        """Показывает все вопросы в окне."""
        questions = load_questions()
        lines = []
        for number, question in enumerate(questions, start=1):
            lines.append(f"{number}. [{question['type']}] {question['text']}")
        self.result_text.setPlainText("\n".join(lines))


if __name__ == "__main__":
    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()