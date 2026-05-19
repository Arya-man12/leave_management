from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

with patch("app.database.base.MongoClient") as mock_client:
    mock_db = MagicMock()
    mock_client.return_value.__getitem__.return_value = mock_db
    from app.main import app
    from app.core.security import create_access_token

client = TestClient(app)


def get_token(role: str, user_id: str = "user001") -> str:
    return create_access_token({"sub": user_id, "role": role})


def test_employee_apply_leave():
    employee = {
        "id": "emp001", "name": "Alice", "email": "alice@example.com",
        "role": "EMPLOYEE", "department_id": "dept001"
    }
    new_leave = {
        "id": "leave001", "employee_id": "emp001",
        "start_date": "2026-04-01", "end_date": "2026-04-03",
        "reason": "Vacation", "status": "PENDING", "approved_by": None
    }

    token = get_token("EMPLOYEE", "emp001")
    headers = {"Authorization": f"Bearer {token}"}

    with patch("app.repositories.user_repo.get_user_by_id", return_value=employee), \
         patch("app.repositories.leave_repo.check_overlap", return_value=False), \
         patch("app.repositories.leave_repo.create_leave", return_value=new_leave):
        response = client.post("/api/employee/leave", json={
            "start_date": "2026-04-01",
            "end_date": "2026-04-03",
            "reason": "Vacation"
        }, headers=headers)
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "PENDING"
        assert data["employee_id"] == "emp001"


def test_manager_approve_leave():
    manager = {
        "id": "mgr001", "name": "Bob", "email": "bob@example.com",
        "role": "MANAGER", "department_id": "dept001"
    }
    dept = {"id": "dept001", "name": "Engineering", "manager_id": "mgr001"}
    employee = {
        "id": "emp001", "name": "Alice", "email": "alice@example.com",
        "role": "EMPLOYEE", "department_id": "dept001"
    }
    leave = {
        "id": "leave001", "employee_id": "emp001",
        "start_date": "2026-04-01", "end_date": "2026-04-03",
        "reason": "Vacation", "status": "PENDING", "approved_by": None
    }
    approved_leave = {**leave, "status": "APPROVED", "approved_by": "mgr001"}

    token = get_token("MANAGER", "mgr001")
    headers = {"Authorization": f"Bearer {token}"}

    with patch("app.repositories.user_repo.get_user_by_id", return_value=manager), \
         patch("app.repositories.leave_repo.get_leave_by_id", return_value=leave), \
         patch("app.repositories.department_repo.get_department_by_manager", return_value=dept), \
         patch("app.repositories.user_repo.get_user_by_id", side_effect=[manager, employee]), \
         patch("app.repositories.leave_repo.update_leave", return_value=approved_leave):
        response = client.put("/api/manager/leaves/leave001/approve", headers=headers)
        assert response.status_code == 200


def test_unauthorized_access():
    token = get_token("EMPLOYEE", "emp001")
    headers = {"Authorization": f"Bearer {token}"}

    employee = {
        "id": "emp001", "name": "Alice", "email": "alice@example.com",
        "role": "EMPLOYEE", "department_id": "dept001"
    }
    with patch("app.repositories.user_repo.get_user_by_id", return_value=employee):
        response = client.get("/api/admin/users", headers=headers)
        assert response.status_code == 403
