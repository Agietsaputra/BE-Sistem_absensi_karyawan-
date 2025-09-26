from fastapi import APIRouter, Depends
from app.schemas.logs_schemas import LogCreate, LogResponse
from db import db
from app.routes.user_route import get_current_user

router = APIRouter()

@router.post("/", response_model=LogResponse)
async def create_log(log: LogCreate, current=Depends(get_current_user)):
    rec = await db.log.create(data={"action": log.action, "notes": log.notes})
    return LogResponse(**rec.__dict__)

@router.get("/", response_model=list[LogResponse])
async def list_logs(current=Depends(get_current_user)):
    recs = await db.log.find_many()
    return [LogResponse(**r.__dict__) for r in recs]
