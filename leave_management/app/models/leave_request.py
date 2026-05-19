from enum import Enum


class LeaveStatus(str, Enum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"


class LeaveRequestModel:
    collection_name = "leave_requests"

    @staticmethod
    def schema():
        return {
            "id": str,
            "employee_id": str,
            "start_date": str,
            "end_date": str,
            "reason": str,
            "status": LeaveStatus,
            "approved_by": str,
        }
