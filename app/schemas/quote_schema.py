from pydantic import BaseModel

class QuoteCreate(BaseModel):
    title: str
    amount: int
    opportunity_id: str