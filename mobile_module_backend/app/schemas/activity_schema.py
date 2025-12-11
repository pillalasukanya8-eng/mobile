from pydantic import BaseModel
from datetime import datetime

class ActivityCreate(BaseModel):
    user_id: int
    app_name: str | None = None
    website_url: str | None = None
    active_time: int
    idle_time: int
    date: datetime

    class Config:
        from_attributes = True
