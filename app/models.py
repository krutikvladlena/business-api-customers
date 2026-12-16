from typing import Literal, Optional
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