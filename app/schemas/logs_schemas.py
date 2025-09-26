# app/schemas/logs_schemas.py

from pydantic import BaseModel
from typing import Optional, Any
from datetime import datetime


# --- Base schema ---
class LogBase(BaseModel):
    attendance_id: str
    employee_id: str
    action_type: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    address: Optional[str] = None
    distance_meters: Optional[float] = None
    photo: Optional[str] = None
    device_info: Optional[Any] = None
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None
    notes: Optional[str] = None


# --- Create Log ---
class LogCreate(LogBase):
    pass  # semua field dari LogBase sudah cukup untuk create


# --- Response Log ---
class LogResponse(LogBase):
    id: str
    is_valid: Optional[bool] = True
    created_by: Optional[str] = None
    timestamp: datetime
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True
