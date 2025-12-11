from pydantic import BaseModel
from datetime import date

class ProductivityCreate(BaseModel):
    user_id: int
    score: int
    date: date

    class Config:
        from_attributes = True
