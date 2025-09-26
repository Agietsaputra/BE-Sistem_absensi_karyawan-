from fastapi import APIRouter, HTTPException
from db import db
from pydantic import BaseModel

router = APIRouter()

class LocationCreate(BaseModel):
    name: str
    address: str
    latitude: float
    longitude: float
    radius_meters: int = 100

@router.post("/")
async def create_location(data: LocationCreate):
    return await db.work_locations.create(data=data.dict())

@router.get("/")
async def list_locations():
    return await db.work_locations.find_many()

@router.get("/{location_id}")
async def get_location(location_id: int):
    loc = await db.work_locations.find_unique(where={"id": location_id})
    if not loc:
        raise HTTPException(404, "Location not found")
    return loc

@router.put("/{location_id}")
async def update_location(location_id: int, data: LocationCreate):
    return await db.work_locations.update(where={"id": location_id}, data=data.dict())

@router.delete("/{location_id}")
async def delete_location(location_id: int):
    return await db.work_locations.delete(where={"id": location_id})
