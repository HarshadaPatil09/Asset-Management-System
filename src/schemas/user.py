from pydantic import BaseModel
from typing import Optional

class CreateUser(BaseModel):
    username: str
    email: str
    password: str
    role_name: str  
    state: Optional[str] = None
    city:Optional[str]=None
    country: Optional[str] = None
    pincode: Optional[str] = None
    department: Optional[str] = None
    designation: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    date_of_joining: Optional[str] = None
    gender:str
    age:int

    
class UserResponse(BaseModel):
    id: str
    username: str
    email: str
    role_name: str
    created_by: str

    class Config:
        orm_mode = True


class UpdateUser(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None
    contact_number: Optional[str] = None
    department: Optional[str] = None
    designation: Optional[str] = None
    status: Optional[str] = None  

    class Config:
        from_attributes = True