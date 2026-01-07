from app.database import db
from bson import ObjectId


def get_my_profile(user_id: str):
    user = db.users.find_one(
        {"_id": ObjectId(user_id)},
        {"hashed_password": 0}
    )

    if not user:
        return None

    user["_id"] = str(user["_id"])
    return user


def update_my_profile(user_id: str, data: dict):
    update_data = {k: v for k, v in data.items() if v is not None}

    if not update_data:
        return False

    result = db.users.update_one(
        {"_id": ObjectId(user_id)},
        {"$set": update_data}
    )

    return result.modified_count == 1
