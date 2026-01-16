from fastapi import FastAPI
from db import connect_db, disconnect_db

# Import router sesuai nama FILE yang ada di folder routes
from app.routes.user_routes import router as user_router
from app.routes.employees_routes import router as employees_router
from app.routes.attendance_routes import router as attendance_router
from app.routes.leave_requests_routes import router as leave_router
from app.routes.locations_routes import router as locations_router
from app.routes.logs_routes import router as logs_router
from app.routes.schedules_routes import router as schedules_router
from app.routes.settings_routes import router as settings_router

app = FastAPI(
    title="Sistem Absensi GPS",
    description="Backend FastAPI + Prisma untuk absensi karyawan",
    version="1.0.0"
)

# --------------------
# Startup & Shutdown DB
# --------------------
@app.on_event("startup")
async def startup_event():
    await connect_db()

@app.on_event("shutdown")
async def shutdown_event():
    await disconnect_db()

# --------------------
# Register Routers
# --------------------
app.include_router(user_router, prefix="/users", tags=["Users"])
app.include_router(employees_router, prefix="/employees", tags=["Employees"])
app.include_router(attendance_router, prefix="/attendance", tags=["Attendance"])
app.include_router(leave_router, prefix="/leave-requests", tags=["Leave Requests"])
app.include_router(locations_router, prefix="/locations", tags=["Work Locations"])
app.include_router(schedules_router, prefix="/schedules", tags=["Schedules"])
app.include_router(logs_router, prefix="/logs", tags=["Logs"])
app.include_router(settings_router, prefix="/settings", tags=["System Settings"])

@app.get("/")
def root():
    return {"message": "Success"}
