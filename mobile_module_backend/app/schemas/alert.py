from pydantic import BaseModel
from datetime import datetime
from enum import Enum


class AlertType(str, Enum):
    idle = "idle"
    deadline = "deadline"
    anomaly = "anomaly"
    custom = "custom"


class AlertStatus(str, Enum):
    pending = "pending"
    sent = "sent"


class AlertCreate(BaseModel):
    employee_id: int
    type: AlertType
    message: str


class AlertRead(BaseModel):
    id: int
    employee_id: int
    type: AlertType
    message: str
    status: AlertStatus
    created_at: datetime

    class Config:
        from_attributes = True
