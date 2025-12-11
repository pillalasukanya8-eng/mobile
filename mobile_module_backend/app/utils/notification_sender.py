from .email_sender import send_email
from .firebase_push import send_push

async def notify_employee(employee, title, message):
    if employee.get("email"):
        await send_email(employee["email"], title, message)

    if employee.get("firebase_token"):
        await send_push(employee["firebase_token"], title, message)
