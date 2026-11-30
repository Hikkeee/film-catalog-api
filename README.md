# Film Catalog API

REST API для каталога фильмов: хранит записи в SQLite, проверяет входные данные и поддерживает фильтрацию и сортировку.

## Возможности

- Создание, просмотр, изменение и удаление фильма.
- Получение списка с фильтрами по жанру, рейтингу и диапазону года выпуска.
- Сортировка списка по названию, году выпуска или рейтингу.
- Проверка полей через Pydantic и ограничений на уровне базы данных.
- Управление схемой базы данных через Alembic.

## Технологический стек

Python 3.10+, FastAPI, Pydantic, SQLAlchemy 2, SQLite, Alembic, Uvicorn.

## Структура проекта

```text
film-catalog-api/
├── alembic/
│   ├── versions/0001_create_movies.py
│   ├── env.py
│   └── script.py.mako
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
├── .gitignore
├── alembic.ini
├── README.md
└── requirements.txt
```

## Быстрый старт

```bash
git clone https://github.com/Hikkeee/film-catalog-api.git
cd film-catalog-api
python -m venv .venv
```

Активируйте окружение: в Windows PowerShell — `.venv\Scripts\Activate.ps1`, в macOS/Linux — `source .venv/bin/activate`.

```bash
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```

API будет доступно по адресу `http://127.0.0.1:8000`, интерактивная документация — `http://127.0.0.1:8000/docs`.

## Основные эндпоинты

| Метод | Путь | Назначение |
|---|---|---|
| `GET` | `/movies` | Список фильмов, фильтрация и сортировка |
| `GET` | `/movies/{movie_id}` | Получить фильм по ID |
| `POST` | `/movies` | Добавить фильм |
| `PUT` | `/movies/{movie_id}` | Полностью обновить фильм |
| `DELETE` | `/movies/{movie_id}` | Удалить фильм |

Пример тела для `POST /movies` и `PUT /movies/{movie_id}`:

```json
{
  "title": "Solaris",
  "genre": "science fiction",
  "release_year": 1972,
  "rating": 8
}
```

## Фильтрация и сортировка

`GET /movies` принимает необязательные параметры `genre`, `min_rating`, `year_from`, `year_to`, `sort_by` и `order`.

```text
GET /movies?genre=drama&min_rating=7&year_from=1990&sort_by=rating&order=desc
```

Допустимые поля сортировки: `title`, `release_year`, `rating`. Порядок: `asc` или `desc`.

## Модель данных

Таблица `movies` содержит `id` (первичный ключ), `title`, `genre`, `release_year` и целочисленный `rating` от 0 до 10. Для ускорения фильтрации и поиска индексированы название, жанр и год выпуска.

## Ограничения базы данных

- Название не может быть пустым или состоять только из пробелов.
- Год выпуска должен находиться в диапазоне 1888–2100.
- Рейтинг должен находиться в диапазоне 0–10.
- Пара «название + год выпуска» уникальна.
- Поля названия, жанра, года и рейтинга обязательны.

