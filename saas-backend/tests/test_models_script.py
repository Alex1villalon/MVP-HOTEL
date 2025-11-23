import sys
import os

# Add the app directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sqlalchemy import create_engine
from app.models.base import Base
from app.models.tenant import Tenant
from app.models.hotel import Hotel
from app.models.room_type import RoomType
from app.models.room import Room
from app.models.reservation import Reservation
from app.models.pricing_rule import PricingRule
from app.models.housekeeping import HousekeepingTask
from app.models.invoice import Invoice
from app.models.audit_log import AuditLog

def test_create_tables():
    engine = create_engine('sqlite:///:memory:')
    try:
        Base.metadata.create_all(engine)
        print("Tables created successfully!")
    except Exception as e:
        print(f"Error creating tables: {e}")
        sys.exit(1)

if __name__ == "__main__":
    test_create_tables()
