from fastapi import APIRouter, HTTPException, Depends
from app.schemas.schedules_schemas import ScheduleCreate, ScheduleResponse
from db import db
from app.routes.user_routes import get_current_user

router = APIRouter()

@router.post("/", response_model=ScheduleResponse)
async def create_schedule(s: ScheduleCreate, current=Depends(get_current_user)):
    emp = await db.employee.find_unique(where={"id": s.employeeId})
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    rec = await db.schedule.create(data=s.dict())
    return ScheduleResponse(**rec.__dict__)

@router.get("/", response_model=list[ScheduleResponse])
async def list_schedules(current=Depends(get_current_user)):
    recs = await db.schedule.find_many()
    return [ScheduleResponse(**r.__dict__) for r in recs]

@router.get("/{id}", response_model=ScheduleResponse)
async def get_schedule(id: str, current=Depends(get_current_user)):
    rec = await db.schedule.find_unique(where={"id": id})
    if not rec:
        raise HTTPException(status_code=404, detail="Schedule not found")
    return ScheduleResponse(**rec.__dict__)

@router.delete("/{id}")
async def delete_schedule(id: str, current=Depends(get_current_user)):
    await db.schedule.delete(where={"id": id})
    return {"message": "Schedule deleted"}
