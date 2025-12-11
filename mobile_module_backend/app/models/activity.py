from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from app.core.database import Base

class Activity(Base):
    __tablename__ = "activities"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    app_name = Column(String)
    website_url = Column(String)
    active_time = Column(Integer)
    idle_time = Column(Integer)
    date = Column(DateTime)
