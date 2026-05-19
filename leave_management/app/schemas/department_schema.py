from pydantic import BaseModel
from typing import Optional


class DepartmentCreate(BaseModel):
    name: str
    manager_id: Optional[str] = None


class DepartmentUpdate(BaseModel):
    name: Optional[str] = None
    manager_id: Optional[str] = None


class DepartmentOut(BaseModel):
    id: str
    name: str
    manager_id: Optional[str] = None
