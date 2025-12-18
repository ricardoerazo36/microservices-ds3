from fastapi import APIRouter
from app.application.use_cases.create_user import create_user

router = APIRouter(
    prefix="/users",
    tags=["users"]
)

@router.post("/")
def create():
    return create_user()
