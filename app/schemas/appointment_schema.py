from pydantic import BaseModel
from datetime import datetime


class AppointmentCreate(BaseModel):
    lawyer_id: str
    appointment_time: datetime


class AppointmentResponse(BaseModel):
    id: str
    client_id: str
    lawyer_id: str
    appointment_time: datetime
    status: str
