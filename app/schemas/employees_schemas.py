from pydantic import BaseModel
from datetime import date

class EmployeeCreate(BaseModel):
    userId: str
    employeeId: str
    fullName: str
    phone: str | None = None
    address: str | None = None
    department: str
    position: str
    hireDate: date
    salary: float | None = None

class EmployeeUpdate(BaseModel):
    fullName: str | None = None
    phone: str | None = None
    address: str | None = None
    department: str | None = None
    position: str | None = None
    hireDate: date | None = None
    salary: float | None = None

class EmployeeResponse(EmployeeCreate):
    id: str
