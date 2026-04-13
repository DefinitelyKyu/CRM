from fastapi import APIRouter
from app.schemas.quote_schema import QuoteCreate
from app.services.quote_service import get_quotes, create_quote

router = APIRouter(prefix="/api/quotes", tags=["quotes"])

@router.get("")
def get():
    return get_quotes()

@router.post("")
def create(data: QuoteCreate):
    return create_quote(data.dict())