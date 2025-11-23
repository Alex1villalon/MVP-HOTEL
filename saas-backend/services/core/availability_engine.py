from datetime import datetime
from typing import List
from app.models.room import Room
from app.models.reservation import Reservation

class AvailabilityEngine:
    @staticmethod
    def check_availability(
        rooms: List[Room], 
        reservations: List[Reservation], 
        check_in: datetime, 
        check_out: datetime
    ) -> List[Room]:
        """
        Pure logic to filter available rooms based on existing reservations.
        """
        booked_room_ids = set()
        for res in reservations:
            # Overlap check: (StartA < EndB) and (EndA > StartB)
            if res.check_in < check_out and res.check_out > check_in:
                booked_room_ids.add(res.room_id)
        
        available_rooms = [
            room for room in rooms 
            if room.id not in booked_room_ids
        ]
        return available_rooms
