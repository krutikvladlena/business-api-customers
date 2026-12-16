from fastapi import FastAPI
from .routes import router

app = FastAPI(
    title="Business API — Customers",
    description="REST API для учёта клиентов (контрагентов) с JWT-аутентификацией.",
    version="1.0.0",
)

app.include_router(router)