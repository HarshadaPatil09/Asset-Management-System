from sqlalchemy import Column, String, Float, Date, ForeignKey, Text, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy import Enum as SQLAEnum
from datetime import datetime
import uuid
import enum
from src.database.database import Base


class AllocationStatus(enum.Enum):
    AVAILABLE = "AVAILABLE"
    ALLOCATED = "ALLOCATED"
    UNDER_MAINTENANCE = "UNDER MAINTENANCE"
    RETIRED = "RETIRED"

class MaintenanceStatus(enum.Enum):
    GOOD = "GOOD"
    NEEDS_REPAIR = "NEEDS REPAIR"
    DAMAGED = "DAMAGED"

class Asset(Base):
    __tablename__ = "assets"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    asset_code = Column(String(10), unique=True, nullable=False)
    asset_name = Column(String(100), nullable=False)
    asset_type = Column(String(50), nullable=False)
    brand = Column(String(50), nullable=True)
    model_number = Column(String(50), nullable=True)
    serial_number = Column(String(100), nullable=True)
    configuration = Column(String(255), nullable=True)
    color = Column(String(30), nullable=True)

    purchase_date = Column(Date, nullable=True)
    purchase_cost = Column(Float, nullable=True)
    vendor_name = Column(String(100), nullable=True)
    invoice_number = Column(String(50), nullable=True)
    warranty_expiry = Column(Date, nullable=True)

    assigned_to_id = Column(String, ForeignKey("users.id"), nullable=True)
    assigned_date = Column(Date, nullable=True)
    return_date = Column(Date, nullable=True)
    allocation_status = Column(
    String,
    nullable=False
)
    workspace_id = Column(String, ForeignKey("workspaces.id"), nullable=False)

    last_service_date = Column(Date, nullable=True)
    next_service_due = Column(Date, nullable=True)
    maintenance_status = Column(
    String,
    nullable=False
)

    maintenance_notes = Column(Text, nullable=True)

    created_by = Column(String(100), nullable=True)
    updated_by = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    assigned_to = relationship("User", back_populates="assigned_assets")
    workspace = relationship("Workspace", back_populates="assets")
