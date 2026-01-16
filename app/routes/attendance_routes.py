from fastapi import APIRouter, HTTPException, Depends
from app.schemas.attendance_schemas import AttendanceCreate, AttendanceResponse, ClockInSchema, ClockOutSchema
from db import db
from datetime import datetime, date
from app.routes.user_routes import get_current_user

router = APIRouter()

@router.post("/create", response_model=AttendanceResponse)
async def create_attendance(payload: AttendanceCreate, current=Depends(get_current_user)):
    # ensure employee exists
    emp = await db.employee.find_unique(where={"id": payload.employeeId})
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    rec = await db.attendance.create(data={
        "employeeId": payload.employeeId,
        "date": payload.date,
        "checkIn": payload.checkIn,
        "checkOut": payload.checkOut,
        "status": payload.status
    })
    return AttendanceResponse(**rec.__dict__)

@router.post("/clock-in", response_model=AttendanceResponse)
async def clock_in(payload: ClockInSchema, current=Depends(get_current_user)):
    today = datetime.utcnow().date()
    # find existing attendance for today
    rec = await db.attendance.find_first(where={"employeeId": payload.employeeId, "date": {"equals": today}})
    if rec and rec.checkIn:
        raise HTTPException(status_code=400, detail="Already clocked in today")
    if not rec:
        rec = await db.attendance.create(data={
            "employeeId": payload.employeeId,
            "date": today,
            "checkIn": datetime.utcnow(),
            "status": "present"
        })
    else:
        rec = await db.attendance.update(where={"id": rec.id}, data={"checkIn": datetime.utcnow()})
    return AttendanceResponse(**rec.__dict__)

@router.post("/clock-out", response_model=AttendanceResponse)
async def clock_out(payload: ClockOutSchema, current=Depends(get_current_user)):
    today = datetime.utcnow().date()
    rec = await db.attendance.find_first(where={"employeeId": payload.employeeId, "date": {"equals": today}})
    if not rec or not rec.checkIn:
        raise HTTPException(status_code=404, detail="No clock-in record found for today")
    if rec.checkOut:
        raise HTTPException(status_code=400, detail="Already clocked out")
    rec = await db.attendance.update(where={"id": rec.id}, data={"checkOut": datetime.utcnow()})
    # optionally compute total_work_minutes, overtime etc. (left as extension)
    return AttendanceResponse(**rec.__dict__)

@router.get("/", response_model=list[AttendanceResponse])
async def list_attendances(current=Depends(get_current_user)):
    recs = await db.attendance.find_many()
    return [AttendanceResponse(**r.__dict__) for r in recs]

@router.get("/employee/{employee_id}", response_model=list[AttendanceResponse])
async def get_employee_attendance(employee_id: str, current=Depends(get_current_user)):
    recs = await db.attendance.find_many(where={"employeeId": employee_id})
    return [AttendanceResponse(**r.__dict__) for r in recs]
