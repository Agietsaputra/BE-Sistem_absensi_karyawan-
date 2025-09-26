from fastapi import APIRouter, HTTPException
from db import db
from pydantic import BaseModel

router = APIRouter()

class SettingCreate(BaseModel):
    setting_key: str
    setting_value: str
    description: str | None = None
    data_type: str = "string"

@router.post("/")
async def create_setting(data: SettingCreate):
    return await db.system_settings.create(data=data.dict())

@router.get("/")
async def list_settings():
    return await db.system_settings.find_many()

@router.get("/{setting_id}")
async def get_setting(setting_id: int):
    setting = await db.system_settings.find_unique(where={"id": setting_id})
    if not setting:
        raise HTTPException(404, "Setting not found")
    return setting

@router.put("/{setting_id}")
async def update_setting(setting_id: int, data: SettingCreate):
    return await db.system_settings.update(where={"id": setting_id}, data=data.dict())

@router.delete("/{setting_id}")
async def delete_setting(setting_id: int):
    return await db.system_settings.delete(where={"id": setting_id})
