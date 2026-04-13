from fastapi import APIRouter
from app.schemas.lead_schema import LeadCreate, LeadUpdate
from app.services.lead_service import (
    create_lead,
    get_leads,
    get_lead_by_id,
    update_lead,
    delete_lead
)

router = APIRouter(prefix="/api/leads", tags=["leads"])

@router.post("")
def create(data: LeadCreate):
    return create_lead(data.dict())

@router.get("")
def get():
    return get_leads()

@router.get("/{id}")
def get_one(id: str):
    return get_lead_by_id(id)

@router.patch("/{id}")
def update(id: str, data: LeadUpdate):
    return update_lead(id, data.dict(exclude_unset=True))

@router.delete("/{id}")
def delete(id: str):
    return delete_lead(id)