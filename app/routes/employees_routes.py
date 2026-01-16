from fastapi import APIRouter, HTTPException, Depends
from app.schemas.employees_schemas import EmployeeCreate, EmployeeResponse, EmployeeUpdate
from db import db
from app.routes.user_routes import get_current_user

router = APIRouter()

@router.post("/", response_model=EmployeeResponse)
async def create_employee(employee: EmployeeCreate, current=Depends(get_current_user)):
    # ensure user exists
    u = await db.users.find_unique(where={"id": employee.userId})
    if not u:
        raise HTTPException(status_code=404, detail="User for employee not found")

    emp = await db.employees.create(data={
        "user_id": employee.userId,
        "employee_id": employee.employeeId,
        "full_name": employee.fullName,
        "phone": employee.phone,
        "address": employee.address,
        "department": employee.department,
        "position": employee.position,
        "hire_date": employee.hireDate,
        "salary": employee.salary
    })

    return EmployeeResponse(
        id=emp.id,
        userId=emp.user_id,
        employeeId=emp.employee_id,
        fullName=emp.full_name,
        phone=emp.phone,
        address=emp.address,
        department=emp.department,
        position=emp.position,
        hireDate=emp.hire_date,
        salary=float(emp.salary) if emp.salary is not None else None
    )

@router.get("/", response_model=list[EmployeeResponse])
async def list_employees(current=Depends(get_current_user)):
    emps = await db.employees.find_many()
    return [
        EmployeeResponse(
            id=e.id,
            userId=e.user_id,
            employeeId=e.employee_id,
            fullName=e.full_name,
            phone=e.phone,
            address=e.address,
            department=e.department,
            position=e.position,
            hireDate=e.hire_date,
            salary=float(e.salary) if e.salary is not None else None
        ) for e in emps
    ]

@router.get("/{emp_id}", response_model=EmployeeResponse)
async def get_employee(emp_id: str, current=Depends(get_current_user)):
    emp = await db.employees.find_unique(where={"id": emp_id})
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    return EmployeeResponse(
        id=emp.id,
        userId=emp.user_id,
        employeeId=emp.employee_id,
        fullName=emp.full_name,
        phone=emp.phone,
        address=emp.address,
        department=emp.department,
        position=emp.position,
        hireDate=emp.hire_date,
        salary=float(emp.salary) if emp.salary is not None else None
    )

@router.put("/{emp_id}", response_model=EmployeeResponse)
async def update_employee(emp_id: str, data: EmployeeUpdate, current=Depends(get_current_user)):
    update_data = { 
        "full_name": data.fullName,
        "phone": data.phone,
        "address": data.address,
        "department": data.department,
        "position": data.position,
        "hire_date": data.hireDate,
        "salary": data.salary
    }
    update_data = {k: v for k, v in update_data.items() if v is not None}
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields to update")

    emp = await db.employees.update(where={"id": emp_id}, data=update_data)
    return EmployeeResponse(
        id=emp.id,
        userId=emp.user_id,
        employeeId=emp.employee_id,
        fullName=emp.full_name,
        phone=emp.phone,
        address=emp.address,
        department=emp.department,
        position=emp.position,
        hireDate=emp.hire_date,
        salary=float(emp.salary) if emp.salary is not None else None
    )

@router.delete("/{emp_id}")
async def delete_employee(emp_id: str, current=Depends(get_current_user)):
    await db.employees.delete(where={"id": emp_id})
    return {"message": "Employee deleted"}
