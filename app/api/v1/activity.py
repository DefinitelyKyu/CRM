from fastapi import APIRouter
from app.services.activity_service import (
    create_activity,
    get_activities,
    update_activity,
    delete_activity
)

router = APIRouter(prefix="/api/activities", tags=["activities"])

@router.get("")
def get():
    return get_activities()

@router.post("")
def create(data: dict):
    return create_activity(data)

@router.put("/{id}")
def update(id: str, data: dict):
    return update_activity(id, data)

@router.delete("/{id}")
def delete(id: str):
    return delete_activity(id)