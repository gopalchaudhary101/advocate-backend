from fastapi import APIRouter, Depends
from app.schemas.payment_schema import PaymentCreate, PaymentResponse
from app.services.payment_service import (
    create_payment,
    get_my_payments,
    update_payment_status,
)
from app.utils.jwt import get_current_user
from app.utils.dependencies import require_roles
from app.utils.roles import UserRole

router = APIRouter(prefix="/payments", tags=["Payments"])


# ======================================================
# CREATE PAYMENT
# ======================================================
@router.post("/", response_model=dict)
def create(
    data: PaymentCreate,
    current_user=Depends(get_current_user)
):
    payment_id = create_payment(
        user_id=current_user["id"],
        amount=data.amount,
        reference_id=data.reference_id
    )
    return {"id": payment_id}


# ======================================================
# MY PAYMENTS
# ======================================================
@router.get("/", response_model=list[PaymentResponse])
def my_payments(current_user=Depends(get_current_user)):
    payments = get_my_payments(current_user["id"])

    return [
        PaymentResponse(
            id=p["_id"],
            amount=p["amount"],
            status=p["status"],
            reference_id=p.get("reference_id"),
            created_at=p["created_at"]
        )
        for p in payments
    ]


# ======================================================
# ADMIN: UPDATE STATUS
# ======================================================
@router.patch("/{payment_id}/status")
def update_status(
    payment_id: str,
    status: str,
    current_user=Depends(require_roles(UserRole.ADMIN))
):
    update_payment_status(payment_id, status)
    return {"message": "Payment status updated"}
