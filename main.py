from fastapi import FastAPI
from db import connect_db, disconnect_db
from app.routes import (
    user_route,
    employees_route,
    attendance_route,
    leave_requests_route,
    locations_route,
    schedules_route,
    logs_route,
    settings_route,
)
from app.routes import users_router, employees_router, logs_router
app = FastAPI(
    title="Sistem Absensi GPS",
    description="Backend FastAPI + Prisma untuk absensi karyawan",
    version="1.0.0"
)

# Event startup & shutdown
@app.on_event("startup")
async def startup_event():
    await connect_db()

@app.on_event("shutdown")
async def shutdown_event():
    await disconnect_db()

# Register routes
app.include_router(user_route.router, prefix="/users", tags=["Users"])
app.include_router(employees_route.router, prefix="/employees", tags=["Employees"])
app.include_router(attendance_route.router, prefix="/attendance", tags=["Attendance"])
app.include_router(leave_requests_route.router, prefix="/leave-requests", tags=["Leave Requests"])
app.include_router(locations_route.router, prefix="/locations", tags=["Work Locations"])
app.include_router(schedules_route.router, prefix="/schedules", tags=["Schedules"])
app.include_router(logs_route.router, prefix="/logs", tags=["Logs"])
app.include_router(settings_route.router, prefix="/settings", tags=["System Settings"])

@app.get("/")
def root():
    return {"message": "Success"}
