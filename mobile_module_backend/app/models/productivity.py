from sqlalchemy import Column, Integer, Date, ForeignKey
from app.core.database import Base

class Productivity(Base):
    __tablename__ = "productivity"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    score = Column(Integer)
    date = Column(Date)
