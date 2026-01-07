from app.database import get_db


def get_platform_stats():
    db = get_db()

    return {
        "users": db.users.count_documents({}),
        "active_users": db.users.count_documents({"is_active": True}),
        "cases": db.cases.count_documents({}),
        "appointments": db.appointments.count_documents({}),
        "documents": db.documents.count_documents({}),
        "payments": db.payments.count_documents({}),
        "messages": db.messages.count_documents({}),
        "notifications": db.notifications.count_documents({}),
    }
