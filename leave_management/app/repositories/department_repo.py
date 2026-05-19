from bson import ObjectId
from app.database.session import get_db


def _to_dict(doc) -> dict:
    if doc is None:
        return None
    doc["id"] = str(doc["_id"])
    del doc["_id"]
    return doc


def create_department(data: dict) -> dict:
    db = get_db()
    result = db.departments.insert_one(data)
    data["id"] = str(result.inserted_id)
    return data


def get_department_by_id(dept_id: str) -> dict:
    db = get_db()
    try:
        doc = db.departments.find_one({"_id": ObjectId(dept_id)})
    except Exception:
        return None
    return _to_dict(doc)


def get_all_departments() -> list:
    db = get_db()
    return [_to_dict(doc) for doc in db.departments.find()]


def update_department(dept_id: str, update_data: dict) -> dict:
    db = get_db()
    try:
        db.departments.update_one({"_id": ObjectId(dept_id)}, {"$set": update_data})
    except Exception:
        return None
    return get_department_by_id(dept_id)


def delete_department(dept_id: str) -> bool:
    db = get_db()
    try:
        result = db.departments.delete_one({"_id": ObjectId(dept_id)})
        return result.deleted_count > 0
    except Exception:
        return False


def get_department_by_manager(manager_id: str) -> dict:
    db = get_db()
    doc = db.departments.find_one({"manager_id": manager_id})
    return _to_dict(doc)
