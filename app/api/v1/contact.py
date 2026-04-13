from fastapi import APIRouter
from app.schemas.contact_schema import ContactCreate
from app.services.contact_service import create_contact, get_contacts, get_contact_by_id

router = APIRouter()

@router.post("/contacts")
def create(contact: ContactCreate):
    return create_contact(contact.dict())

@router.get("/contacts")
def get():
    return get_contacts() 

@router.get("/contacts/{id}")
def get_one(id: str):
    return get_contact_by_id(id)