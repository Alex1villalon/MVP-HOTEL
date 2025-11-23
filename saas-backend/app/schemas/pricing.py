from pydantic import BaseModel
from datetime import datetime
import uuid

class PricingQuoteRequest(BaseModel):
    hotel_id: uuid.UUID
    room_type_id: uuid.UUID
    check_in: datetime
    check_out: datetime

class PricingQuoteResponse(BaseModel):
    total_price: float
    currency: str = "USD"
    breakdown: dict = {}
