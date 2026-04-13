from pydantic import BaseModel

class ContactCreate(BaseModel):
    name: str
    email: str
    account_id: str