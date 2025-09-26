from pydantic import BaseModel

class UserBase(BaseModel):
    employee_id: str
    email: str
    username: str
    role_id: int

class UserCreate(UserBase):
    password_hash: str

class UserResponse(UserBase):
    id: str
    is_active: bool
