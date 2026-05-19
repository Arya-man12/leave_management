from fastapi import APIRouter, Depends
from app.schemas.leave_schema import LeaveCreate, LeaveOut
from app.services import leave_service
from app.dependencies.rbac import require_role

router = APIRouter()

employee_dep = Depends(require_role("EMPLOYEE"))


@router.post("/leave", response_model=LeaveOut)
def apply_leave(data: LeaveCreate, current_user=employee_dep):
    return leave_service.apply_leave(current_user["id"], data)


@router.get("/leaves")
def my_leaves(current_user=employee_dep):
    return leave_service.get_employee_leaves(current_user["id"])
