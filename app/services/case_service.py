from app.models.case_model import CaseModel
from app.repositories.case_repository import CaseRepository


def create_case(data):
    case = CaseModel(**data)
    return CaseRepository.create(case.to_dict())


def get_my_cases(user_id: str):
    cases = CaseRepository.find_by_user(user_id)

    for c in cases:
        c["_id"] = str(c["_id"])

    return cases


def get_case_by_id(case_id: str):
    case = CaseRepository.find_by_id(case_id)
    if case:
        case["_id"] = str(case["_id"])
    return case
