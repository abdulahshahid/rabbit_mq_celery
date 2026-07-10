from fastapi import APIRouter, HTTPException
from app.schema.auth import UserSignupSchema
from app.services.publisher import publish_message
from app.tasks.email_tasks import send_verification_email

router = APIRouter()

@router.post("/signup")
def signup_user(user: UserSignupSchema):
    try:
        # Trigger the celery task asynchronously using .delay()
        send_verification_email.delay(user.email)
        return {
            "status": "success", 
            "message": "Signup successful! Check your email for the verification link."
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

