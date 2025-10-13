from pydantic import BaseModel, Field
from datetime import date, datetime
from typing import Optional
from enum import Enum
from uuid import UUID


class AllocationStatus(str, Enum):
    AVAILABLE = "AVAILABLE"
    ALLOCATED = "ALLOCATED"
    UNDER_MAINTENANCE = "UNDER MAINTENANCE"
    RETIRED = "RETIRED"

class MaintenanceStatus(str, Enum):
    GOOD = "GOOD"
    NEEDS_REPAIR = "NEEDS REPAIR"
    DAMAGED = "DAMAGED"

class AssetBase(BaseModel):
    asset_code: str = Field(..., example="L0001")
    asset_name: str = Field(..., example="Lenovo ThinkPad")
    asset_type: str = Field(..., example="Laptop")
    brand: Optional[str] = None
    model_number: Optional[str] = None
    serial_number: Optional[str] = None
    configuration: Optional[str] = None
    color: Optional[str] = None

    purchase_date: Optional[date] = None
    purchase_cost: Optional[float] = None
    vendor_name: Optional[str] = None
    invoice_number: Optional[str] = None
    warranty_expiry: Optional[date] = None

    assigned_to_id: Optional[UUID] = None
    assigned_date: Optional[date] = None
    return_date: Optional[date] = None
    allocation_status: AllocationStatus
    workspace_id: UUID

    last_service_date: Optional[date] = None
    next_service_due: Optional[date] = None
    maintenance_status: MaintenanceStatus
    maintenance_notes: Optional[str] = None

# ---------------- CREATE / UPDATE SCHEMAS ----------------
class CreateAsset(AssetBase):
    pass

class UpdateAsset(BaseModel):
    asset_name: Optional[str] = None
    brand: Optional[str] = None
    configuration: Optional[str] = None
    color: Optional[str] = None
    allocation_status: Optional[AllocationStatus] = None
    maintenance_status: Optional[MaintenanceStatus] = None
    maintenance_notes: Optional[str] = None

class AssetResponse(AssetBase):
    id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True 
