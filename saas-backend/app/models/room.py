import uuid
from sqlalchemy import String, ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
import enum
from .base import Base, TimestampMixin, UUIDMixin

class RoomStatus(str, enum.Enum):
    CLEAN = "clean"
    DIRTY = "dirty"
    MAINTENANCE = "maintenance"

class Room(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "rooms"

    hotel_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("hotels.id"), nullable=False)
    room_type_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("room_types.id"), nullable=False)
    number: Mapped[str] = mapped_column(String, nullable=False)
    status: Mapped[RoomStatus] = mapped_column(Enum(RoomStatus), default=RoomStatus.CLEAN, nullable=False)

    hotel = relationship("Hotel", back_populates="rooms")
    room_type = relationship("RoomType", back_populates="rooms")
