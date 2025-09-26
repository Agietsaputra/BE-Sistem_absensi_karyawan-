from fastapi import APIRouter
from db import db
from pydantic import BaseModel
from datetime import datetime

router = APIRouter()

class LogCreate(BaseModel):
    attendance_record_id: str
    action_type: str
    notes: str | None = None

@router.post("/")
async def create_log(data: LogCreate):
    return await db.attendance_logs.create(
        data={
            "attendance_record_id": data.attendance_record_id,
            "action_type": data.action_type,
            "notes": data.notes,
            "timestamp": datetime.utcnow()
        }
    )

@router.get("/")
async def list_logs():
    return await db.attendance_logs.find_many()
