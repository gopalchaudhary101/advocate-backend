from datetime import datetime
from typing import Optional
from bson import ObjectId


class CaseModel:
    def __init__(
        self,
        title: str,
        description: str,
        client_id: str,
        lawyer_id: str,
        status: str = "open",
        _id: Optional[ObjectId] = None,
    ):
        self.id = _id
        self.title = title
        self.description = description
        self.client_id = client_id
        self.lawyer_id = lawyer_id
        self.status = status
        self.created_at = datetime.utcnow()

    def to_dict(self):
        data = {
            "title": self.title,
            "description": self.description,
            "client_id": self.client_id,
            "lawyer_id": self.lawyer_id,
            "status": self.status,
            "created_at": self.created_at,
        }
        if self.id:
            data["_id"] = self.id
        return data
