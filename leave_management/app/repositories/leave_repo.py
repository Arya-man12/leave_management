from bson import ObjectId
from app.database.session import get_db


def _to_dict(doc) -> dict:
    if doc is None:
        return None
    doc["id"] = str(doc["_id"])
    del doc["_id"]
    return doc


def create_leave(data: dict) -> dict:
    db = get_db()
    result = db.leave_requests.insert_one(data)
    data["id"] = str(result.inserted_id)
    return data


def get_leave_by_id(leave_id: str) -> dict:
    db = get_db()
    try:
        doc = db.leave_requests.find_one({"_id": ObjectId(leave_id)})
    except Exception:
        return None
    return _to_dict(doc)


def get_leaves_by_employee(employee_id: str) -> list:
    db = get_db()
    return [_to_dict(doc) for doc in db.leave_requests.find({"employee_id": employee_id})]


def get_all_leaves() -> list:
    db = get_db()
    return [_to_dict(doc) for doc in db.leave_requests.find()]


def get_leaves_by_department(employee_ids: list) -> list:
    db = get_db()
    return [_to_dict(doc) for doc in db.leave_requests.find({"employee_id": {"$in": employee_ids}})]


def update_leave(leave_id: str, update_data: dict) -> dict:
    db = get_db()
    try:
        db.leave_requests.update_one({"_id": ObjectId(leave_id)}, {"$set": update_data})
    except Exception:
        return None
    return get_leave_by_id(leave_id)


def delete_leave(leave_id: str) -> bool:
    db = get_db()
    try:
        result = db.leave_requests.delete_one({"_id": ObjectId(leave_id)})
        return result.deleted_count > 0
    except Exception:
        return False


def check_overlap(employee_id: str, start_date: str, end_date: str) -> bool:
    db = get_db()
    overlap = db.leave_requests.find_one({
        "employee_id": employee_id,
        "status": {"$ne": "REJECTED"},
        "$or": [
            {"start_date": {"$lte": end_date}, "end_date": {"$gte": start_date}}
        ]
    })
    return overlap is not None
