from enum import Enum
from fastapi import Depends, HTTPException, status
from app.utils.jwt import get_current_user


class UserRole(str, Enum):
    ADMIN = "admin"
    LAWYER = "lawyer"
    CLIENT = "client"


def require_roles(*allowed_roles: UserRole):
    """
    Usage:
    Depends(require_roles(UserRole.ADMIN))
    Depends(require_roles(UserRole.ADMIN, UserRole.LAWYER))
    """

    def role_checker(current_user: dict = Depends(get_current_user)):
        user_role = current_user.get("role")

        if user_role not in [role.value for role in allowed_roles]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You are not authorized to access this resource"
            )

        return current_user

    return role_checker
