"""Готовит макет Word для GitHub Pages по шаблону настольной программы."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

from exporter import save_tickets_word


def prepare_demo():
    ticket = [{"text": f"__Q{i}__"} for i in range(3)]
    with TemporaryDirectory() as folder:
        name = str(Path(folder) / "sample.docx")
        save_tickets_word([ticket], name)
        with ZipFile(name) as sample:
            xml = sample.read("word/document.xml").decode()
        start = xml.index("<w:body>") + len("<w:body>")
        end = xml.index("<w:sectPr")
        header, first, footer = xml[:start], xml[start:end], xml[end:]

        # У первого билета на листе есть разрыв страницы перед заголовком.
        save_tickets_word([ticket, ticket], name)
        with ZipFile(name) as sample:
            xml = sample.read("word/document.xml").decode()
            if not xml.startswith(header + first) or not xml.endswith(footer):
                raise ValueError("Проверьте структуру шаблона билета")
            following = xml[end:-len(footer)]
            layout = {
                "header": header,
                "first": first.replace("Билет №1", "Билет №__N__"),
                "following": following.replace("Билет №2", "Билет №__N__"),
                "footer": footer,
            }
            for block in (layout["first"], layout["following"]):
                if any(block.count(tag) != 1 for tag in ("__N__", "__Q0__", "__Q1__", "__Q2__")):
                    raise ValueError("В шаблоне нет номера билета или вопроса")

            with ZipFile("_site/word.zip", "w", ZIP_DEFLATED) as output:
                output.writestr("layout.json", json.dumps(layout, ensure_ascii=False))
                for path in sample.namelist():
                    if path != "word/document.xml":
                        output.writestr(path, sample.read(path))


if __name__ == "__main__":
    prepare_demo()
