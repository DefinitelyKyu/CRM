from fastapi import APIRouter
from app.schemas.ticket_schema import TicketCreate
from app.services.ticket_service import (
    get_tickets,
    create_ticket,
    get_messages,
    create_message
)

router = APIRouter(prefix="/api/tickets", tags=["tickets"])

@router.get("")
def get():
    return get_tickets()

@router.post("")
def create(data: TicketCreate):
    return create_ticket(data.dict())

@router.get("/{id}/messages")
def messages(id: str):
    return get_messages(id)

@router.post("/{id}/messages")
def add_message(id: str, data: dict):
    return create_message(id, data)