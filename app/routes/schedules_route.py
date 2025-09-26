from fastapi import APIRouter, HTTPException
from db import db
from pydantic import BaseModel
from datetime import time

router = APIRouter()

class ScheduleCreate(BaseModel):
    employee_id: str
    location_id: int
    day_of_week: int
    start_time: time
    end_time: time
    is_active: bool = True

@router.post("/")
async def create_schedule(data: ScheduleCreate):
    return await db.work_schedules.create(data=data.dict())

@router.get("/")
async def list_schedules():
    return await db.work_schedules.find_many(include={"employee": True, "location": True})

@router.get("/{schedule_id}")
async def get_schedule(schedule_id: str):
    schedule = await db.work_schedules.find_unique(where={"id": schedule_id})
    if not schedule:
        raise HTTPException(404, "Schedule not found")
    return schedule

@router.delete("/{schedule_id}")
async def delete_schedule(schedule_id: str):
    return await db.work_schedules.delete(where={"id": schedule_id})
