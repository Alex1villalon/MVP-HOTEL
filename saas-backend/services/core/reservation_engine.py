from datetime import datetime
from typing import Optional
from sqlalchemy.orm import Session
from app.models.reservation import Reservation, ReservationStatus
from app.repositories.reservation_repo import ReservationRepo
from app.repositories.room_repo import RoomRepo
from services.core.availability_engine import AvailabilityEngine
from services.core.pricing_engine import PricingEngine

class ReservationEngine:
    def __init__(self, session: Session):
        self.session = session
        self.reservation_repo = ReservationRepo(session)
        self.room_repo = RoomRepo(session)

    def create_reservation(
        self, 
        hotel_id: str, 
        room_type_id: str, 
        guest_name: str, 
        check_in: datetime, 
        check_out: datetime
    ) -> Reservation:
        # 1. Check availability
        available_rooms = self.room_repo.get_available_rooms(hotel_id, room_type_id, check_in, check_out)
        
        if not available_rooms:
            raise ValueError("No rooms available for the selected dates.")
        
        # Pick the first available room (simple allocation strategy)
        selected_room = available_rooms[0]
        
        # 2. Calculate Price (TODO: Fetch rules from repo)
        # rules = self.pricing_repo.get_rules(...)
        # total_price = PricingEngine.calculate_price(selected_room.room_type, check_in, check_out, rules)
        
        # Placeholder price calculation
        total_price = selected_room.room_type.base_price * (check_out - check_in).days

        # 3. Create Reservation
        reservation_data = {
            "hotel_id": hotel_id,
            "room_id": selected_room.id,
            "guest_name": guest_name,
            "check_in": check_in,
            "check_out": check_out,
            "status": ReservationStatus.CONFIRMED,
            "total_price": total_price
        }
        
        return self.reservation_repo.create(reservation_data)
