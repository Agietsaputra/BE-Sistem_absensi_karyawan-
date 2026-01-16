from fastapi import APIRouter, Depends, HTTPException
from app.schemas.logs_schemas import LogCreate, LogResponse
from db import db
from app.routes.user_routes import get_current_user

router = APIRouter(prefix="/logs", tags=["Logs"])


@router.post("/", response_model=LogResponse)
async def create_log(log: LogCreate, current=Depends(get_current_user)):
    try:
        rec = await db.log.create(
            data={
                "action": log.action,
                "notes": log.notes,
                "user_id": current.id  # biar tau siapa yang bikin log
            }
        )
        return LogResponse(**rec.__dict__)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=list[LogResponse])
async def list_logs(current=Depends(get_current_user)):
    try:
        recs = await db.log.find_many(
            where={"user_id": current.id},  # filter berdasarkan user login
            order={"created_at": "desc"}
        )
        return [LogResponse(**r.__dict__) for r in recs]
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
