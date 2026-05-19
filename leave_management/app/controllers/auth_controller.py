from fastapi import APIRouter
from app.schemas.user_schema import UserCreate, UserLogin, TokenOut, UserOut
from app.services import auth_service

router = APIRouter()


@router.post("/register", response_model=UserOut)
def register(data: UserCreate):
    return auth_service.register_user(data)


@router.post("/login", response_model=TokenOut)
def login(data: UserLogin):
    return auth_service.login_user(data)
