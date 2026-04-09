from pydantic import BaseModel
from datetime import date

class EmployeeBase(BaseModel):
    first_name: str
    last_name: str
    department: str
    position: str
    hire_date: date
    about: str

class EmployeeCreate(EmployeeBase):
    pass

class EventBase(BaseModel):
    type: str
    title: str
    description: str
    date: date
    employee_id: int

class TimeOffBase(BaseModel):
    type: str
    start_date: date
    end_date: date
    employee_id: int