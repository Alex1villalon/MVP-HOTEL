from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import uuid

from app.dependencies import get_db
from app.schemas.availability import AvailabilityQuery, RoomResponse
from app.repositories.room_repo import RoomRepo
from app.repositories.reservation_repo import ReservationRepo
from services.core.availability_engine import AvailabilityEngine

router = APIRouter()

@router.get("/", response_model=List[RoomResponse])
def check_availability(
    hotel_id: uuid.UUID,
    room_type_id: uuid.UUID,
    check_in: str, # ISO format
    check_out: str, # ISO format
    db: Session = Depends(get_db)
):
    from datetime import datetime
    try:
        start_date = datetime.fromisoformat(check_in)
        end_date = datetime.fromisoformat(check_out)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid date format. Use ISO 8601.")

    room_repo = RoomRepo(db)
    reservation_repo = ReservationRepo(db)
    
    # We could use room_repo.get_available_rooms directly, but let's use the engine pattern
    # Fetch all rooms of type
    # This is a bit inefficient, in real world we would use the repo method optimized with SQL
    # But to demonstrate the engine usage:
    
    # For now, let's stick to the Repo method which is more performant for DBs
    available_rooms = room_repo.get_available_rooms(hotel_id, room_type_id, start_date, end_date)
    
    return available_rooms
