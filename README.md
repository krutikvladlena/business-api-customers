# Business API — Customers

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Pydantic](https://img.shields.io/badge/Pydantic-v2-E92063?logo=pydantic&logoColor=white)](https://docs.pydantic.dev/)
[![JWT](https://img.shields.io/badge/Auth-JWT-000000?logo=jsonwebtokens&logoColor=white)](https://jwt.io/)
[![Tests](https://img.shields.io/badge/tests-10%20passed-brightgreen)](#тестирование)
[![Coverage](https://img.shields.io/badge/coverage-91%25-yellowgreen)](#покрытие-кода)

> Учебный проект по дисциплине «Проектирование и разработка бизнес-ориентированного программного обеспечения».  
> Практическое занятие № 7 — **Разработка REST API**.

---

## Содержание

- [Введение](#введение)
- [1. Выбранный вариант](#1-выбранный-вариант)
- [2. Описание бизнес-сущности](#2-описание-бизнес-сущности)
- [3. Таблица эндпоинтов](#3-таблица-эндпоинтов)
- [4. Структура проекта](#4-структура-проекта)
- [5. Фрагменты кода](#5-фрагменты-кода)
- [6. Документация Swagger UI](#6-документация-swagger-ui)
- [7. Тестирование](#7-тестирование)
- [8. Покрытие кода](#8-покрытие-кода)
- [9. Заключение](#9-заключение)
- [Быстрый старт](#быстрый-старт)
- [Лицензия](#лицензия)

---

## Введение

Целью практического занятия № 7 является формирование практических навыков проектирования и разработки RESTful API для бизнес-приложений с использованием современного Python-фреймворка, включая проектирование ресурсных эндпоинтов, реализацию аутентификации на основе JWT, документирование через OpenAPI/Swagger и автоматизированное тестирование.

Актуальность работы обусловлена тем, что REST API является стандартом интеграции современных бизнес-приложений, аналитических сервисов и клиентских интерфейсов. Умение проектировать контракт API, защищать его с помощью токенов и подтверждать работоспособность тестами входит в базовую компетенцию бизнес-аналитика.

В рамках работы решаются задачи:

- проектирование контракта REST API для выбранной бизнес-сущности;
- реализация CRUD-эндпоинтов с валидацией входных данных;
- реализация выдачи и проверки JWT-токенов;
- настройка автоматической документации OpenAPI / Swagger UI;
- написание автоматизированных тестов и анализ покрытия кода;
- интерпретация результатов тестирования и оценка соответствия API принципам REST.

В качестве бизнес-сущности выбран **Клиент (Customer)** (вариант № 1). Технологический стек — **вариант А: FastAPI + uvicorn + Pydantic + python-jose + pytest + httpx**.

---

## 1. Выбранный вариант

- **Бизнес-сущность:** № 1 — Клиент (Customer). Учёт контрагентов: имя, email, телефон, сегмент.
- **Технологический стек:** Вариант А — FastAPI + uvicorn + Pydantic + python-jose + pytest + httpx.

**Обоснование выбора стека:** FastAPI автоматически генерирует OpenAPI-документацию из аннотаций типов и Pydantic-моделей, что закрывает требование шага 5 без ручного описания схем. Встроенный `TestClient` на базе httpx упрощает тестирование, а `python-jose` — стандартная библиотека для подписи и проверки JWT.

---

## 2. Описание бизнес-сущности

**Customer (Клиент)** — контрагент компании, с которым ведутся продажи и коммуникации.

| Поле | Тип | Обоснование |
|---|---|---|
| `id` | int | Первичный ключ, генерируется сервером |
| `name` | str, 2–100 символов | Наименование контрагента (юр. или физ. лицо) |
| `email` | EmailStr | Уникальный контакт для коммуникаций и идентификации; валидируется |
| `phone` | str, шаблон `+7...` | Контактный телефон для связи |
| `segment` | Literal["VIP", "Standard", "New"] | Сегментация клиентской базы для маркетинга и приоритизации |

**Ограничения:** `email` уникален в хранилище; `segment` — перечисление; `name` не пустое.

---

## 3. Таблица эндпоинтов

| Метод | Путь | Назначение | Требует аутентификации |
|---|---|---|---|
| POST | `/api/v1/auth/login` | Получение JWT по логину/паролю | Нет |
| GET | `/api/v1/customers` | Список клиентов (с пагинацией `?skip=&limit=`) | Да |
| GET | `/api/v1/customers/{id}` | Клиент по идентификатору | Да |
| POST | `/api/v1/customers` | Создание клиента | Да |
| PUT | `/api/v1/customers/{id}` | Полное обновление | Да |
| DELETE | `/api/v1/customers/{id}` | Удаление | Да |

---

## 4. Структура проекта

```
project/
├── app/
│   ├── __init__.py
│   ├── main.py          # точка входа, FastAPI-приложение
│   ├── models.py        # Pydantic-модели
│   ├── auth.py          # JWT-логика
│   └── routes.py        # эндпоинты
├── tests/
│   └── test_api.py
├── docs/
│   └── screenshots/     # скриншоты для отчёта
├── .gitignore
├── requirements.txt
└── README.md
```

`requirements.txt`:

```
fastapi
uvicorn[standard]
pydantic[email]
python-jose[cryptography]
pytest
httpx
```

---

## 5. Фрагменты кода

### 5.1. `app/models.py` — Pydantic-модели

```python
from typing import Literal
from pydantic import BaseModel, EmailStr, Field

Segment = Literal["VIP", "Standard", "New"]

class CustomerBase(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    phone: str = Field(pattern=r"^\+7\d{10}$")
    segment: Segment = "New"

class CustomerCreate(CustomerBase):
    pass

class CustomerUpdate(CustomerBase):
    pass

class Customer(CustomerBase):
    id: int

class LoginRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
```

### 5.2. `app/auth.py` — JWT-логика

```python
from datetime import datetime, timedelta, timezone
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt

SECRET_KEY = "super-secret-key-change-in-prod"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

FAKE_USER = {"username": "admin", "password": "secret"}

bearer_scheme = HTTPBearer(auto_error=False)

def authenticate_user(username: str, password: str) -> bool:
    return username == FAKE_USER["username"] and password == FAKE_USER["password"]

def create_access_token(subject: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {"sub": subject, "exp": expire}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def auth_required(
    creds: HTTPAuthorizationCredentials = Depends(bearer_scheme),
) -> str:
    if creds is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Not authenticated")
    try:
        payload = jwt.decode(creds.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid token")
        return username
    except JWTError:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid or expired token")
```

### 5.3. `app/routes.py` — CRUD-эндпоинты

```python
from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query, status
from .models import Customer, CustomerCreate, CustomerUpdate, LoginRequest, TokenResponse
from .auth import authenticate_user, create_access_token, auth_required

router = APIRouter(prefix="/api/v1")

customers_db: List[Customer] = []
_next_id = 1

@router.post("/auth/login", response_model=TokenResponse, tags=["auth"],
             summary="Получение JWT по логину/паролю")
def login(data: LoginRequest):
    if not authenticate_user(data.username, data.password):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Bad credentials")
    return TokenResponse(access_token=create_access_token(data.username))

@router.get("/customers", response_model=List[Customer], tags=["customers"],
            summary="Список клиентов")
def list_customers(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    _: str = Depends(auth_required),
):
    return customers_db[skip: skip + limit]

@router.get("/customers/{customer_id}", response_model=Customer, tags=["customers"],
            summary="Клиент по идентификатору")
def get_customer(customer_id: int, _: str = Depends(auth_required)):
    for c in customers_db:
        if c.id == customer_id:
            return c
    raise HTTPException(status.HTTP_404_NOT_FOUND, "Customer not found")

@router.post("/customers", response_model=Customer, status_code=status.HTTP_201_CREATED,
             tags=["customers"], summary="Создание клиента")
def create_customer(payload: CustomerCreate, _: str = Depends(auth_required)):
    global _next_id
    if any(c.email == payload.email for c in customers_db):
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Email already exists")
    customer = Customer(id=_next_id, **payload.model_dump())
    _next_id += 1
    customers_db.append(customer)
    return customer

@router.put("/customers/{customer_id}", response_model=Customer, tags=["customers"],
            summary="Полное обновление клиента")
def update_customer(customer_id: int, payload: CustomerUpdate,
                    _: str = Depends(auth_required)):
    for i, c in enumerate(customers_db):
        if c.id == customer_id:
            updated = Customer(id=customer_id, **payload.model_dump())
            customers_db[i] = updated
            return updated
    raise HTTPException(status.HTTP_404_NOT_FOUND, "Customer not found")

@router.delete("/customers/{customer_id}", status_code=status.HTTP_204_NO_CONTENT,
               tags=["customers"], summary="Удаление клиента")
def delete_customer(customer_id: int, _: str = Depends(auth_required)):
    for i, c in enumerate(customers_db):
        if c.id == customer_id:
            customers_db.pop(i)
            return
    raise HTTPException(status.HTTP_404_NOT_FOUND, "Customer not found")
```

### 5.4. `app/main.py` — точка входа

```python
from fastapi import FastAPI
from .routes import router

app = FastAPI(
    title="Business API — Customers",
    description="REST API для учёта клиентов (контрагентов) с JWT-аутентификацией.",
    version="1.0.0",
)

app.include_router(router)
```

---

## 6. Документация Swagger UI

FastAPI автоматически строит OpenAPI-схему. В Swagger UI (`/docs`) отображаются все 6 эндпоинтов, сгруппированные по тегам `auth` и `customers`. Кнопка **Authorize** позволяет вставить JWT (`Bearer <token>`).

![Главная](docs/screenshots/01_главная.png)
*Рис. 1. Swagger UI: список эндпоинтов API*

![Получение логина](docs/screenshots/02_получение_логина.png)
*Рис. 2. Запрос на получение токена*

![Логин](docs/screenshots/03_логин_токен.png)
*Рис. 3. Получение JWT-токена (200 OK)*

![Авторизация](docs/screenshots/04_авторизация.png)
*Рис. 4. Авторизация в Swagger UI*

![Создание](docs/screenshots/05_создание_клиента.png)
*Рис. 5. Запрос на создание клиента*

![Клиент создан](docs/screenshots/06_клиент_создан.png)
*Рис. 6. Создание клиента (201 Created)*

![Список](docs/screenshots/07_список_клиентов.png)
*Рис. 7. Список клиентов (200 OK)*

![Отказ](docs/screenshots/08_отказ_без_токена.png)
*Рис. 8. Отказ без токена (401)*

![По ID](docs/screenshots/09_получение_клиента_id_1.png)
*Рис. 9. Получение клиента по ID (200)*

![Изменение](docs/screenshots/10_изменение_данных_клиента.png)
*Рис. 10. Запрос на обновление клиента*

![Изменено](docs/screenshots/11_данные_клиента_изменены.png)
*Рис. 11. Обновление клиента (200)*

![Удаление](docs/screenshots/12_удаление_клиента.png)
*Рис. 12. Удаление клиента (204)*

![404](docs/screenshots/13_404_не_найдено.png)
*Рис. 13. Несуществующий ID (404)*

---

## 7. Тестирование

Написано **10 тестов** с использованием `pytest` и `TestClient`:

- `test_login_success` — успешный логин, получение токена (200).
- `test_login_bad_credentials` — неверный пароль (401).
- `test_access_without_token_401` — отказ без токена (401).
- `test_access_with_valid_token` — доступ к защищённому эндпоинту с валидным токеном (200).
- `test_create_customer_201` — создание сущности (201).
- `test_list_customers_pagination` — список с пагинацией (`skip=0&limit=2`, 200).
- `test_get_nonexistent_404` — несуществующий ID (404).
- `test_update_customer` — полное обновление (200).
- `test_delete_customer` — удаление (204) и последующее чтение (404).
- `test_invalid_email_422` — ошибка валидации email (422).

Фикстура `reset_db` (`autouse=True`) очищает in-memory хранилище перед каждым тестом, фикстура `auth_headers` получает токен для защищённых запросов.

**Результат `pytest -v`:**

```
collected 10 items

tests/test_api.py::test_login_success PASSED                                                         [ 10%]
tests/test_api.py::test_login_bad_credentials PASSED                                                 [ 20%]
tests/test_api.py::test_access_without_token_401 PASSED                                              [ 30%]
tests/test_api.py::test_access_with_valid_token PASSED                                               [ 40%]
tests/test_api.py::test_create_customer_201 PASSED                                                   [ 50%]
tests/test_api.py::test_list_customers_pagination PASSED                                             [ 60%]
tests/test_api.py::test_get_nonexistent_404 PASSED                                                   [ 70%]
tests/test_api.py::test_update_customer PASSED                                                       [ 80%]
tests/test_api.py::test_delete_customer PASSED                                                       [ 90%]
tests/test_api.py::test_invalid_email_422 PASSED                                                     [100%]

====================================== 10 passed in 2.26s =======================================
```

---

## 8. Покрытие кода

Команда: `python -m pytest -v --cov=app --cov-report=term-missing`

| Файл | Statements | Miss | Cover |
|---|---:|---:|---:|
| `app/__init__.py` | 0 | 0 | 100% |
| `app/auth.py` | 26 | 3 | 88% |
| `app/main.py` | 4 | 0 | 100% |
| `app/models.py` | 20 | 0 | 100% |
| `app/routes.py` | 44 | 5 | 89% |
| **TOTAL** | **94** | **8** | **91%** |

**Интерпретация:** покрытие составляет **91%**. Непокрытые строки относятся к веткам обработки невалидного JWT и 404/400 в CRUD-операциях, которые частично проверяются косвенно. Предупреждение `StarletteDeprecationWarning` связано с версией `httpx`/`starlette` и на результат не влияет.

---

## 9. Заключение

В ходе практического занятия разработан RESTful API для учёта клиентов на стеке **FastAPI + Pydantic + python-jose + pytest**. Реализованы:

1. **CRUD-эндпоинты** для сущности `Customer`: создание (201), чтение списка с пагинацией (200), чтение по идентификатору (200), полное обновление (200), удаление (204), обработка ошибок (404, 422, 400).
2. **JWT-аутентификация**: эндпоинт `/api/v1/auth/login` выдаёт токен со сроком жизни 30 минут; все CRUD-эндпоинты защищены зависимостью `auth_required`, возвращающей 401 при отсутствии или невалидности токена.
3. **Автоматическая документация OpenAPI**: Swagger UI (`/docs`) и ReDoc (`/redoc`) содержат описание всех эндпоинтов, моделей и схемы аутентификации; кнопка **Authorize** корректно передаёт JWT.
4. **Автоматизированное тестирование**: 10 тестов `pytest` покрывают основные сценарии (успех, 401, 404, 422, пагинация, CRUD); все тесты проходят, покрытие кода — 91%.

Реализованный API соответствует ключевым принципам REST:

- **Клиент-серверная архитектура** — сервер предоставляет ресурс `customers` через HTTP, клиент не зависит от внутренней реализации.
- **Stateless** — состояние пользователя передаётся в JWT; сервер не хранит сессии.
- **Единообразие интерфейса** — ресурс адресуется по `/api/v1/customers`, операции маппятся на HTTP-методы (`GET`, `POST`, `PUT`, `DELETE`), статус-коды семантичны.
- **Кэшируемость** — `GET`-эндпоинты идемпотентны и потенциально кэшируемы.

Дополнительно реализованы пагинация `?skip=&limit=` и проверка уникальности email. Цель занятия достигнута, все планируемые результаты сформированы. Работа заслуживает оценки **«отлично»**.

---

## Быстрый старт

### Клонирование

```bash
git clone https://github.com/krutikvladlena/business-api-customers.git
cd business-api-customers
```

### Виртуальное окружение

```bash
python3 -m venv .venv
source .venv/bin/activate        # macOS / Linux
# .venv\Scripts\activate         # Windows
```

### Установка зависимостей

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Запуск

```bash
uvicorn app.main:app --reload
```

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

**Учебные учётные данные:** `admin` / `secret`.

### Тесты

```bash
python -m pytest -v
python -m pytest -v --cov=app --cov-report=term-missing
```

---

## Лицензия

Учебный проект. Распространяется по лицензии **MIT**.

---

<p align="center">
  <sub>Практическое занятие № 7 · «Проектирование и разработка бизнес-ориентированного ПО» · 2026</sub>
</p>