from sqlalchemy import Column, String, DateTime, ForeignKey
from datetime import datetime
from src.database.database import Base

class SessionModel(Base):
    __tablename__ = "sessions"
    id = Column(String, primary_key=True)
    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    email = Column(String, nullable=False)
    status = Column(String, default="active")  
    created_at = Column(DateTime, default=datetime.utcnow)
