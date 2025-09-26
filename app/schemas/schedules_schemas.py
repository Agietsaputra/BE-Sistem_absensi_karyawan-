from pydantic import BaseModel
from datetime import datetime

class ScheduleCreate(BaseModel):
    employeeId: str
    shift: str
    startTime: datetime
    endTime: datetime

class ScheduleResponse(ScheduleCreate):
    id: str
