from fastapi import APIRouter, Depends, HTTPException
from app.utils.jwt import get_current_user
from app.schemas.profile_schema import ProfileResponse, ProfileUpdate
from app.services.profile_service import get_my_profile, update_my_profile

router = APIRouter(prefix="/profile", tags=["Profile"])


@router.get("/me", response_model=ProfileResponse)
def my_profile(current_user: dict = Depends(get_current_user)):
    profile = get_my_profile(current_user["_id"])

    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")

    return ProfileResponse(
        id=profile["_id"],
        email=profile["email"],
        role=profile["role"],
        is_active=profile["is_active"],
        created_at=profile["created_at"]
    )


@router.put("/me")
def update_profile(
    data: ProfileUpdate,
    current_user: dict = Depends(get_current_user)
):
    success = update_my_profile(current_user["_id"], data.dict())

    if not success:
        raise HTTPException(status_code=400, detail="No changes made")

    return {"message": "Profile updated successfully"}
