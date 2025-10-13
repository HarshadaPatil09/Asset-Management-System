from sqlalchemy import Column, String, Integer, DateTime, Enum, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
import uuid
from src.database.database import Base

class TicketStatus(enum.Enum):
    PENDING = "Pending"
    ACCEPTED = "Accepted"
    REJECTED = "Rejected"
    RESOLVED = "Resolved"

class TicketPriority(enum.Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    ticket_code = Column(String, unique=True, nullable=False)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    asset_type = Column(String, nullable=True)
    quantity = Column(Integer, nullable=True)
    priority = Column(Enum(TicketPriority), default=TicketPriority.MEDIUM)
    location = Column(String, nullable=True)
    status = Column(Enum(TicketStatus), default=TicketStatus.PENDING)
    resolved_notes = Column(Text, nullable=True)
    workspace_id = Column(String, ForeignKey("workspaces.id"), nullable=False)
    requested_by_id = Column(String, ForeignKey("users.id"), nullable=False)
    assigned_to_id = Column(String, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Fixed relationships for User
    requester = relationship("User", back_populates="tickets_requested", foreign_keys=[requested_by_id])
    assignee = relationship("User", back_populates="tickets_assigned", foreign_keys=[assigned_to_id])
    workspace = relationship("Workspace", back_populates="tickets")
