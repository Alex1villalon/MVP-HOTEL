from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import uuid

from app.dependencies import get_db, get_reservation_engine
from app.schemas.reservation import ReservationCreate, ReservationResponse
from services.core.reservation_engine import ReservationEngine

router = APIRouter()

@router.post("/", response_model=ReservationResponse, status_code=201)
def create_reservation(
    reservation_in: ReservationCreate,
    engine: ReservationEngine = Depends(get_reservation_engine)
):
    try:
        reservation = engine.create_reservation(
            hotel_id=reservation_in.hotel_id,
            room_type_id=reservation_in.room_type_id,
            guest_name=reservation_in.guest_name,
            check_in=reservation_in.check_in,
            check_out=reservation_in.check_out
        )
        return reservation
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{reservation_id}", response_model=ReservationResponse)
def get_reservation(
    reservation_id: uuid.UUID,
    db: Session = Depends(get_db)
):
    from app.repositories.reservation_repo import ReservationRepo
    repo = ReservationRepo(db)
    reservation = repo.get(reservation_id)
    if not reservation:
        raise HTTPException(status_code=404, detail="Reservation not found")
    return reservation
