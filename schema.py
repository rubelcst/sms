from datetime import datetime
from pydantic import BaseModel
from typing import Optional

class StudentCreate(BaseModel):
    name: str
    age: int
    email: str
    roll_number: str

class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    email: str
    roll_number: str

    class Config:
        from_attributes = True

class StudentUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    email: Optional[str] = None