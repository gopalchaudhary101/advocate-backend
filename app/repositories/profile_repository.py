from app.database import db
from app.models.profile_model import ProfileModel


class ProfileRepository:
    @staticmethod
    def get_by_user(user_id: str):
        profile = db.profiles.find_one({"user_id": user_id})
        if profile:
            profile["_id"] = str(profile["_id"])
        return profile

    @staticmethod
    def upsert(profile: ProfileModel):
        db.profiles.update_one(
            {"user_id": profile.user_id},
            {"$set": profile.to_dict()},
            upsert=True,
        )
