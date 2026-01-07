from fastapi import HTTPException
from app.database import get_db
from app.models.user import UserModel
from app.utils.security import hash_password


# ======================================================
# INTERNAL HELPER
# ======================================================
def _users_collection():
    db = get_db()
    return db["users"]


# ======================================================
# REGISTER USER
# ======================================================
def register_user(email: str, password: str, role: str):
    users = _users_collection()

    existing = users.find_one({"email": email})
    if existing:
        raise HTTPException(
            status_code=400,
            detail="User already exists"
        )

    user = UserModel(
        email=email,
        hashed_password=hash_password(password),
        role=role
    )

    result = users.insert_one(user.to_dict())
    return str(result.inserted_id)


# ======================================================
# LIST USERS
# ======================================================
def list_users():
    users = _users_collection()

    result = []
    for user in users.find({}, {"hashed_password": 0}):
        user["_id"] = str(user["_id"])
        result.append(user)

    return result
