from fastapi import APIRouter, Depends, Query
from app.schemas.user_schema import UserCreate, UserUpdate, UserOut
from app.schemas.department_schema import DepartmentCreate, DepartmentUpdate, DepartmentOut
from app.schemas.leave_schema import LeaveUpdate, LeaveOut
from app.services import user_service, department_service, leave_service
from app.dependencies.rbac import require_role
from app.core.pagination import paginate

router = APIRouter()

admin_dep = Depends(require_role("ADMIN"))


# --- Users ---

@router.post("/users", response_model=UserOut)
def create_user(data: UserCreate, current_user=admin_dep):
    return user_service.create_user(data)


@router.get("/users")
def list_users(current_user=admin_dep):
    return user_service.list_users()


@router.get("/users/{user_id}", response_model=UserOut)
def get_user(user_id: str, current_user=admin_dep):
    return user_service.get_user(user_id)


@router.put("/users/{user_id}", response_model=UserOut)
def update_user(user_id: str, data: UserUpdate, current_user=admin_dep):
    return user_service.update_user(user_id, data)


@router.delete("/users/{user_id}")
def delete_user(user_id: str, current_user=admin_dep):
    return user_service.delete_user(user_id)


# --- Departments ---

@router.post("/departments", response_model=DepartmentOut)
def create_department(data: DepartmentCreate, current_user=admin_dep):
    return department_service.create_department(data)


@router.get("/departments")
def list_departments(current_user=admin_dep):
    return department_service.list_departments()


@router.get("/departments/{dept_id}", response_model=DepartmentOut)
def get_department(dept_id: str, current_user=admin_dep):
    return department_service.get_department(dept_id)


@router.put("/departments/{dept_id}", response_model=DepartmentOut)
def update_department(dept_id: str, data: DepartmentUpdate, current_user=admin_dep):
    return department_service.update_department(dept_id, data)


@router.delete("/departments/{dept_id}")
def delete_department(dept_id: str, current_user=admin_dep):
    return department_service.delete_department(dept_id)


@router.put("/departments/{dept_id}/assign-manager")
def assign_manager(dept_id: str, manager_id: str, current_user=admin_dep):
    return department_service.assign_manager(dept_id, manager_id)


# --- Leaves ---

@router.get("/leaves")
def list_all_leaves(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1),
    current_user=admin_dep
):
    leaves = leave_service.get_all_leaves()
    return paginate(leaves, page, size)


@router.put("/leaves/{leave_id}/override", response_model=LeaveOut)
def override_leave(leave_id: str, data: LeaveUpdate, current_user=admin_dep):
    return leave_service.admin_override_leave(leave_id, data, current_user["id"])


@router.delete("/leaves/{leave_id}")
def delete_leave(leave_id: str, current_user=admin_dep):
    return leave_service.delete_leave(leave_id)
