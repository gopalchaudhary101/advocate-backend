from bson import ObjectId
from app.database import get_db
from app.models.notification_model import NotificationModel


def _notifications():
    return get_db()["notifications"]


# ======================================================
# CREATE NOTIFICATION (internal use)
# ======================================================
def create_notification(user_id: str, title: str, message: str):
    notification = NotificationModel(
        user_id=user_id,
        title=title,
        message=message
    )
    result = _notifications().insert_one(notification.to_dict())
    return str(result.inserted_id)


# ======================================================
# GET MY NOTIFICATIONS
# ======================================================
def get_my_notifications(user_id: str):
    data = []
    for n in _notifications().find(
        {"user_id": user_id}
    ).sort("created_at", -1):
        n["_id"] = str(n["_id"])
        data.append(n)
    return data


# ======================================================
# MARK AS READ
# ======================================================
def mark_notification_read(notification_id: str, user_id: str):
    result = _notifications().update_one(
        {
            "_id": ObjectId(notification_id),
            "user_id": user_id
        },
        {"$set": {"is_read": True}}
    )
    return result.modified_count == 1
