from fastapi import HTTPException
from app.repositories import leave_repo, user_repo, department_repo
from app.schemas.leave_schema import LeaveCreate, LeaveUpdate
from app.models.leave_request import LeaveStatus


def apply_leave(employee_id: str, data: LeaveCreate) -> dict:
    employee = user_repo.get_user_by_id(employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    if data.start_date > data.end_date:
        raise HTTPException(status_code=400, detail="start_date must be before end_date")

    if leave_repo.check_overlap(employee_id, data.start_date, data.end_date):
        raise HTTPException(status_code=400, detail="Overlapping leave request exists")

    leave_data = {
        "employee_id": employee_id,
        "start_date": data.start_date,
        "end_date": data.end_date,
        "reason": data.reason,
        "status": LeaveStatus.PENDING,
        "approved_by": None,
    }
    return leave_repo.create_leave(leave_data)


def get_employee_leaves(employee_id: str) -> list:
    return leave_repo.get_leaves_by_employee(employee_id)


def get_all_leaves() -> list:
    return leave_repo.get_all_leaves()


def get_department_leaves(manager_id: str) -> list:
    dept = department_repo.get_department_by_manager(manager_id)
    if not dept:
        raise HTTPException(status_code=404, detail="No department found for this manager")
    employees = user_repo.get_users_by_department(dept["id"])
    employee_ids = [e["id"] for e in employees]
    return leave_repo.get_leaves_by_department(employee_ids)


def approve_or_reject_leave(leave_id: str, manager_id: str, action: str) -> dict:
    leave = leave_repo.get_leave_by_id(leave_id)
    if not leave:
        raise HTTPException(status_code=404, detail="Leave request not found")

    if leave["status"] != LeaveStatus.PENDING:
        raise HTTPException(status_code=400, detail="Only PENDING leaves can be approved or rejected")

    dept = department_repo.get_department_by_manager(manager_id)
    if not dept:
        raise HTTPException(status_code=403, detail="Manager has no department")

    employee = user_repo.get_user_by_id(leave["employee_id"])
    if not employee or employee.get("department_id") != dept["id"]:
        raise HTTPException(status_code=403, detail="Leave does not belong to manager's department")

    if action not in ["APPROVED", "REJECTED"]:
        raise HTTPException(status_code=400, detail="Action must be APPROVED or REJECTED")

    update = {"status": action, "approved_by": manager_id}
    return leave_repo.update_leave(leave_id, update)


def admin_override_leave(leave_id: str, data: LeaveUpdate, admin_id: str) -> dict:
    leave = leave_repo.get_leave_by_id(leave_id)
    if not leave:
        raise HTTPException(status_code=404, detail="Leave request not found")
    update = data.model_dump()
    update["approved_by"] = admin_id
    return leave_repo.update_leave(leave_id, update)


def delete_leave(leave_id: str) -> dict:
    leave = leave_repo.get_leave_by_id(leave_id)
    if not leave:
        raise HTTPException(status_code=404, detail="Leave request not found")
    leave_repo.delete_leave(leave_id)
    return {"message": "Leave request deleted"}
