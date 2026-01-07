from datetime import datetime
from typing import Optional
from bson import ObjectId


class NotificationModel:
    def __init__(
        self,
        user_id: str,
        title: str,
        message: str,
        is_read: bool = False,
        _id: Optional[ObjectId] = None,
    ):
        self.id = _id
        self.user_id = user_id
        self.title = title
        self.message = message
        self.is_read = is_read
        self.created_at = datetime.utcnow()

    def to_dict(self):
        data = {
            "user_id": self.user_id,
            "title": self.title,
            "message": self.message,
            "is_read": self.is_read,
            "created_at": self.created_at,
        }
        if self.id:
            data["_id"] = self.id
        return data
