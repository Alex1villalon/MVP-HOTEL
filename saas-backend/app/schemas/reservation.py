from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional
import uuid
from app.models.reservation import ReservationStatus
from .common import BaseSchema

class ReservationCreate(BaseModel):
    hotel_id: uuid.UUID
    room_type_id: uuid.UUID
    guest_name: str
    check_in: datetime
    check_out: datetime

class ReservationResponse(BaseSchema):
    hotel_id: uuid.UUID
    room_id: Optional[uuid.UUID]
    guest_name: str
    check_in: datetime
    check_out: datetime
    status: ReservationStatus
    total_price: float
