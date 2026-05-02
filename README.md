# FastAPI KR4

Проект закрывает задания по Alembic, пользовательским ошибкам, валидации запросов и асинхронным тестам FastAPI.

## Установка

```bash
pip install -e .[test]
```

## Запуск приложения

```bash
uvicorn app.main:app --reload
```

## Тесты

```bash
pytest
```

## Alembic и база данных

Миграции находятся в папке `alembic/versions`.

Пример последовательности для демонстрации задания 9.1:

```bash
alembic upgrade 0001_create_product_table
python scripts/seed_initial_products.py
alembic upgrade head
```

## Проверка API

- `POST /users` создает пользователя в in-memory хранилище.
- `GET /users/{user_id}` возвращает пользователя или `404`.
- `DELETE /users/{user_id}` удаляет пользователя или возвращает `404`.
- `POST /validation/users` демонстрирует кастомную обработку ошибок валидации.
- `GET /custom-errors/a` и `GET /custom-errors/b/{resource_id}` демонстрируют пользовательские исключения.
