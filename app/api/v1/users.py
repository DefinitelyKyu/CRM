from fastapi import APIRouter
from app.services.user_service import get_users

router = APIRouter(prefix="/api/users", tags=["users"])

@router.get("")
def users():
    return get_users()