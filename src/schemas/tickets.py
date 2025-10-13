from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum


class TicketStatus(str, Enum):
    Pending = "Pending"
    Accepted = "Accepted"
    Rejected = "Rejected"
    Resolved = "Resolved"


class TicketCreate(BaseModel):
    title: str
    description: str = Field(..., max_length=250)
    asset_type: Optional[str] = None
    quantity: Optional[int] = 1
    priority: Optional[str] = "Medium"
    location: Optional[str] = None
    resolved_notes:Optional[str]
    requested_by_id:int
    assigned_to_id:Optional[str]
    workspace_id: str
    ticket_code: str


class TicketUpdate(BaseModel):
    status: Optional[TicketStatus] = None
    assigned_to_id: Optional[str] = None
    resolved_notes: Optional[str] = None


class TicketResponse(BaseModel):
    id: str
    ticket_code: str
    title: str
    description: str
    status: TicketStatus
    requested_by_id: str
    assigned_to_id: Optional[str]
    workspace_id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
