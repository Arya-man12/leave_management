from pydantic import BaseModel, EmailStr
from typing import Optional
from app.models.user import Role


class UserCreate(BaseModel):
    name: str
    email: str
    password: str
    role: Role = Role.EMPLOYEE
    department_id: Optional[str] = None


class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    role: Optional[Role] = None
    department_id: Optional[str] = None


class UserOut(BaseModel):
    id: str
    name: str
    email: str
    role: Role
    department_id: Optional[str] = None


class UserLogin(BaseModel):
    email: str
    password: str


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
