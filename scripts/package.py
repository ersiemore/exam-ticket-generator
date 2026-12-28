"""Проверяет переносимую сборку и создаёт архив для GitHub Releases."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

from docx import Document

windows = sys.platform == "win32"
platform = "windows" if windows else "linux"
folder = Path("dist/ExamTickets")
program = folder / ("ExamTickets.exe" if windows else "ExamTickets")
for item in ("template.docx", "questions.json"):
    shutil.copy2(item, folder)
shutil.copy2("scripts/README.txt", folder)

subprocess.run(
    [program, "--smoke-test"],
    check=True,
    timeout=60,
    env={**os.environ, "QT_QPA_PLATFORM": "offscreen"},
)
output = folder / "tickets.docx"
document = Document(output)
numbers = [p.text for p in document.paragraphs if p.text.startswith("Билет №")]
if numbers != [f"Билет №{i}" for i in range(1, 6)]:
    raise RuntimeError("В документе должно быть 5 билетов")
output.unlink()

shutil.make_archive(
    f"dist/ExamTickets-{platform}-x64",
    "zip" if windows else "gztar",
    root_dir=folder.parent,
    base_dir=folder.name,
)
