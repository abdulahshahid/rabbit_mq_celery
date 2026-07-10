import time
from app.core.celery_app import celery_app

@celery_app.task
def send_verification_email(email: str):
    print(f"[{email}] Starting email verification process...")
    # Simulate the time delay of connecting to an SMTP server and sending an email
    time.sleep(3)
    print(f"[{email}] Successfully sent verification email to {email}!")
    return True
