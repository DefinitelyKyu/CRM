from pydantic import BaseModel

class ActivityCreate(BaseModel):
    type: str
    note: str
    contact_id: str