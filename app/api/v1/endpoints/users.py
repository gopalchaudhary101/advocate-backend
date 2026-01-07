from fastapi import APIRouter, Depends
from app.schemas.user_schema import UserCreate, UserResponse
from app.services.user_service import register_user, list_users
from app.utils.jwt import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])


# ======================================================
# CREATE USER
# ======================================================
@router.post("/", response_model=dict)
def create_user(user: UserCreate):
    user_id = register_user(
        email=user.email,
        password=user.password,
        role=user.role
    )
    return {"id": user_id}


# ======================================================
# LIST USERS (AUTH REQUIRED)
# ======================================================
@router.get("/", response_model=list[UserResponse])
def get_users(current_user: dict = Depends(get_current_user)):
    users = list_users()

    return [
        UserResponse(
            id=user["_id"],
            email=user["email"],
            role=user["role"],
            is_active=user["is_active"],
            created_at=user["created_at"]
        )
        for user in users
    ]
@router.get("/me", response_model=UserResponse)
def get_me(current_user: dict = Depends(get_current_user)):
    return UserResponse(
        id=current_user["_id"],
        email=current_user["email"],
        role=current_user["role"],
        is_active=current_user["is_active"],
        created_at=current_user["created_at"]
    )
