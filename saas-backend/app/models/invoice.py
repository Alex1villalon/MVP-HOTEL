import uuid
from sqlalchemy import String, ForeignKey, Enum, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
import enum
from .base import Base, TimestampMixin, UUIDMixin

class InvoiceStatus(str, enum.Enum):
    DRAFT = "draft"
    PAID = "paid"
    VOID = "void"

class Invoice(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "invoices"

    reservation_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("reservations.id"), nullable=False)
    amount: Mapped[float] = mapped_column(Float, nullable=False)
    status: Mapped[InvoiceStatus] = mapped_column(Enum(InvoiceStatus), default=InvoiceStatus.DRAFT, nullable=False)
    pdf_url: Mapped[str] = mapped_column(String, nullable=True)

    reservation = relationship("Reservation")
