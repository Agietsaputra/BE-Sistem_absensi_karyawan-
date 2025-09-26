from pydantic import BaseModel

class LocationCreate(BaseModel):
    name: str
    address: str

class LocationResponse(LocationCreate):
    id: str
