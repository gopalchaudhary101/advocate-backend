from fastapi import APIRouter, Depends, HTTPException
from app.services.admin_service import get_all_users, set_user_status
from app.schemas.admin_schema import UserStatusUpdate
from app.utils.dependencies import require_roles
from app.utils.roles import UserRole

router = APIRouter(prefix="/admin", tags=["Admin"])


# ======================================================
# GET ALL USERS (ADMIN ONLY)
# ======================================================
@router.get("/users")
def list_users_admin(
    current_user=Depends(require_roles(UserRole.ADMIN))
):
    return get_all_users()


# ======================================================
# ACTIVATE / DEACTIVATE USER
# ======================================================
@router.put("/users/{user_id}")
def update_user_status(
    user_id: str,
    data: UserStatusUpdate,
    current_user=Depends(require_roles(UserRole.ADMIN))
):
    updated = set_user_status(user_id, data.is_active)

    if not updated:
        raise HTTPException(status_code=400, detail="Update failed")

    return {"message": "User status updated"}
