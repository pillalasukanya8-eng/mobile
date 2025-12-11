from sqlalchemy import Column, Integer, String, Boolean, JSON, DateTime, func
from app.db.database import Base

class AlertRule(Base):
    __tablename__ = "alert_rules"

    id = Column(Integer, primary_key=True, index=True)
    rule_name = Column(String(255), nullable=False)
    condition = Column(JSON, nullable=False)
    created_by = Column(Integer, nullable=True)
    active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
