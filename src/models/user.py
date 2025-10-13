from sqlalchemy import Column, String, ForeignKey, DateTime, Integer
from sqlalchemy.orm import relationship
from datetime import datetime
from src.database.database import Base
import uuid

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    username = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    role_id = Column(String, ForeignKey("roles.id"), nullable=False)
    created_by = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    city = Column(String, nullable=True)
    state = Column(String, nullable=True)
    country = Column(String, nullable=True)
    pincode = Column(String, nullable=True)
    department = Column(String, nullable=True)
    designation = Column(String, nullable=True)
    phone = Column(String, nullable=True)
    address = Column(String, nullable=True)
    date_of_joining = Column(String, nullable=True)
    gender = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    role = relationship("Role", back_populates="users")
    workspaces = relationship("Workspace", back_populates="owner", cascade="all, delete-orphan")
    assigned_assets = relationship("Asset", back_populates="assigned_to")

    # Fixed relationships for Ticket
    tickets_requested = relationship(
        "Ticket",
        back_populates="requester",
        foreign_keys="Ticket.requested_by_id"
    )
    tickets_assigned = relationship(
        "Ticket",
        back_populates="assignee",
        foreign_keys="Ticket.assigned_to_id"
    )
