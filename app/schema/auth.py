from pydantic import BaseModel



class UserSignupSchema(BaseModel):
    email: str
