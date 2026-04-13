from fastapi import APIRouter, Header, HTTPException
from app.schemas.auth_schema import SignupRequest, SigninRequest
from app.services.auth_service import signup_user, signin_user, get_current_user

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.get("/health")
def health():
    return {"status": "ok"}

@router.post("/signup")
def signup(data: SignupRequest):
    return signup_user(data)


@router.post("/signin")
def signin(data: SigninRequest):
    return signin_user(data)


@router.get("/me")
def me(authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing token")

    token = authorization.replace("Bearer ", "")
    user = get_current_user(token)

    return {"user": user}