from typing import List
from datetime import datetime
from sqlalchemy import select, and_
from sqlalchemy.orm import Session
from app.models.room import Room, RoomStatus
from app.models.reservation import Reservation, ReservationStatus
from .base_repo import BaseRepo

class RoomRepo(BaseRepo[Room]):
    def __init__(self, session: Session):
        super().__init__(Room, session)

    def get_available_rooms(self, hotel_id: str, room_type_id: str, start_date: datetime, end_date: datetime) -> List[Room]:
        """
        Get rooms of a specific type that are not booked during the given period.
        """
        # Subquery to find booked room IDs
        booked_rooms_subquery = select(Reservation.room_id).where(
            and_(
                Reservation.status.in_([ReservationStatus.CONFIRMED, ReservationStatus.CHECKED_IN]),
                Reservation.check_in < end_date,
                Reservation.check_out > start_date
            )
        )

        # Select rooms that are CLEAN and NOT in the booked subquery
        stmt = select(self.model).where(
            and_(
                self.model.hotel_id == hotel_id,
                self.model.room_type_id == room_type_id,
                self.model.status == RoomStatus.CLEAN,
                self.model.id.not_in(booked_rooms_subquery)
            )
        )
        
        return self.session.execute(stmt).scalars().all()
