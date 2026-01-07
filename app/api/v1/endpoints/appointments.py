from fastapi import APIRouter, Depends, HTTPException
from app.schemas.appointment_schema import AppointmentCreate
from app.services.appointment_service import (
    create_appointment,
    get_my_appointments,
    update_appointment_status
)
from app.utils.jwt import get_current_user

router = APIRouter(prefix="/appointments", tags=["Appointments"])


# ✅ BOOK APPOINTMENT (CLIENT ONLY)
@router.post("/")
def book_appointment(
    data: AppointmentCreate,
    current_user: dict = Depends(get_current_user)
):
    if current_user["role"] != "client":
        raise HTTPException(status_code=403, detail="Only clients can book appointments")

    appointment_id = create_appointment(
        client_id=current_user["id"],
        lawyer_id=data.lawyer_id,
        appointment_time=data.appointment_time
    )

    return {"appointment_id": appointment_id}


# ✅ VIEW OWN APPOINTMENTS (CLIENT / LAWYER)
@router.get("/me")
def my_appointments(current_user: dict = Depends(get_current_user)):
    return get_my_appointments(
        user_id=current_user["id"],
        role=current_user["role"]
    )


# ✅ UPDATE STATUS (LAWYER ONLY)
@router.patch("/{appointment_id}/status")
def change_status(
    appointment_id: str,
    status: str,
    current_user: dict = Depends(get_current_user)
):
    if current_user["role"] != "lawyer":
        raise HTTPException(status_code=403, detail="Only lawyers can update status")

    update_appointment_status(appointment_id, status)
    return {"message": "Status updated"}
