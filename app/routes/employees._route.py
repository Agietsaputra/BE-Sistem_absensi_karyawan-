from fastapi import APIRouter, HTTPException, Depends
from app.schemas.employees_schemas import EmployeeCreate, EmployeeResponse, EmployeeUpdate
from db import db
from app.routes.user_route import get_current_user

router = APIRouter()

@router.post("/", response_model=EmployeeResponse)
async def create_employee(employee: EmployeeCreate, current=Depends(get_current_user)):
    # ensure user exists
    u = await db.user.find_unique(where={"id": employee.userId})
    if not u:
        raise HTTPException(status_code=404, detail="User for employee not found")
    # create
    emp = await db.employee.create(data={
        "userId": employee.userId,
        "employeeId": employee.employeeId,
        "fullName": employee.fullName,
        "phone": employee.phone,
        "address": employee.address,
        "department": employee.department,
        "position": employee.position,
        "hireDate": employee.hireDate,
        "salary": employee.salary
    })
    return EmployeeResponse(**emp.__dict__)

@router.get("/", response_model=list[EmployeeResponse])
async def list_employees(current=Depends(get_current_user)):
    emps = await db.employee.find_many()
    return [EmployeeResponse(**e.__dict__) for e in emps]

@router.get("/{emp_id}", response_model=EmployeeResponse)
async def get_employee(emp_id: str, current=Depends(get_current_user)):
    emp = await db.employee.find_unique(where={"id": emp_id})
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    return EmployeeResponse(**emp.__dict__)

@router.put("/{emp_id}", response_model=EmployeeResponse)
async def update_employee(emp_id: str, data: EmployeeUpdate, current=Depends(get_current_user)):
    # build update dict only with provided fields
    update_data = {k: v for k, v in data.dict().items() if v is not None}
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields to update")
    emp = await db.employee.update(where={"id": emp_id}, data=update_data)
    return EmployeeResponse(**emp.__dict__)

@router.delete("/{emp_id}")
async def delete_employee(emp_id: str, current=Depends(get_current_user)):
    await db.employee.delete(where={"id": emp_id})
    return {"message": "Employee deleted"}
