from fastapi import APIRouter
from app.clients.user_client import get_user_health, create_user

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/health")
def users_health():
    return get_user_health()


@router.post("/")
def users_create():
    return create_user()
