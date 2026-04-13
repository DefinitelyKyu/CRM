from fastapi import APIRouter
from app.services.opportunity_service import (
    create_opportunity,
    get_opportunities,
    update_opportunity
)
from app.schemas.deal_schema import DealCreate, DealUpdate

router = APIRouter(prefix="/api/opportunities", tags=["opportunities"])

@router.get("")
def get():
    return get_opportunities()

@router.post("")
def create(data: DealCreate):
    return create_opportunity(data.dict())

@router.patch("/{id}")
def update(id: str, data: DealUpdate):
    return update_opportunity(id, data.dict(exclude_unset=True))