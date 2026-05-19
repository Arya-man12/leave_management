from fastapi import HTTPException
from app.repositories import department_repo, user_repo
from app.schemas.department_schema import DepartmentCreate, DepartmentUpdate


def create_department(data: DepartmentCreate) -> dict:
    if data.manager_id:
        manager = user_repo.get_user_by_id(data.manager_id)
        if not manager:
            raise HTTPException(status_code=404, detail="Manager not found")
    dept_data = data.model_dump()
    return department_repo.create_department(dept_data)


def get_department(dept_id: str) -> dict:
    dept = department_repo.get_department_by_id(dept_id)
    if not dept:
        raise HTTPException(status_code=404, detail="Department not found")
    return dept


def list_departments() -> list:
    return department_repo.get_all_departments()


def update_department(dept_id: str, data: DepartmentUpdate) -> dict:
    dept = department_repo.get_department_by_id(dept_id)
    if not dept:
        raise HTTPException(status_code=404, detail="Department not found")
    if data.manager_id:
        manager = user_repo.get_user_by_id(data.manager_id)
        if not manager:
            raise HTTPException(status_code=404, detail="Manager not found")
    update_data = {k: v for k, v in data.model_dump().items() if v is not None}
    return department_repo.update_department(dept_id, update_data)


def delete_department(dept_id: str) -> dict:
    dept = department_repo.get_department_by_id(dept_id)
    if not dept:
        raise HTTPException(status_code=404, detail="Department not found")
    department_repo.delete_department(dept_id)
    return {"message": "Department deleted"}


def assign_manager(dept_id: str, manager_id: str) -> dict:
    dept = department_repo.get_department_by_id(dept_id)
    if not dept:
        raise HTTPException(status_code=404, detail="Department not found")
    manager = user_repo.get_user_by_id(manager_id)
    if not manager:
        raise HTTPException(status_code=404, detail="Manager not found")
    return department_repo.update_department(dept_id, {"manager_id": manager_id})
