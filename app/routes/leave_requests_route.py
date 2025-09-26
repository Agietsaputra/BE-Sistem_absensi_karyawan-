from fastapi import APIRouter, HTTPException
from db import db
from pydantic import BaseModel
from datetime import date

router = APIRouter()

class LeaveRequestCreate(BaseModel):
    employee_id: str
    leave_type: str
    start_date: date
    end_date: date
    total_days: int
    reason: str

@router.post("/")
async def create_leave_request(data: LeaveRequestCreate):
    return await db.leave_requests.create(data=data.dict())

@router.get("/")
async def list_leave_requests():
    return await db.leave_requests.find_many(include={"employee": True})

@router.get("/{leave_id}")
async def get_leave_request(leave_id: str):
    req = await db.leave_requests.find_unique(where={"id": leave_id})
    if not req:
        raise HTTPException(404, "Leave request not found")
    return req

@router.put("/{leave_id}")
async def update_leave_request(leave_id: str, status: str):
    return await db.leave_requests.update(
        where={"id": leave_id},
        data={"status": status}
    )
