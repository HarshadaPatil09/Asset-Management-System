from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from src.database.database import Base
import uuid

class Workspace(Base):
    __tablename__ = "workspaces"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False, unique=True)
    description = Column(Text)
    company_type = Column(String)
    registration_number = Column(String)
    industry = Column(String)
    gst_number = Column(String)
    pan_number = Column(String)
    website = Column(String)
    contact_email = Column(String)
    contact_number = Column(String)
    address = Column(String)
    city = Column(String)
    state = Column(String)
    country = Column(String)
    pincode = Column(String)
    employee_count = Column(Integer)
    department_count = Column(Integer)
    asset_count = Column(Integer)
    active_projects = Column(Integer)
    inactive_projects = Column(Integer)
    revenue = Column(Integer)
    expenditure = Column(Integer)
    profit = Column(Integer)
    established_year = Column(Integer)
    certifications = Column(String)
    created_by = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    owner_id = Column(String, ForeignKey("users.id"))
    owner = relationship("User", back_populates="workspaces")
    assets = relationship("Asset", back_populates="workspace", cascade="all, delete-orphan")
    tickets = relationship("Ticket", back_populates="workspace", cascade="all, delete-orphan")



