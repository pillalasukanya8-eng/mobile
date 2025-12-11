import time
from jose import jwt
from app.core.config import settings

def create_token(user_id: int):
    payload = {
        "user_id": user_id,
        "exp": time.time() + 86400
    }
    return jwt.encode(payload, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM)
