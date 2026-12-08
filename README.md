# markdown-site-kit

Минималистичный генератор статических сайтов: превращает Markdown-файлы в HTML-страницы с навигацией и адаптивным CSS.

## Возможности
- Один Markdown-файл — одна HTML-страница.
- Заголовок страницы берётся из первого H1.
- Автоматическая главная страница со ссылками.
- Поддержка fenced code blocks и таблиц.
- Никакой базы данных или backend-сервера.

## Запуск
Требуется Python 3.10+.

~~~bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python sitegen.py --source content --output dist
~~~

Открой dist/index.html в браузере или загрузи папку dist на статический хостинг.

## Тесты
~~~bash
pip install pytest
pytest
~~~

Генератор рассчитан на доверенный Markdown-контент. Если принимаешь пользовательский Markdown, добавь HTML-санитизацию перед публикацией.

---

# English

A minimal static site generator that converts Markdown files into HTML pages with navigation and responsive CSS.

## Features
- One Markdown file becomes one HTML page.
- The first H1 is used as the page title.
- Generates an index page with links.
- Supports fenced code blocks and tables.
- No database or backend server required.

## Run
Requires Python 3.10+.

~~~bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python sitegen.py --source content --output dist
~~~

Open dist/index.html in a browser or upload the dist directory to any static hosting provider.

## Tests
~~~bash
pip install pytest
pytest
~~~

The generator is intended for trusted Markdown content. If you publish user-submitted Markdown, add HTML sanitization first.