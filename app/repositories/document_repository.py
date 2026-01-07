from bson import ObjectId
from app.database import get_db
from app.models.document import DocumentModel


class DocumentRepository:

    @staticmethod
    def _collection():
        db = get_db()
        return db["documents"]

    @staticmethod
    def create(document: DocumentModel) -> str:
        result = DocumentRepository._collection().insert_one(
            document.to_dict()
        )
        return str(result.inserted_id)

    @staticmethod
    def get_by_case(case_id: str):
        docs = DocumentRepository._collection().find(
            {"case_id": case_id}
        )
        result = []
        for d in docs:
            d["_id"] = str(d["_id"])
            result.append(d)
        return result
