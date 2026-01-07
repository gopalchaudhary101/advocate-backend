from datetime import datetime
from typing import Optional
from bson import ObjectId


class PaymentModel:
    def __init__(
        self,
        user_id: str,
        amount: float,
        status: str = "pending",
        reference_id: Optional[str] = None,
        _id: Optional[ObjectId] = None,
    ):
        self.id = _id
        self.user_id = user_id
        self.amount = amount
        self.status = status
        self.reference_id = reference_id
        self.created_at = datetime.utcnow()

    def to_dict(self):
        data = {
            "user_id": self.user_id,
            "amount": self.amount,
            "status": self.status,
            "reference_id": self.reference_id,
            "created_at": self.created_at,
        }
        if self.id:
            data["_id"] = self.id
        return data
