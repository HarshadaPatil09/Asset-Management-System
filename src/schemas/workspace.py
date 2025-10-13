from pydantic import BaseModel
from typing import Optional

class WorkspaceBase(BaseModel):
    name: str
    description: Optional[str] = None
    company_type: Optional[str] = None
    registration_number: Optional[str] = None
    industry: Optional[str] = None
    gst_number: Optional[str] = None
    pan_number: Optional[str] = None
    website: Optional[str] = None
    contact_email: Optional[str] = None
    contact_number: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    pincode: Optional[str] = None
    employee_count: Optional[int] = 0
    department_count: Optional[int] = 0
    asset_count: Optional[int] = 0
    active_projects: Optional[int] = 0
    inactive_projects: Optional[int] = 0
    revenue: Optional[int] = 0
    expenditure: Optional[int] = 0
    profit: Optional[int] = 0
    established_year: Optional[int] = None
    certifications: Optional[str] = None

class CreateWorkspace(WorkspaceBase):
    pass

class UpdateWorkspace(WorkspaceBase):
    pass

class ShowWorkspace(WorkspaceBase):
    id: str
    created_by: Optional[str]
    class Config:
        from_attributes = True
