from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class CaseCreate(BaseModel):
    title: str
    description: str
    client_id: str
    lawyer_id: str


class CaseResponse(BaseModel):
    id: str
    title: str
    description: str
    client_id: str
    lawyer_id: str
    status: str
    created_at: datetime
