from pydantic import BaseModel
from datetime import datetime

class TaskCreate(BaseModel):
    title: str
    description: str
    assigned_to: int
    status: str
    due_date: datetime

class TaskUpdate(BaseModel):
    status: str

class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    status: str
    due_date: datetime

    class Config:
        from_attributes = True
