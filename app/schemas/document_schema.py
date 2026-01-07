from datetime import datetime
from pydantic import BaseModel


class DocumentCreate(BaseModel):
    case_id: str
    filename: str
    file_path: str


class DocumentResponse(BaseModel):
    id: str
    case_id: str
    uploaded_by: str
    filename: str
    file_path: str
    created_at: datetime
