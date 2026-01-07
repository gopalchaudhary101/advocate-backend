from app.models.payment_model import PaymentModel
from app.repositories.payment_repository import PaymentRepository


def create_payment(user_id: str, amount: float, reference_id: str | None = None):
    payment = PaymentModel(
        user_id=user_id,
        amount=amount,
        reference_id=reference_id
    )
    return PaymentRepository.create(payment)


def get_my_payments(user_id: str):
    return PaymentRepository.get_by_user(user_id)


def update_payment_status(payment_id: str, status: str):
    success = PaymentRepository.update_status(payment_id, status)
    if not success:
        raise ValueError("Payment not found")
