"""Точка входа для переносимой сборки PyInstaller."""

import os
import sys
from pathlib import Path

from PySide6.QtWidgets import QApplication, QMessageBox

from gui import MainWindow


def main() -> int:
    # Проводник и файловые менеджеры могут задать другую рабочую папку.
    if getattr(sys, "frozen", False):
        os.chdir(Path(sys.executable).parent)
    app = QApplication([])
    window = MainWindow()
    window.show()
    if sys.argv[1:] == ["--smoke-test"]:
        if Path("tickets.docx").exists():
            raise FileExistsError("Проверка не перезаписывает готовые билеты")
        QMessageBox.information = lambda *args: None
        window.create_tickets()
        return 0
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
