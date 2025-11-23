from typing import List, Optional
from datetime import datetime
from sqlalchemy import select, and_, or_
from sqlalchemy.orm import Session
from app.models.reservation import Reservation, ReservationStatus
from .base_repo import BaseRepo

class ReservationRepo(BaseRepo[Reservation]):
    def __init__(self, session: Session):
        super().__init__(Reservation, session)

    def get_by_guest_email(self, email: str) -> List[Reservation]:
        # Assuming guest_email is part of guest_name or we add an email field later. 
        # For now, let's search by guest_name as a proxy or placeholder
        stmt = select(self.model).where(self.model.guest_name.ilike(f"%{email}%"))
        return self.session.execute(stmt).scalars().all()

    def find_conflicting_reservations(
        self, room_id: str, check_in: datetime, check_out: datetime, exclude_reservation_id: Optional[str] = None
    ) -> List[Reservation]:
        """
        Finds reservations that overlap with the given time range for a specific room.
        Overlap logic: (StartA < EndB) and (EndA > StartB)
        """
        stmt = select(self.model).where(
            and_(
                self.model.room_id == room_id,
                self.model.status.in_([ReservationStatus.CONFIRMED, ReservationStatus.CHECKED_IN]),
                self.model.check_in < check_out,
                self.model.check_out > check_in
            )
        )
        
        if exclude_reservation_id:
            stmt = stmt.where(self.model.id != exclude_reservation_id)
            
        return self.session.execute(stmt).scalars().all()
