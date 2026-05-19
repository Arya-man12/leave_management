from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

with patch("app.database.base.MongoClient") as mock_client:
    mock_db = MagicMock()
    mock_client.return_value.__getitem__.return_value = mock_db
    from app.main import app
    from app.core.security import hash_password

client = TestClient(app)


def test_register_user():
    with patch("app.repositories.user_repo.get_user_by_email", return_value=None), \
         patch("app.core.security.hash_password", return_value="hashed_pw"), \
         patch("app.repositories.user_repo.create_user", return_value={
             "id": "abc123", "name": "John", "email": "john@example.com",
             "role": "EMPLOYEE", "department_id": None
         }):
        response = client.post("/api/auth/register", json={
            "name": "John",
            "email": "john@example.com",
            "password": "password123",
            "role": "EMPLOYEE"
        })
        assert response.status_code == 200
        data = response.json()
        assert data["email"] == "john@example.com"
        assert "password" not in data


def test_login_user():
    hashed = hash_password("password123")
    with patch("app.repositories.user_repo.get_user_by_email", return_value={
        "id": "abc123", "name": "John", "email": "john@example.com",
        "role": "EMPLOYEE", "password": hashed
    }):
        response = client.post("/api/auth/login", json={
            "email": "john@example.com",
            "password": "password123"
        })
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"


def test_invalid_login():
    with patch("app.repositories.user_repo.get_user_by_email", return_value=None):
        response = client.post("/api/auth/login", json={
            "email": "nobody@example.com",
            "password": "wrongpass"
        })
        assert response.status_code == 401
