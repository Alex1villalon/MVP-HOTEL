import sys
import os
from datetime import datetime, timedelta

# Add the app directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from services.core.availability_engine import AvailabilityEngine
from services.core.pricing_engine import PricingEngine
from app.models.room import Room
from app.models.reservation import Reservation
from app.models.room_type import RoomType
from app.models.pricing_rule import PricingRule, AdjustmentType

def test_availability_engine():
    print("Testing AvailabilityEngine...")
    room1 = Room(id="r1", number="101")
    room2 = Room(id="r2", number="102")
    rooms = [room1, room2]

    # Reservation for room1: 2023-01-01 to 2023-01-05
    res1 = Reservation(
        id="res1", 
        room_id="r1", 
        check_in=datetime(2023, 1, 1), 
        check_out=datetime(2023, 1, 5)
    )
    reservations = [res1]

    # Check 1: Overlapping dates (2023-01-02 to 2023-01-04) -> Should only return room2
    available = AvailabilityEngine.check_availability(
        rooms, reservations, datetime(2023, 1, 2), datetime(2023, 1, 4)
    )
    assert len(available) == 1
    assert available[0].id == "r2"
    print("  [Pass] Overlapping check")

    # Check 2: Non-overlapping dates (2023-01-06 to 2023-01-10) -> Should return both
    available = AvailabilityEngine.check_availability(
        rooms, reservations, datetime(2023, 1, 6), datetime(2023, 1, 10)
    )
    assert len(available) == 2
    print("  [Pass] Non-overlapping check")

def test_pricing_engine():
    print("\nTesting PricingEngine...")
    room_type = RoomType(base_price=100.0)
    
    # Rule: +50% on weekends (just a mock rule for specific dates)
    rule = PricingRule(
        start_date=datetime(2023, 1, 1),
        end_date=datetime(2023, 1, 2),
        adjustment_type=AdjustmentType.PERCENTAGE,
        adjustment_value=50.0
    )
    
    # Check 1: 2 nights. 1st night matches rule (150), 2nd night base (100) -> Total 250
    price = PricingEngine.calculate_price(
        room_type, 
        datetime(2023, 1, 1), 
        datetime(2023, 1, 3), 
        [rule]
    )
    
    assert price == 250.0
    print(f"  [Pass] Pricing calculation (Expected 250.0, Got {price})")

if __name__ == "__main__":
    try:
        test_availability_engine()
        test_pricing_engine()
        print("\nAll Core Engine tests passed!")
    except AssertionError as e:
        print(f"\nTest Failed: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        sys.exit(1)
