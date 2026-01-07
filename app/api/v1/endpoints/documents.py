from fastapi import APIRouter, Depends
from app.services.document_service import (
    upload_document,
    list_case_documents
)
from app.utils.jwt import get_current_user

router = APIRouter(prefix="/documents", tags=["Documents"])


@router.post("/")
def upload(
    filename: str,
    file_path: str,
    case_id: str | None = None,
    current_user: dict = Depends(get_current_user)
):
    doc_id = upload_document(
        filename=filename,
        file_path=file_path,
        uploaded_by=current_user["email"],
        case_id=case_id
    )
    return {"id": doc_id}


@router.get("/case/{case_id}")
def get_case_documents(
    case_id: str,
    current_user: dict = Depends(get_current_user)
):
    return list_case_documents(case_id)
