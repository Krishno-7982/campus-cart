from fastapi_mail import ConnectionConfig, FastMail, MessageSchema, MessageType
from app.config import settings
from typing import List
conf = ConnectionConfig(
    MAIL_USERNAME=settings.MAIL_USERNAME,
    MAIL_PASSWORD=settings.MAIL_PASSWORD,
    MAIL_FROM=settings.MAIL_FROM,
    MAIL_FROM_NAME=settings.MAIL_FROM_NAME,
    MAIL_SERVER=settings.MAIL_SERVER,
    MAIL_PORT=settings.MAIL_PORT,
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True,
)

async def send_email(emails: List[str], name: str, link: str):
    html = f"""
    <p>Hi {name}, welcome to NIT Meghalaya's Campus Cart!</p>
    <p>Please verify your email by clicking the link below (valid for 24 hours):</p>
    <p><a href="{link}">Verify my email</a></p>
    """
    try:
        message = MessageSchema(
            subject="Verify your Campus Cart email",
            recipients=emails,
            body=html,
            subtype=MessageType.html,
        )
        await FastMail(conf).send_message(message)
    except Exception as e:
        print(f"Failed to send email to {emails}: {e}")