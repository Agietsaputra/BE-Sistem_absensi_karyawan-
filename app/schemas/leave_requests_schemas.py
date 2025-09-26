from pydantic import BaseModel
from datetime import date

class LeaveRequestCreate(BaseModel):
    employeeId: str
    startDate: date
    endDate: date
    reason: str

class LeaveRequestUpdate(BaseModel):
    status: str

class LeaveRequestResponse(LeaveRequestCreate):
    id: str
    status: str
