from pydantic import BaseModel
from uuid import UUID

class CreateRolePermission(BaseModel):
    role_id: UUID
    permission_id: UUID

class RolePermissionResponse(BaseModel):
    id: UUID
    role_id: UUID
    permission_id: UUID

    class Config:
        orm_mode = True
