from pydantic import BaseModel
from datetime import datetime


class PaymentCreate(BaseModel):
    amount: float
    reference_id: str | None = None


class PaymentResponse(BaseModel):
    id: str
    amount: float
    status: str
    reference_id: str | None
    created_at: datetime
