from bson import ObjectId
from app.database import get_db
from app.models.message_model import MessageModel


def _messages_collection():
    return get_db()["messages"]


# ======================================================
# SEND MESSAGE
# ======================================================
def send_message(sender_id: str, receiver_id: str, content: str):
    msg = MessageModel(
        sender_id=sender_id,
        receiver_id=receiver_id,
        content=content
    )
    result = _messages_collection().insert_one(msg.to_dict())
    return str(result.inserted_id)


# ======================================================
# GET MY MESSAGES
# ======================================================
def get_my_messages(user_id: str):
    messages = []
    for m in _messages_collection().find({
        "$or": [
            {"sender_id": user_id},
            {"receiver_id": user_id}
        ]
    }).sort("created_at", -1):
        m["_id"] = str(m["_id"])
        messages.append(m)
    return messages


# ======================================================
# MARK AS READ
# ======================================================
def mark_message_read(message_id: str, user_id: str):
    result = _messages_collection().update_one(
        {
            "_id": ObjectId(message_id),
            "receiver_id": user_id
        },
        {"$set": {"is_read": True}}
    )
    return result.modified_count == 1
