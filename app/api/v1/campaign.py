from fastapi import APIRouter
from app.schemas.campaign_schema import CampaignCreate
from app.services.campaign_service import (
    get_campaigns,
    create_campaign,
    add_member
)

router = APIRouter(prefix="/api/campaigns", tags=["campaigns"])

@router.get("")
def get():
    return get_campaigns()

@router.post("")
def create(data: CampaignCreate):
    return create_campaign(data.dict())

@router.post("/{id}/members")
def add(id: str, data: dict):
    return add_member(id, data["contact_id"])