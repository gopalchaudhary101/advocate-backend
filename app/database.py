from pymongo import MongoClient
from app.config import settings

client: MongoClient | None = None
db = None


def connect_db():
    global client, db
    if db is None:
        client = MongoClient(settings.mongo_uri)
        db = client[settings.mongo_db_name]
        print("✓ MongoDB connected successfully")


def get_db():
    if db is None:
        raise RuntimeError("Database not initialized. Call connect_db() first.")
    return db
