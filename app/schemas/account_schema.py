from pydantic import BaseModel, EmailStr

class CreateAccountRequest(BaseModel):
    name: str
    industry: str
    email: EmailStr

class UpdateAccountRequest(BaseModel):
    name: str
    industry: str