from fastapi import APIRouter, Depends, HTTPException
from app.schemas.notification_schema import NotificationResponse
from app.services.notification_service import (
    get_my_notifications,
    mark_notification_read
)
from app.utils.jwt import get_current_user

router = APIRouter(prefix="/notifications", tags=["Notifications"])


# ======================================================
# GET MY NOTIFICATIONS
# ======================================================
@router.get("/", response_model=list[NotificationResponse])
def my_notifications(current_user: dict = Depends(get_current_user)):
    notifications = get_my_notifications(current_user["id"])
    return [
        NotificationResponse(
            id=n["_id"],
            title=n["title"],
            message=n["message"],
            is_read=n["is_read"],
            created_at=n["created_at"]
        )
        for n in notifications
    ]


# ======================================================
# MARK AS READ
# ======================================================
@router.patch("/{notification_id}/read")
def read_notification(
    notification_id: str,
    current_user: dict = Depends(get_current_user)
):
    ok = mark_notification_read(notification_id, current_user["id"])
    if not ok:
        raise HTTPException(status_code=404, detail="Notification not found")
    return {"success": True}
