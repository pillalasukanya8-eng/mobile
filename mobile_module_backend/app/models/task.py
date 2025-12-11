from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from app.core.database import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    description = Column(String)
    assigned_to = Column(Integer, ForeignKey("users.id"))
    status = Column(String)  # todo / progress / done
    due_date = Column(DateTime)
