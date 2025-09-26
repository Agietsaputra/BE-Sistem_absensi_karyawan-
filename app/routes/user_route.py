from fastapi import APIRouter, HTTPException
from db import db
from pydantic import BaseModel

router = APIRouter()

class UserCreate(BaseModel):
    employee_id: str
    email: str
    username: str
    password_hash: str
    role_id: int

@router.post("/")
async def create_user(user: UserCreate):
    return await db.users.create(data=user.dict())

@router.get("/{user_id}")
async def get_user(user_id: str):
    user = await db.users.find_unique(where={"id": user_id})
    if not user:
        raise HTTPException(404, "User not found")
    return user

@router.get("/")
async def list_users():
    return await db.users.find_many()
