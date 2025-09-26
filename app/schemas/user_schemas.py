# app/schemas/user_schemas.py

from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


# --- Base ---
class UserBase(BaseModel):
    username: str
    email: EmailStr
    role: Optional[str] = "karyawan"
    is_active: Optional[bool] = True


# --- Create User ---
class UserCreate(UserBase):
    password: str  # plain password (akan di-hash sebelum disimpan)


# --- Login User ---
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# --- Update User ---
class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None


# --- Response User ---
class UserResponse(UserBase):
    id: str
    employee_id: str
    last_login: Optional[datetime] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True  # biar bisa baca dari ORM/Prisma
