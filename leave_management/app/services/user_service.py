from fastapi import HTTPException
from app.repositories import user_repo
from app.schemas.user_schema import UserCreate, UserUpdate
from app.core.security import hash_password


def create_user(data: UserCreate) -> dict:
    existing = user_repo.get_user_by_email(data.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    user_data = data.model_dump()
    user_data["password"] = hash_password(user_data["password"])
    created = user_repo.create_user(user_data)
    created.pop("password", None)
    return created


def get_user(user_id: str) -> dict:
    user = user_repo.get_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.pop("password", None)
    return user


def list_users() -> list:
    users = user_repo.get_all_users()
    for u in users:
        u.pop("password", None)
    return users


def update_user(user_id: str, data: UserUpdate) -> dict:
    existing = user_repo.get_user_by_id(user_id)
    if not existing:
        raise HTTPException(status_code=404, detail="User not found")
    update_data = {k: v for k, v in data.model_dump().items() if v is not None}
    updated = user_repo.update_user(user_id, update_data)
    updated.pop("password", None)
    return updated


def delete_user(user_id: str) -> dict:
    existing = user_repo.get_user_by_id(user_id)
    if not existing:
        raise HTTPException(status_code=404, detail="User not found")
    user_repo.delete_user(user_id)
    return {"message": "User deleted"}
