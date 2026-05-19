from enum import Enum


class Role(str, Enum):
    ADMIN = "ADMIN"
    MANAGER = "MANAGER"
    EMPLOYEE = "EMPLOYEE"


class UserModel:
    collection_name = "users"

    @staticmethod
    def schema():
        return {
            "id": str,
            "name": str,
            "email": str,
            "password": str,
            "role": Role,
            "department_id": str,
        }
