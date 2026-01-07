from bson import ObjectId
from app.database import db


class NotificationRepository:
    COLLECTION = None

    @staticmethod
    def get_collection():
        if NotificationRepository.COLLECTION is None:
            NotificationRepository.COLLECTION = db["notifications"]
        return NotificationRepository.COLLECTION

    @staticmethod
    def create(data: dict) -> str:
        result = NotificationRepository.get_collection().insert_one(data)
        return str(result.inserted_id)

    @staticmethod
    def get_by_user(user_id: str):
        notifications = NotificationRepository.get_collection().find(
            {"user_id": user_id}
        ).sort("created_at", -1)

        result = []
        for n in notifications:
            n["_id"] = str(n["_id"])
            result.append(n)
        return result

    @staticmethod
    def mark_as_read(notification_id: str, user_id: str) -> bool:
        result = NotificationRepository.get_collection().update_one(
            {
                "_id": ObjectId(notification_id),
                "user_id": user_id
            },
            {"$set": {"is_read": True}}
        )
        return result.modified_count == 1
