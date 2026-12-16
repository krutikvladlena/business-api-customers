from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query, status
from .models import Customer, CustomerCreate, CustomerUpdate, LoginRequest, TokenResponse
from .auth import authenticate_user, create_access_token, auth_required

router = APIRouter(prefix="/api/v1")

customers_db: List[Customer] = []
_next_id = 1

# ---------- Auth ----------
@router.post("/auth/login", response_model=TokenResponse, tags=["auth"],
             summary="Получение JWT по логину/паролю")
def login(data: LoginRequest):
    if not authenticate_user(data.username, data.password):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Bad credentials")
    return TokenResponse(access_token=create_access_token(data.username))

# ---------- Customers ----------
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