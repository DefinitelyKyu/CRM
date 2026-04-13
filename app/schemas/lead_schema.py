from pydantic import BaseModel
from typing import Optional

class LeadCreate(BaseModel):
    name: str
    email: str
    status: Optional[str] = "new"

class LeadUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    status: Optional[str] = None