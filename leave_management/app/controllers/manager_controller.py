from fastapi import APIRouter, Depends, Query
from app.services import leave_service, user_service
from app.dependencies.rbac import require_role
from app.core.pagination import paginate

router = APIRouter()

manager_dep = Depends(require_role("MANAGER"))


@router.get("/department/employees")
def get_department_employees(current_user=manager_dep):
    dept_id = current_user.get("department_id")
    if not dept_id:
        return []
    from app.repositories import user_repo
    employees = user_repo.get_users_by_department(dept_id)
    for e in employees:
        e.pop("password", None)
    return employees


@router.get("/department/leaves")
def get_department_leaves(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1),
    current_user=manager_dep
):
    leaves = leave_service.get_department_leaves(current_user["id"])
    return paginate(leaves, page, size)


@router.put("/leaves/{leave_id}/approve")
def approve_leave(leave_id: str, current_user=manager_dep):
    return leave_service.approve_or_reject_leave(leave_id, current_user["id"], "APPROVED")


@router.put("/leaves/{leave_id}/reject")
def reject_leave(leave_id: str, current_user=manager_dep):
    return leave_service.approve_or_reject_leave(leave_id, current_user["id"], "REJECTED")
