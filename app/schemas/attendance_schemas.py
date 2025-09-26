from pydantic import BaseModel
from datetime import datetime, date

class AttendanceBase(BaseModel):
    employee_id: str
    location_id: int
    attendance_date: date

class ClockIn(BaseModel):
    employee_id: str
    location_id: int

class ClockOut(BaseModel):
    employee_id: str

class AttendanceResponse(AttendanceBase):
    id: str
    clock_in_time: datetime | None
    clock_out_time: datetime | None
    status: str
