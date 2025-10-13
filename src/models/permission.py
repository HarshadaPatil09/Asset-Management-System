from sqlalchemy import Column, String
from src.database.database import Base
import uuid

class Permission(Base):
    __tablename__ = "permissions"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)          
    api_endpoint = Column(String, nullable=False)  
    method = Column(String, nullable=False)        
