from datetime import datetime
from typing import Optional
from bson import ObjectId


class MessageModel:
    def __init__(
        self,
        sender_id: str,
        receiver_id: str,
        content: str,
        is_read: bool = False,
        _id: Optional[ObjectId] = None,
    ):
        self.id = _id
        self.sender_id = sender_id
        self.receiver_id = receiver_id
        self.content = content
        self.is_read = is_read
        self.created_at = datetime.utcnow()

    def to_dict(self):
        data = {
            "sender_id": self.sender_id,
            "receiver_id": self.receiver_id,
            "content": self.content,
            "is_read": self.is_read,
            "created_at": self.created_at,
        }
        if self.id:
            data["_id"] = self.id
        return data
