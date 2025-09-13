import datetime
from typing import List, Optional
from pydantic import BaseModel, Field

class EmployeeBase(BaseModel):
    name: str
    department: str
    salary: float
    joining_date: datetime.date
    skills: List[str]

class EmployeeCreate(EmployeeBase):
    employee_id: str = Field(..., example="E123")

class EmployeeUpdate(BaseModel):
    name: Optional[str]
    department: Optional[str]
    salary: Optional[float]
    joining_date: Optional[datetime.date]
    skills: Optional[List[str]]

class Token(BaseModel):
    access_token: str
    token_type: str
