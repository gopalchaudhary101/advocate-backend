from app.database import db

collection = db.users

def get_user_by_email(email: str):
    return collection.find_one({"email": email})
