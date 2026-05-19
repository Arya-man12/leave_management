from bson import ObjectId
from app.database.session import get_db


def _to_dict(doc) -> dict:
    if doc is None:
        return None
    doc["id"] = str(doc["_id"])
    del doc["_id"]
    return doc


def create_user(user_data: dict) -> dict:
    db = get_db()
    result = db.users.insert_one(user_data)
    user_data["id"] = str(result.inserted_id)
    return user_data


def get_user_by_email(email: str) -> dict:
    db = get_db()
    doc = db.users.find_one({"email": email})
    return _to_dict(doc)


def get_user_by_id(user_id: str) -> dict:
    db = get_db()
    try:
        doc = db.users.find_one({"_id": ObjectId(user_id)})
    except Exception:
        return None
    return _to_dict(doc)


def get_all_users() -> list:
    db = get_db()
    return [_to_dict(doc) for doc in db.users.find()]


def update_user(user_id: str, update_data: dict) -> dict:
    db = get_db()
    try:
        db.users.update_one({"_id": ObjectId(user_id)}, {"$set": update_data})
    except Exception:
        return None
    return get_user_by_id(user_id)


def delete_user(user_id: str) -> bool:
    db = get_db()
    try:
        result = db.users.delete_one({"_id": ObjectId(user_id)})
        return result.deleted_count > 0
    except Exception:
        return False


def get_users_by_department(department_id: str) -> list:
    db = get_db()
    return [_to_dict(doc) for doc in db.users.find({"department_id": department_id})]
