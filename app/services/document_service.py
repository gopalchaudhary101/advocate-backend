from app.models.document import DocumentModel
from app.repositories.document_repository import DocumentRepository


def upload_document(
    filename: str,
    file_path: str,
    uploaded_by: str,
    case_id: str | None = None
):
    document = DocumentModel(
        filename=filename,
        file_path=file_path,
        uploaded_by=uploaded_by,
        case_id=case_id
    )
    return DocumentRepository.create(document)


def list_case_documents(case_id: str):
    return DocumentRepository.get_by_case(case_id)
