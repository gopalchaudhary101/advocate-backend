from fastapi import APIRouter, Depends, HTTPException
from app.utils.jwt import get_current_user
from app.schemas.case_schema import CaseCreate, CaseResponse
from app.services.case_service import (
    create_case,
    get_my_cases,
    get_case_by_id
)

router = APIRouter(prefix="/cases", tags=["Cases"])


@router.post("/", response_model=dict)
def create_new_case(
    data: CaseCreate,
    current_user: dict = Depends(get_current_user)
):
    case_id = create_case(data.dict())
    return {"id": case_id}


@router.get("/", response_model=list[CaseResponse])
def my_cases(current_user: dict = Depends(get_current_user)):
    cases = get_my_cases(current_user["_id"])
    return [
        CaseResponse(
            id=c["_id"],
            title=c["title"],
            description=c["description"],
            client_id=c["client_id"],
            lawyer_id=c["lawyer_id"],
            status=c["status"],
            created_at=c["created_at"]
        )
        for c in cases
    ]


@router.get("/{case_id}", response_model=CaseResponse)
def case_detail(
    case_id: str,
    current_user: dict = Depends(get_current_user)
):
    case = get_case_by_id(case_id)

    if not case:
        raise HTTPException(status_code=404, detail="Case not found")

    return CaseResponse(
        id=case["_id"],
        title=case["title"],
        description=case["description"],
        client_id=case["client_id"],
        lawyer_id=case["lawyer_id"],
        status=case["status"],
        created_at=case["created_at"]
    )
