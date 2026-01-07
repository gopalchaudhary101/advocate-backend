from bson import ObjectId
from typing import Optional, List
from app.database import get_db
from app.models.user import UserModel


class UserRepository:

    @staticmethod
    def collection():
        db = get_db()
        return db["users"]

    @staticmethod
    def find_by_email(email: str) -> Optional[dict]:
        return UserRepository.collection().find_one({"email": email})

    @staticmethod
    def create(user: UserModel) -> str:
        result = UserRepository.collection().insert_one(user.to_dict())
        return str(result.inserted_id)

    @staticmethod
    def list_users() -> List[dict]:
        users = []
        cursor = UserRepository.collection().find({}, {"hashed_password": 0})
        for u in cursor:
            u["id"] = str(u["_id"])
            del u["_id"]
            users.append(u)
        return users
