from app.database import get_db


def _users():
    return get_db()["users"]


# ======================================================
# GET ALL USERS (ADMIN)
# ======================================================
def get_all_users():
    users = []
    for user in _users().find({}, {"hashed_password": 0}):
        user["_id"] = str(user["_id"])
        users.append(user)
    return users


# ======================================================
# ACTIVATE / DEACTIVATE USER
# ======================================================
def set_user_status(user_id: str, is_active: bool):
    result = _users().update_one(
        {"_id": user_id},
        {"$set": {"is_active": is_active}}
    )
    return result.modified_count == 1
