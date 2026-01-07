from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


class ProfileResponse(BaseModel):
    id: str
    email: EmailStr
    role: str
    is_active: bool
    created_at: datetime


class ProfileUpdate(BaseModel):
    email: Optional[EmailStr] = None
    is_active: Optional[bool] = None
