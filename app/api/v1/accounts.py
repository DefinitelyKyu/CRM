from fastapi import APIRouter
from app.services.account_service import get_accounts, get_account_by_id, delete_account

router = APIRouter(prefix="/api/accounts", tags=["accounts"])


@router.get("")
def list_accounts():
    return get_accounts()


@router.get("/{id}")
def get_account(id: str):
    return get_account_by_id(id)

@router.post("")
def create(data: CreateAccountRequest, authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing token")

    token = authorization.replace("Bearer ", "")
    user = get_current_user(token)

    return create_account(data, user["id"])

@router.put("/{id}")
def update(id: str, data: UpdateAccountRequest, authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing token")

    token = authorization.replace("Bearer ", "")
    user = get_current_user(token)

    return update_account(id, data, user["id"])

@router.delete("/{id}")
def delete(id: str, authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing token")

    token = authorization.replace("Bearer ", "")
    user = get_current_user(token)

    return delete_account(id, user["id"])