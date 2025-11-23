from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import uuid

class BaseSchema(BaseModel):
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
