from app.database import db
from bson import ObjectId


class CaseRepository:

    @staticmethod
    def create(case_data: dict):
        result = db.cases.insert_one(case_data)
        return str(result.inserted_id)

    @staticmethod
    def find_by_user(user_id: str):
        cases = db.cases.find({
            "$or": [
                {"client_id": user_id},
                {"lawyer_id": user_id}
            ]
        })
        return list(cases)

    @staticmethod
    def find_by_id(case_id: str):
        return db.cases.find_one({"_id": ObjectId(case_id)})
