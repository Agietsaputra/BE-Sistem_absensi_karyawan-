from fastapi import FastAPI
from db import db
from app.routers import (
    roles, users, employees, locations,
    schedules, attendance, logs,
    leave_requests, settings
)

app = FastAPI(title="Sistem Absensi GPS")

@app.on_event("startup")
async def startup():
    await db.connect()

@app.on_event("shutdown")
async def shutdown():
    await db.disconnect()

# Register all routers
app.include_router(roles.router, prefix="/roles", tags=["Roles"])
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(employees.router, prefix="/employees", tags=["Employees"])
app.include_router(locations.router, prefix="/locations", tags=["Work Locations"])
app.include_router(schedules.router, prefix="/schedules", tags=["Work Schedules"])
app.include_router(attendance.router, prefix="/attendance", tags=["Attendance Records"])
app.include_router(logs.router, prefix="/logs", tags=["Attendance Logs"])
app.include_router(leave_requests.router, prefix="/leave-requests", tags=["Leave Requests"])
app.include_router(settings.router, prefix="/settings", tags=["System Settings"])

@app.get("/")
async def root():
    return {"message": "Sistem Absensi Berbasis Koordinat (FastAPI + Prisma)"}
