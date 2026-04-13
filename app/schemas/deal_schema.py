from pydantic import BaseModel

class DealCreate(BaseModel):
    title: str
    value: int
    status: str
    account_id: str