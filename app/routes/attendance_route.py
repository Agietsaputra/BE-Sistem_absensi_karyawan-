from fastapi import APIRouter, HTTPException
from db import db
from pydantic import BaseModel
from datetime import datetime, date

router = APIRouter()

class ClockIn(BaseModel):
    employee_id: str
    location_id: int

@router.post("/clock-in")
async def clock_in(data: ClockIn):
    today = date.today()
    record = await db.attendance_records.find_first(
        where={"employee_id": data.employee_id, "attendance_date": today}
    )
    if record:
        raise HTTPException(400, "Already clocked in today")

    return await db.attendance_records.create(
        data={
            "employee_id": data.employee_id,
            "location_id": data.location_id,
            "attendance_date": today,
            "clock_in_time": datetime.utcnow(),
            "status": "present"
        }
    )

class ClockOut(BaseModel):
    employee_id: str

@router.post("/clock-out")
async def clock_out(data: ClockOut):
    today = date.today()
    record = await db.attendance_records.find_first(
        where={"employee_id": data.employee_id, "attendance_date": today}
    )
    if not record:
        raise HTTPException(404, "No clock-in record found")

    return await db.attendance_records.update(
        where={"id": record.id},
        data={"clock_out_time": datetime.utcnow()}
    )
