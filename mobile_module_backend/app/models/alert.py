from sqlalchemy import Column, Integer, Text, DateTime, Enum, func
from app.core.database import Base
import enum

class AlertType(str, enum.Enum):
    idle = "idle"
    deadline = "deadline"
    anomaly = "anomaly"
    custom = "custom"

class AlertStatus(str, enum.Enum):
    pending = "pending"
    sent = "sent"

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, index=True)  # simple integer
    type = Column(Enum(AlertType), nullable=False)
    message = Column(Text, nullable=False)
    status = Column(Enum(AlertStatus), default=AlertStatus.pending)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
