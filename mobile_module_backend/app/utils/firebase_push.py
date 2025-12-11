# mypy: disable-error-code="import"
# type: ignore[import]

import firebase_admin
from firebase_admin import messaging, credentials
from app.core.config import settings

firebase_app = None

if settings.FIREBASE_CREDENTIALS:
    try:
        cred = credentials.Certificate(settings.FIREBASE_CREDENTIALS)
        firebase_app = firebase_admin.initialize_app(cred)
    except:
        firebase_app = firebase_admin.get_app()

async def send_push(token: str, title: str, body: str):
    if not firebase_app:
        return False

    message = messaging.Message(
        token=token,
        notification=messaging.Notification(title=title, body=body),
    )
    return messaging.send(message)
