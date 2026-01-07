from datetime import datetime
from typing import Optional
from bson import ObjectId


class UserModel:
    def __init__(
        self,
        email: str,
        hashed_password: str,
        role: str,
        is_active: bool = True,
        _id: Optional[ObjectId] = None,
    ):
        self.id = _id
        self.email = email
        self.hashed_password = hashed_password
        self.role = role
        self.is_active = is_active
        self.created_at = datetime.utcnow()

    def to_dict(self):
        data = {
            "email": self.email,
            "hashed_password": self.hashed_password,
            "role": self.role,
            "is_active": self.is_active,
            "created_at": self.created_at,
        }
        if self.id:
            data["_id"] = self.id
        return data
