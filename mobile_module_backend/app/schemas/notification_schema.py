from pydantic import BaseModel

class TokenRegister(BaseModel):
    user_id: int
    token: str

    class Config:
        from_attributes = True
