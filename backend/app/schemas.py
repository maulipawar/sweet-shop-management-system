from pydantic import BaseModel, EmailStr
from typing import Optional


class UserCreate(BaseModel):
    email: EmailStr
    username: str
    password: str


class UserLogin(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    email: str
    username: str
    is_admin: bool

    class Config:
        from_attributes = True


class SweetCreate(BaseModel):
    name: str
    category: str
    price: float
    quantity: int
    description: Optional[str] = None


class SweetUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None
    description: Optional[str] = None


class SweetResponse(BaseModel):
    id: int
    name: str
    category: str
    price: float
    quantity: int
    description: Optional[str] = None

    class Config:
        from_attributes = True