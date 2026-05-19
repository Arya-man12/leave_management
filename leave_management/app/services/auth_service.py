from fastapi import HTTPException, status
from app.repositories import user_repo
from app.core.security import hash_password, verify_password, create_access_token
from app.schemas.user_schema import UserCreate, UserLogin


def register_user(data: UserCreate) -> dict:
    existing = user_repo.get_user_by_email(data.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    user_data = data.model_dump()
    user_data["password"] = hash_password(user_data["password"])
    created = user_repo.create_user(user_data)
    created.pop("password", None)
    return created


def login_user(data: UserLogin) -> dict:
    user = user_repo.get_user_by_email(data.email)
    if not user or not verify_password(data.password, user["password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )
    token = create_access_token({"sub": user["id"], "role": user["role"]})
    return {"access_token": token, "token_type": "bearer"}
