[![Генератор экзаменационных билетов на Python с экспортом в Word](docs/images/cover.png)](https://ersiemore.github.io/exam-ticket-generator/)

<p align="center">
  <strong><a href="https://ersiemore.github.io/exam-ticket-generator/">Составить билеты в браузере</a></strong>
  &nbsp; · &nbsp; <a href="https://github.com/ersiemore/exam-ticket-generator/releases/latest">Скачать программу</a>
  &nbsp; · &nbsp; <a href="https://ersiemore.github.io/exam-ticket-generator/examples/example.pdf">Посмотреть пример PDF</a>
</p>

<p align="center">
  <a href="https://github.com/ersiemore/exam-ticket-generator/actions/workflows/tests.yml"><img src="https://github.com/ersiemore/exam-ticket-generator/actions/workflows/tests.yml/badge.svg" alt="Тесты"></a>
  <a href="https://github.com/ersiemore/exam-ticket-generator/actions/workflows/build.yml"><img src="https://github.com/ersiemore/exam-ticket-generator/actions/workflows/build.yml/badge.svg" alt="Сборка Windows и Linux"></a>
  <a href="https://github.com/ersiemore/exam-ticket-generator/actions/workflows/pages.yml"><img src="https://github.com/ersiemore/exam-ticket-generator/actions/workflows/pages.yml/badge.svg" alt="Публикация демо"></a>
</p>

Преподаватель выбирает количество билетов и получает готовый документ Word. В каждом билете **два разных вопроса по теории и одно практическое задание**. В комплекте 23 вопроса и задания по Python. Для другого предмета можно заменить список вопросов и отредактировать шаблон в Word.

## Попробовать без установки

Откройте [генератор](https://ersiemore.github.io/exam-ticket-generator/), задайте от 1 до 100 билетов и пролистайте их стрелками. Кнопка **Перемешать** создаёт новый набор. **Скачать Word** сохраняет все билеты в одном файле `tickets.docx`. Документ формируется в браузере, ключ API не нужен.

<details>
<summary>Посмотреть веб-версию</summary>

[![Веб-версия с выбором количества билетов и просмотром вопросов](docs/images/web.png)](https://ersiemore.github.io/exam-ticket-generator/)

</details>

## Настольная программа

| Создание билетов | Просмотр вопросов |
|:---:|:---:|
| [![Окно PySide6 с двумя готовыми билетами](docs/images/tickets.png)](docs/images/tickets.png) | [![Вопросы по теории и практические задания в окне программы](docs/images/questions.png)](docs/images/questions.png) |

| Платформа | Скачать | Запустить |
|---|---|---|
| Windows x64 | [Архив ZIP](https://github.com/ersiemore/exam-ticket-generator/releases/latest/download/ExamTickets-windows-x64.zip) | `ExamTickets.exe` |
| Linux x64 | [Архив TAR.GZ](https://github.com/ersiemore/exam-ticket-generator/releases/latest/download/ExamTickets-linux-x64.tar.gz) | `./ExamTickets` |
| macOS | [Исходный код](https://github.com/ersiemore/exam-ticket-generator/archive/refs/heads/main.zip) | [Инструкция для Python](#из-исходников) |

1. Распакуйте архив целиком в папку, куда можно сохранять файлы. Готовые сборки работают без интернета и установки Python.
2. Откройте программу, укажите количество и нажмите **Создать билеты**.
3. В этой же папке откройте `tickets.docx` в Word или LibreOffice. Для следующего набора закройте документ. Если хотите сохранить предыдущий, сначала переименуйте его.

Сборка Linux подготовлена на Ubuntu 24.04. На более старых системах можно запустить программу из исходников.

## Как выглядит результат

[Открыть лист А4 в PDF](https://ersiemore.github.io/exam-ticket-generator/examples/example.pdf) · [Скачать редактируемый DOCX](https://ersiemore.github.io/exam-ticket-generator/examples/example.docx)

Шаблон рассчитан на пять билетов на листе с линиями для разрезания. Вопросы в разных билетах могут повторяться. Если формулировки длинные, проверьте разбиение на страницы перед печатью.

### Свой предмет и вопросы

Откройте [questions.json](questions.json) в текстовом редакторе. Сохраните список в UTF-8. Для генерации нужны как минимум две разные записи с типом `теория` и одна с типом `практика`.

```json
[
  {"type": "теория", "text": "Что такое список?"},
  {"type": "теория", "text": "Что делает метод append()?"},
  {"type": "практика", "text": "Переверните строку."}
]
```

В [template.docx](template.docx) замените название учебного заведения в обеих шапках, предмет, группу и имя преподавателя. Сохраните все метки в фигурных скобках.

<details>
<summary>Как устроен шаблон Word</summary>

| Метка | Назначение |
|---|---|
| `{{ ticket.number }}` | Номер билета |
| `{{ loop.index }}` | Номер вопроса в билете |
| `{{ q.text }}` | Текст вопроса |
| `{%p if loop.index0 is divisibleby 5 %}` | Начало очередной группы из пяти билетов |

</details>

## Из исходников

Понадобится Python 3.10 или новее. Скачайте [архив с кодом](https://github.com/ersiemore/exam-ticket-generator/archive/refs/heads/main.zip) и распакуйте его или клонируйте репозиторий.

```bash
git clone https://github.com/ersiemore/exam-ticket-generator.git
cd exam-ticket-generator
```

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe gui.py
```

**Linux и macOS**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python gui.py
```

Замените `gui.py` на `main.py` в последней команде для запуска консольного меню. Консоль дополнительно сохраняет билеты в `tickets.txt`.

### Вопросы по тексту лекции

В консольной версии есть дополнительный пункт **3. Добавить вопросы с помощью ИИ**. Только он требует интернет и личный ключ OpenRouter.

1. Скопируйте [.env.example](.env.example) в `.env`. Укажите свой ключ в переменной `OPENROUTER_API_KEY`. Храните этот файл только на компьютере.
2. Поместите лекцию в [lecture.txt](lecture.txt). При выборе пункта 3 её текст отправляется в OpenRouter. Используйте материал, который можно передавать внешнему сервису.
3. Просмотрите предложенные вопросы. В `questions.json` добавятся только те, на которые вы ответили **да**.

## Устройство проекта

| Файлы | За что отвечают |
|---|---|
| [gui.py](gui.py), [main.py](main.py) | Окно PySide6 и консольное меню |
| [generator.py](generator.py), [storage.py](storage.py) | Выбор вопросов и работа с JSON |
| [exporter.py](exporter.py) | Сохранение в Word через docxtpl и в текстовый файл |
| [ai_service.py](ai_service.py) | Запрос к OpenRouter и проверка предложенных вопросов |
| [docs](docs), [scripts/prepare_demo.py](scripts/prepare_demo.py) | Страница GitHub Pages и подготовка макета из шаблона программы |
| [tests](tests), [GitHub Actions](.github/workflows) | Автоматические тесты, сборка программ и публикация сайта |

Тесты проверяют состав билета, обработку неполного списка, чтение и запись JSON, экспорт в TXT и DOCX, а также разбор ответа ИИ без обращения к API. Запустите их в активированном виртуальном окружении.

```bash
python -m unittest discover -s tests -v
```

Веб-версия использует шрифт [Manrope](docs/fonts/LICENSE.txt) и библиотеку [fflate](https://ersiemore.github.io/exam-ticket-generator/fflate-LICENSE.txt) для упаковки документа Word.
