from pydantic import BaseModel

class MessageSchema(BaseModel):
    queue_name: str = "test_queue"
    content: str

class UserSignupSchema(BaseModel):
    username: str
    email: str
