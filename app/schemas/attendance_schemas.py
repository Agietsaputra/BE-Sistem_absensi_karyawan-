from pydantic import BaseModel
from datetime import datetime

class AttendanceCreate(BaseModel):
    employeeId: str
    date: datetime
    checkIn: datetime | None = None
    checkOut: datetime | None = None
    status: str = "present"

class ClockInSchema(BaseModel):
    employeeId: str
    # optionally you can include location, coords, photo, device info etc.
    # locationId: str | None = None

class ClockOutSchema(BaseModel):
    employeeId: str

class AttendanceResponse(BaseModel):
    id: str
    employeeId: str
    date: datetime
    checkIn: datetime | None
    checkOut: datetime | None
    status: str
