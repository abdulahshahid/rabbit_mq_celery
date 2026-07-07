from fastapi import APIRouter, HTTPException
from app.models.message import MessageSchema, UserSignupSchema
from app.services.publisher import publish_message
from app.tasks.email_tasks import send_verification_email

router = APIRouter()

@router.post("/signup/")
def signup_user(user: UserSignupSchema):
    try:
        # Trigger the celery task asynchronously using .delay()
        send_verification_email.delay(user.email, user.username)
        return {
            "status": "success", 
            "message": "Signup successful! Check your email for the verification link."
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/send/")
def send_message_to_queue(msg: MessageSchema):
    try:
        publish_message(msg.queue_name, msg.content)
        return {"status": "success", "message": f"Message sent to queue '{msg.queue_name}'!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
