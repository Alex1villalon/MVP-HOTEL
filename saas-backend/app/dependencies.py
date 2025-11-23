from typing import Generator
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from services.core.reservation_engine import ReservationEngine

# Database Configuration (SQLite for MVP, should be Env Var)
SQLALCHEMY_DATABASE_URL = "sqlite:///./hotel_saas.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_reservation_engine(db: Session = next(get_db())) -> ReservationEngine:
    return ReservationEngine(db)
