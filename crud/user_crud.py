from fastapi import APIRouter
from app.crud.user_crud import create_user, get_all_users
from app.schemas.user_schema import UserCreate

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/")
async def add_user(user: UserCreate):
    return await create_user(user.dict())

@router.get("/")
async def list_users():
    return await get_all_users()
