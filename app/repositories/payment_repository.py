from bson import ObjectId
from typing import List
from app.database import get_db
from app.models.payment_model import PaymentModel


class PaymentRepository:

    @staticmethod
    def _collection():
        db = get_db()
        return db["payments"]

    @staticmethod
    def create(payment: PaymentModel) -> str:
        result = PaymentRepository._collection().insert_one(
            payment.to_dict()
        )
        return str(result.inserted_id)

    @staticmethod
    def get_by_user(user_id: str) -> List[dict]:
        payments = PaymentRepository._collection().find(
            {"user_id": user_id}
        ).sort("created_at", -1)

        result = []
        for p in payments:
            p["_id"] = str(p["_id"])
            result.append(p)

        return result

    @staticmethod
    def update_status(payment_id: str, status: str) -> bool:
        result = PaymentRepository._collection().update_one(
            {"_id": ObjectId(payment_id)},
            {"$set": {"status": status}}
        )
        return result.modified_count == 1
