from fastapi import APIRouter, HTTPException, Depends
from app.schemas.locations_schemas import LocationCreate, LocationResponse
from db import db
from app.routes.user_routes import get_current_user

router = APIRouter()

@router.post("/", response_model=LocationResponse)
async def create_location(loc: LocationCreate, current=Depends(get_current_user)):
    rec = await db.location.create(data=loc.dict())
    return LocationResponse(**rec.__dict__)

@router.get("/", response_model=list[LocationResponse])
async def list_locations(current=Depends(get_current_user)):
    recs = await db.location.find_many()
    return [LocationResponse(**r.__dict__) for r in recs]

@router.get("/{id}", response_model=LocationResponse)
async def get_location(id: str, current=Depends(get_current_user)):
    rec = await db.location.find_unique(where={"id": id})
    if not rec:
        raise HTTPException(status_code=404, detail="Location not found")
    return LocationResponse(**rec.__dict__)

@router.put("/{id}", response_model=LocationResponse)
async def update_location(id: str, loc: LocationCreate, current=Depends(get_current_user)):
    rec = await db.location.update(where={"id": id}, data=loc.dict())
    return LocationResponse(**rec.__dict__)

@router.delete("/{id}")
async def delete_location(id: str, current=Depends(get_current_user)):
    await db.location.delete(where={"id": id})
    return {"message": "Location deleted"}
