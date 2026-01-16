from fastapi import APIRouter, HTTPException, Depends
from app.schemas.settings_schemas import SettingCreate, SettingResponse
from db import db
from app.routes.user_routes import get_current_user

router = APIRouter()

@router.post("/", response_model=SettingResponse)
async def create_setting(s: SettingCreate, current=Depends(get_current_user)):
    rec = await db.setting.create(data=s.dict())
    return SettingResponse(**rec.__dict__)

@router.get("/", response_model=list[SettingResponse])
async def list_settings(current=Depends(get_current_user)):
    recs = await db.setting.find_many()
    return [SettingResponse(**r.__dict__) for r in recs]

@router.get("/{id}", response_model=SettingResponse)
async def get_setting(id: str, current=Depends(get_current_user)):
    rec = await db.setting.find_unique(where={"id": id})
    if not rec:
        raise HTTPException(status_code=404, detail="Setting not found")
    return SettingResponse(**rec.__dict__)

@router.put("/{id}", response_model=SettingResponse)
async def update_setting(id: str, s: SettingCreate, current=Depends(get_current_user)):
    rec = await db.setting.update(where={"id": id}, data=s.dict())
    return SettingResponse(**rec.__dict__)

@router.delete("/{id}")
async def delete_setting(id: str, current=Depends(get_current_user)):
    await db.setting.delete(where={"id": id})
    return {"message": "Setting deleted"}
