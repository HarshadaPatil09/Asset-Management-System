from pydantic import BaseModel
from uuid import UUID


class CreatePermission(BaseModel):
    api_endpoint: str
    method: str  
    description: str

class PermissionResponse(BaseModel):
    id: UUID
    api_endpoint: str
    method: str
    description: str

    class Config:
        orm_mode = True
