from datetime import datetime
from app.database import db
from app.services.notification_service import create_notification


def create_appointment(
    client_id: str,
    lawyer_id: str,
    date: str,
    time: str,
    reason: str
):
    appointment = {
        "client_id": client_id,
        "lawyer_id": lawyer_id,
        "date": date,
        "time": time,
        "reason": reason,
        "status": "booked",
        "created_at": datetime.utcnow()
    }

    result = db.appointments.insert_one(appointment)

    create_notification(
        user_id=lawyer_id,
        title="New Appointment",
        message="A client booked an appointment with you",
        notification_type="appointment"
    )

    return {
        "appointment_id": str(result.inserted_id),
        "message": "Appointment booked successfully"
    }


def get_my_appointments(user_id: str, role: str):
    if role == "client":
        query = {"client_id": user_id}
    elif role == "lawyer":
        query = {"lawyer_id": user_id}
    else:
        query = {}

    appointments = list(db.appointments.find(query, {"_id": 0}))
    return appointments


def update_appointment_status(
    appointment_id: str,
    status: str
):
    result = db.appointments.update_one(
        {"_id": appointment_id},
        {"$set": {"status": status}}
    )

    if result.matched_count == 0:
        return {"error": "Appointment not found"}

    return {"message": "Appointment status updated"}
