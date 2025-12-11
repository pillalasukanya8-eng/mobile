import requests
from app.core.config import settings

FCM_URL = "https://fcm.googleapis.com/fcm/send"

def send_fcm_message(token: str, title: str, body: str, data: dict = None):
    """
    Send a push notification using Firebase Cloud Messaging (FCM)
    """

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"key={settings.FIREBASE_SERVER_KEY}"
    }

    payload = {
        "to": token,
        "notification": {
            "title": title,
            "body": body
        },
        "data": data or {}
    }

    response = requests.post(FCM_URL, json=payload, headers=headers)

    return {
        "status_code": response.status_code,
        "response": response.json() if response.content else {}
    }
