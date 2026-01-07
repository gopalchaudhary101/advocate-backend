from bson import ObjectId
from typing import List
from app.database import db
from app.models.message_model import MessageModel


class MessageRepository:
    @staticmethod
    def create(message: MessageModel) -> str:
        result = db.messages.insert_one(message.to_dict())
        return str(result.inserted_id)

    @staticmethod
    def get_conversation(user_id: str, other_user_id: str) -> List[dict]:
        messages = db.messages.find(
            {
                "$or": [
                    {"sender_id": user_id, "receiver_id": other_user_id},
                    {"sender_id": other_user_id, "receiver_id": user_id},
                ]
            }
        ).sort("created_at", 1)

        result = []
        for msg in messages:
            msg["_id"] = str(msg["_id"])
            result.append(msg)
        return result
