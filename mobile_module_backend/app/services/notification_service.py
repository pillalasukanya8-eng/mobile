from sqlalchemy.orm import Session
from app.models.mobile_token import MobileToken
from app.schemas.notification_schema import RegisterTokenSchema
from app.utils.response import success
import requests
from app.core.config import settings

def register_device_token(data: RegisterTokenSchema, db: Session):
    token_entry = MobileToken(user_id=data.user_id, token=data.token)
    db.add(token_entry)
    db.commit()
    return success("Token registered")

def send_push_notification(user_id: int, title: str, body: str, db: Session):
    token = db.query(MobileToken).filter(MobileToken.user_id == user_id).first()

    if not token:
        return {"status": False, "message": "User token not found"}

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"key={settings.FIREBASE_SERVER_KEY}"
    }

    payload = {
        "to": token.token,
        "notification": {
            "title": title,
            "body": body
        }
    }

    requests.post("https://fcm.googleapis.com/fcm/send", json=payload, headers=headers)
    return success("Notification sent")
