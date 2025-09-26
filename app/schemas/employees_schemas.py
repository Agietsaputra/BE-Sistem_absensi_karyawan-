from pydantic import BaseModel
from datetime import date

class EmployeeBase(BaseModel):
    user_id: str
    first_name: str
    last_name: str
    phone: str | None = None
    address: str | None = None
    hire_date: date
    department: str | None = None
    position: str | None = None
    salary: float | None = None
    photo_url: str | None = None

class EmployeeCreate(EmployeeBase):
    pass

class EmployeeResponse(EmployeeBase):
    id: str
