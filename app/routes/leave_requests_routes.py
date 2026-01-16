from fastapi import APIRouter, HTTPException, Depends
from app.schemas.leave_requests_schemas import LeaveRequestCreate, LeaveRequestResponse, LeaveRequestUpdate
from db import db
from app.routes.user_routes import get_current_user

router = APIRouter()

@router.post("/", response_model=LeaveRequestResponse)
async def create_leave(req: LeaveRequestCreate, current=Depends(get_current_user)):
    emp = await db.employee.find_unique(where={"id": req.employeeId})
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    rec = await db.leaveRequest.create(data={
        "employeeId": req.employeeId,
        "startDate": req.startDate,
        "endDate": req.endDate,
        "reason": req.reason,
        "status": "pending"
    })
    return LeaveRequestResponse(**rec.__dict__)

@router.get("/", response_model=list[LeaveRequestResponse])
async def list_leave_requests(current=Depends(get_current_user)):
    recs = await db.leaveRequest.find_many()
    return [LeaveRequestResponse(**r.__dict__) for r in recs]

@router.put("/{leave_id}", response_model=LeaveRequestResponse)
async def update_leave_request(leave_id: str, payload: LeaveRequestUpdate, current=Depends(get_current_user)):
    rec = await db.leaveRequest.update(where={"id": leave_id}, data={"status": payload.status})
    return LeaveRequestResponse(**rec.__dict__)

@router.delete("/{leave_id}")
async def delete_leave(leave_id: str, current=Depends(get_current_user)):
    await db.leaveRequest.delete(where={"id": leave_id})
    return {"message": "Leave request deleted"}
