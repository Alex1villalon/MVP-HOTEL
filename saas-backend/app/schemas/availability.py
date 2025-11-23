from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional
import uuid
from .common import BaseSchema

class AvailabilityQuery(BaseModel):
    hotel_id: uuid.UUID
    room_type_id: uuid.UUID
    check_in: datetime
    check_out: datetime

class RoomResponse(BaseSchema):
    hotel_id: uuid.UUID
    room_type_id: uuid.UUID
    number: str
    status: str
