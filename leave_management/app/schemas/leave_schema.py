from pydantic import BaseModel
from typing import Optional
from app.models.leave_request import LeaveStatus


class LeaveCreate(BaseModel):
    start_date: str
    end_date: str
    reason: str


class LeaveUpdate(BaseModel):
    status: LeaveStatus
    approved_by: Optional[str] = None


class LeaveOut(BaseModel):
    id: str
    employee_id: str
    start_date: str
    end_date: str
    reason: str
    status: LeaveStatus
    approved_by: Optional[str] = None
