# main.py
from fastapi import FastAPI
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

app = FastAPI(
    title="Sistem Absensi GPS",
    description="Backend FastAPI + Prisma untuk sistem absensi karyawan berbasis koordinat",
    version="1.0.0"
)

# Daftarkan semua router
app.include_router(user_route.router, prefix="/users", tags=["Users"])
app.include_router(employees_route.router, prefix="/employees", tags=["Employees"])
app.include_router(attendance_route.router, prefix="/attendance", tags=["Attendance"])
app.include_router(leave_requests_route.router, prefix="/leave-requests", tags=["Leave Requests"])
app.include_router(locations_route.router, prefix="/locations", tags=["Work Locations"])
app.include_router(schedules_route.router, prefix="/schedules", tags=["Schedules"])
app.include_router(logs_route.router, prefix="/logs", tags=["Logs"])
app.include_router(settings_route.router, prefix="/settings", tags=["System Settings"])

# Root endpoint
@app.get("/")
def root():
    return {"message": "Sistem Absensi GPS API is running 🚀"}
