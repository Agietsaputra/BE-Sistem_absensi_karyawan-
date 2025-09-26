from fastapi import APIRouter, HTTPException
from db import db
from pydantic import BaseModel
from datetime import date

router = APIRouter()

class EmployeeCreate(BaseModel):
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

@router.post("/")
async def create_employee(emp: EmployeeCreate):
    return await db.employees.create(data=emp.dict())

@router.get("/{emp_id}")
async def get_employee(emp_id: str):
    emp = await db.employees.find_unique(where={"id": emp_id}, include={"user": True})
    if not emp:
        raise HTTPException(404, "Employee not found")
    return emp

@router.get("/")
async def list_employees():
    return await db.employees.find_many()
