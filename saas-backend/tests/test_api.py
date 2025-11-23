import sys
import os
from fastapi.testclient import TestClient
from datetime import datetime, timedelta
import uuid

# Add the app directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.main import app
from app.dependencies import get_db
from app.models.base import Base
from app.models.room_type import RoomType
from app.models.room import Room
from app.models.hotel import Hotel
from app.models.tenant import Tenant
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Setup in-memory DB for testing
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

def setup_data():
    db = TestingSessionLocal()
    
    # Create Tenant
    tenant = Tenant(id=uuid.uuid4(), name="Test Tenant", schema_name="test", api_key="123")
    db.add(tenant)
    
    # Create Hotel
    hotel = Hotel(id=uuid.uuid4(), tenant_id=tenant.id, name="Test Hotel")
    db.add(hotel)
    
    # Create RoomType
    room_type = RoomType(id=uuid.uuid4(), hotel_id=hotel.id, name="Standard", base_price=100.0, capacity=2)
    db.add(room_type)
    
    # Create Room
    room = Room(id=uuid.uuid4(), hotel_id=hotel.id, room_type_id=room_type.id, number="101")
    db.add(room)
    
    db.commit()
    db.refresh(hotel)
    db.refresh(room_type)
    db.refresh(room)
    db.close()
    return hotel.id, room_type.id

def test_api_flow():
    print("Setting up test data...")
    hotel_id, room_type_id = setup_data()
    
    print("\nTesting GET /health...")
    response = client.get("/health")
    assert response.status_code == 200
    print("  [Pass] Health check")
    
    print("\nTesting GET /availability...")
    check_in = (datetime.now() + timedelta(days=1)).isoformat()
    check_out = (datetime.now() + timedelta(days=3)).isoformat()
    
    response = client.get(
        f"/api/v1/availability/?hotel_id={hotel_id}&room_type_id={room_type_id}&check_in={check_in}&check_out={check_out}"
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    print(f"  [Pass] Availability check (Found {len(data)} rooms)")
    
    print("\nTesting POST /pricing/quote...")
    quote_payload = {
        "hotel_id": str(hotel_id),
        "room_type_id": str(room_type_id),
        "check_in": check_in,
        "check_out": check_out
    }
    response = client.post("/api/v1/pricing/quote", json=quote_payload)
    assert response.status_code == 200
    price_data = response.json()
    assert price_data["total_price"] > 0
    print(f"  [Pass] Pricing quote (Total: {price_data['total_price']})")
    
    print("\nTesting POST /reservations...")
    res_payload = {
        "hotel_id": str(hotel_id),
        "room_type_id": str(room_type_id),
        "guest_name": "John Doe",
        "check_in": check_in,
        "check_out": check_out
    }
    response = client.post("/api/v1/reservations/", json=res_payload)
    if response.status_code != 201:
        print(f"Error: {response.json()}")
    assert response.status_code == 201
    res_data = response.json()
    assert res_data["status"] == "confirmed"
    print(f"  [Pass] Create reservation (ID: {res_data['id']})")

if __name__ == "__main__":
    try:
        test_api_flow()
        print("\nAll API tests passed!")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    finally:
        # Cleanup
        if os.path.exists("test.db"):
            os.remove("test.db")
