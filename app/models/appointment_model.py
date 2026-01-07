from datetime import datetime
from typing import Optional


class AppointmentModel:
    def __init__(
        self,
        client_id: str,
        lawyer_id: str,
        appointment_time: datetime,
        status: str = "PENDING"
    ):
        self.client_id = client_id
        self.lawyer_id = lawyer_id
        self.appointment_time = appointment_time
        self.status = status
        self.created_at = datetime.utcnow()

    def to_dict(self):
        return {
            "client_id": self.client_id,
            "lawyer_id": self.lawyer_id,
            "appointment_time": self.appointment_time,
            "status": self.status,
            "created_at": self.created_at
        }
