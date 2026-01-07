from fastapi import HTTPException, status
from app.database import get_db
from app.utils.security import verify_password
from app.utils.jwt import create_access_token


# ======================================================
# INTERNAL HELPER
# ======================================================
def _users_collection():
    db = get_db()
    return db["users"]


# ======================================================
# LOGIN USER
# ======================================================
def login_user(email: str, password: str):
    users = _users_collection()

    user = users.find_one({"email": email})
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    if not verify_password(password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    token = create_access_token(
        data={
            "sub": user["email"],
            "role": user["role"]
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }
