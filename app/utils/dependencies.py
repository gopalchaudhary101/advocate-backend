from fastapi import Depends, HTTPException, status
from app.utils.jwt import get_current_user
from app.utils.roles import UserRole


def require_roles(*roles: UserRole):
    def checker(current_user: dict = Depends(get_current_user)):
        if current_user.get("role") not in [r.value for r in roles]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized"
            )
        return current_user
    return checker
