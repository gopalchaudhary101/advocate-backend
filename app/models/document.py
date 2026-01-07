from datetime import datetime
from typing import Optional
from bson import ObjectId


class DocumentModel:
    def __init__(
        self,
        filename: str,
        file_path: str,
        uploaded_by: str,
        case_id: Optional[str] = None,
        _id: Optional[ObjectId] = None,
    ):
        self.id = _id
        self.filename = filename
        self.file_path = file_path
        self.uploaded_by = uploaded_by
        self.case_id = case_id
        self.created_at = datetime.utcnow()

    def to_dict(self):
        data = {
            "filename": self.filename,
            "file_path": self.file_path,
            "uploaded_by": self.uploaded_by,
            "case_id": self.case_id,
            "created_at": self.created_at,
        }
        if self.id:
            data["_id"] = self.id
        return data
