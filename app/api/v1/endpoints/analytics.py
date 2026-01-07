from fastapi import APIRouter, Depends
from app.services.analytics_service import get_platform_stats
from app.utils.dependencies import require_roles
from app.utils.roles import UserRole

router = APIRouter(prefix="/analytics", tags=["Analytics"])


# ======================================================
# PLATFORM ANALYTICS (ADMIN ONLY)
# ======================================================
@router.get("/stats")
def platform_analytics(
    current_user=Depends(require_roles(UserRole.ADMIN))
):
    return get_platform_stats()
