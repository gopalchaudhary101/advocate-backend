from datetime import datetime
from typing import Optional
from bson import ObjectId


class ProfileModel:
    def __init__(
        self,
        user_id: str,
        full_name: Optional[str] = None,
        phone: Optional[str] = None,
        address: Optional[str] = None,
        _id: Optional[ObjectId] = None,
    ):
        self.id = _id
        self.user_id = user_id
        self.full_name = full_name
        self.phone = phone
        self.address = address
        self.updated_at = datetime.utcnow()

    def to_dict(self):
        data = {
            "user_id": self.user_id,
            "full_name": self.full_name,
            "phone": self.phone,
            "address": self.address,
            "updated_at": self.updated_at,
        }
        if self.id:
            data["_id"] = self.id
        return data
