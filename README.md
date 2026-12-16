# Business API — Customers

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Pydantic](https://img.shields.io/badge/Pydantic-v2-E92063?logo=pydantic&logoColor=white)](https://docs.pydantic.dev/)
[![JWT](https://img.shields.io/badge/Auth-JWT-000000?logo=jsonwebtokens&logoColor=white)](https://jwt.io/)
[![Tests](https://img.shields.io/badge/tests-10%20passed-brightgreen)](#тестирование)
[![Coverage](https://img.shields.io/badge/coverage-91%25-yellowgreen)](#покрытие-кода)
[![License](https://img.shields.io/badge/license-MIT-blue)](#лицензия)

> REST API для учёта клиентов (контрагентов) на **FastAPI** с **JWT-аутентификацией**, автоматической **OpenAPI-документацией** и **автоматизированными тестами**.

---

## Содержание

- [О проекте](#о-проекте)
- [Стек технологий](#стек-технологий)
- [Структура проекта](#структура-проекта)
- [Быстрый старт](#быстрый-старт)
- [Аутентификация](#аутентификация)
- [Эндпоинты](#эндпоинты)
- [Модель данных](#модель-данных)
- [Примеры запросов](#примеры-запросов)
- [Тестирование](#тестирование)
- [Покрытие кода](#покрытие-кода)
- [Документация API](#документация-api)
- [Лицензия](#лицензия)

---

## О проекте

**Business API — Customers** — учебный REST-сервис для ведения картотеки клиентов (контрагентов). Реализованы все CRUD-операции, защищённые JWT-аутентификацией, валидация входных данных через Pydantic, автоматическая документация Swagger UI / ReDoc и набор тестов на `pytest`.

**Ключевые возможности:**

- ✅ Полный CRUD для сущности **Customer**
- ✅ JWT-аутентификация (выдача токена + защита эндпоинтов)
- ✅ Валидация полей (`EmailStr`, шаблон телефона, перечисление сегментов)
- ✅ Пагинация списка (`?skip=&limit=`)
- ✅ Проверка уникальности email
- ✅ Семантичные HTTP-статус-коды (200 / 201 / 204 / 400 / 401 / 404 / 422)
- ✅ Автоматическая OpenAPI-документация (`/docs`, `/redoc`)
- ✅ 10 тестов `pytest`, покрытие 91%

---

## Стек технологий

| Компонент | Назначение |
|---|---|
| [FastAPI](https://fastapi.tiangolo.com/) | Веб-фреймворк, автогенерация OpenAPI |
| [uvicorn](https://www.uvicorn.org/) | ASGI-сервер |
| [Pydantic v2](https://docs.pydantic.dev/) | Валидация и сериализация моделей |
| [python-jose](https://python-jose.readthedocs.io/) | Подпись и проверка JWT |
| [pytest](https://docs.pytest.org/) | Автоматизированное тестирование |
| [httpx](https://www.python-httpx.org/) | HTTP-клиент для `TestClient` |
| [pytest-cov](https://pytest-cov.readthedocs.io/) | Измерение покрытия кода |

---

## Структура проекта

```
project/
├── app/
│   ├── __init__.py
│   ├── main.py          # точка входа, FastAPI-приложение
│   ├── models.py        # Pydantic-модели
│   ├── auth.py          # JWT-логика
│   └── routes.py        # CRUD-эндпоинты
├── tests/
│   └── test_api.py      # 10 тестов pytest
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Быстрый старт

### 1. Клонирование репозитория

```bash
git clone https://github.com/<username>/business-api-customers.git
cd business-api-customers
```

### 2. Виртуальное окружение

```bash
python3 -m venv .venv
source .venv/bin/activate        # macOS / Linux
# .venv\Scripts\activate         # Windows
```

### 3. Установка зависимостей

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Запуск сервера

```bash
uvicorn app.main:app --reload
```

Сервер будет доступен по адресу **http://127.0.0.1:8000**.

### 5. Документация

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

---

## Аутентификация

Сервис использует **JWT (HS256)**. Токен живёт **30 минут** и передаётся в заголовке:

```
Authorization: Bearer <access_token>
```

### Учебные учётные данные

| Поле | Значение |
|---|---|
| `username` | `admin` |
| `password` | `secret` |

> ⚠️ В учебных целях пользователь захардкожен в `app/auth.py`. В production-решении используется БД пользователей и хеширование паролей (bcrypt).

### Как получить токен

```bash
curl -X POST http://127.0.0.1:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "secret"}'
```

Ответ:

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

---

## Эндпоинты

| Метод | Путь | Назначение | Аутентификация |
|---|---|---|---|
| `POST` | `/api/v1/auth/login` | Получение JWT по логину/паролю | ❌ Нет |
| `GET` | `/api/v1/customers` | Список клиентов (`?skip=&limit=`) | ✅ Да |
| `GET` | `/api/v1/customers/{id}` | Клиент по идентификатору | ✅ Да |
| `POST` | `/api/v1/customers` | Создание клиента | ✅ Да |
| `PUT` | `/api/v1/customers/{id}` | Полное обновление клиента | ✅ Да |
| `DELETE` | `/api/v1/customers/{id}` | Удаление клиента | ✅ Да |

### Параметры пагинации

| Параметр | Тип | По умолчанию | Ограничения |
|---|---|---|---|
| `skip` | int | `0` | `≥ 0` |
| `limit` | int | `10` | `1…100` |

---

## Модель данных

### Customer

| Поле | Тип | Ограничения | Описание |
|---|---|---|---|
| `id` | `int` | генерируется сервером | Первичный ключ |
| `name` | `str` | 2–100 символов | Наименование контрагента |
| `email` | `EmailStr` | уникальный | Контактный email |
| `phone` | `str` | шаблон `^\+7\d{10}$` | Телефон в формате `+7XXXXXXXXXX` |
| `segment` | `Literal` | `VIP` / `Standard` / `New` | Сегмент клиента |

### Статус-коды

| Код | Когда возвращается |
|---|---|
| `200 OK` | Успешное чтение / обновление |
| `201 Created` | Клиент создан |
| `204 No Content` | Клиент удалён |
| `400 Bad Request` | Дублирующийся email |
| `401 Unauthorized` | Нет токена / невалидный / истёкший токен |
| `404 Not Found` | Клиент с указанным ID не найден |
| `422 Unprocessable Entity` | Ошибка валидации полей |

---

## Примеры запросов

### Создать клиента

```bash
curl -X POST http://127.0.0.1:8000/api/v1/customers \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "ООО Ромашка",
    "email": "romashka@example.com",
    "phone": "+79991234567",
    "segment": "VIP"
  }'
```

Ответ `201 Created`:

```json
{
  "name": "ООО Ромашка",
  "email": "romashka@example.com",
  "phone": "+79991234567",
  "segment": "VIP",
  "id": 1
}
```

### Получить список с пагинацией

```bash
curl http://127.0.0.1:8000/api/v1/customers?skip=0&limit=10 \
  -H "Authorization: Bearer <TOKEN>"
```

### Получить клиента по ID

```bash
curl http://127.0.0.1:8000/api/v1/customers/1 \
  -H "Authorization: Bearer <TOKEN>"
```

### Обновить клиента

```bash
curl -X PUT http://127.0.0.1:8000/api/v1/customers/1 \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "ООО Ромашка",
    "email": "romashka@example.com",
    "phone": "+79991234567",
    "segment": "Standard"
  }'
```

### Удалить клиента

```bash
curl -X DELETE http://127.0.0.1:8000/api/v1/customers/1 \
  -H "Authorization: Bearer <TOKEN>"
```

Ответ `204 No Content` (пустое тело).

### Запрос без токена

```bash
curl http://127.0.0.1:8000/api/v1/customers
```

Ответ `401 Unauthorized`:

```json
{"detail": "Not authenticated"}
```

---

## Тестирование

```bash
python -m pytest -v
```

Ожидаемый результат:

```
collected 10 items

tests/test_api.py::test_login_success PASSED                    [ 10%]
tests/test_api.py::test_login_bad_credentials PASSED            [ 20%]
tests/test_api.py::test_access_without_token_401 PASSED         [ 30%]
tests/test_api.py::test_access_with_valid_token PASSED          [ 40%]
tests/test_api.py::test_create_customer_201 PASSED              [ 50%]
tests/test_api.py::test_list_customers_pagination PASSED        [ 60%]
tests/test_api.py::test_get_nonexistent_404 PASSED              [ 70%]
tests/test_api.py::test_update_customer PASSED                  [ 80%]
tests/test_api.py::test_delete_customer PASSED                  [ 90%]
tests/test_api.py::test_invalid_email_422 PASSED                [100%]

======================== 10 passed in 2.26s ========================
```

### Покрываемые сценарии

- ✅ Успешный логин и получение токена
- ✅ Отказ при неверных учётных данных (401)
- ✅ Отказ без токена (401)
- ✅ Доступ к защищённому эндпоинту с валидным токеном (200)
- ✅ Создание клиента (201)
- ✅ Список с пагинацией (200)
- ✅ Обработка несуществующего ID (404)
- ✅ Обновление клиента (200)
- ✅ Удаление клиента (204) и последующее чтение (404)
- ✅ Ошибка валидации email (422)

---

## Покрытие кода

```bash
python -m pytest -v --cov=app --cov-report=term-missing
```

| Файл | Statements | Miss | Cover |
|---|---:|---:|---:|
| `app/__init__.py` | 0 | 0 | 100% |
| `app/auth.py` | 26 | 3 | 88% |
| `app/main.py` | 4 | 0 | 100% |
| `app/models.py` | 20 | 0 | 100% |
| `app/routes.py` | 44 | 5 | 89% |
| **TOTAL** | **94** | **8** | **91%** |

Непокрытые строки относятся к веткам обработки невалидного JWT и 404/400 в CRUD-операциях.

---

## Документация API

FastAPI автоматически генерирует OpenAPI-схему на основе Pydantic-моделей и аннотаций типов.

| Интерфейс | URL |
|---|---|
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| OpenAPI JSON | http://127.0.0.1:8000/openapi.json |

### Авторизация в Swagger UI

1. Выполните `POST /api/v1/auth/login` → скопируйте `access_token`.
2. Нажмите кнопку **Authorize** (справа вверху).
3. Вставьте токен в поле **Value** (без `Bearer`).
4. **Authorize** → **Close**.
5. Замки на защищённых эндпоинтах закроются — запросы будут уходить с заголовком `Authorization: Bearer <token>`.

---

## Соответствие принципам REST

| Принцип | Реализация |
|---|---|
| Клиент-серверная архитектура | Сервер предоставляет ресурс `customers` по HTTP, клиент не зависит от внутренней реализации |
| Stateless | Состояние пользователя передаётся в JWT; сервер не хранит сессии |
| Единообразие интерфейса | Ресурс `/api/v1/customers`, HTTP-методы `GET/POST/PUT/DELETE`, семантичные статус-коды |
| Кэшируемость | `GET`-эндпоинты идемпотентны, потенциально кэшируемы |

---

## Лицензия

Учебный проект. Распространяется по лицензии **MIT** — свободно используйте и модифицируйте.

---

<p align="center">
  <sub>Практическое занятие № 7 · Дисциплина «Проектирование и разработка бизнес-ориентированного ПО» · 2026</sub>
</p>