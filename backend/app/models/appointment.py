import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    DateTime,
    ForeignKey,
    Numeric,
    String,
    Text,
    func,
    text,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Appointment(Base):
    """RDV avec contrainte d'exclusion PostgreSQL anti-double-booking.

    La contrainte EXCLUDE est ajoutée via migration Alembic (raw SQL)
    car SQLAlchemy ne génère pas automatiquement les ExcludeConstraint.
    """

    __tablename__ = "appointments"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    salon_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("salons.id"), nullable=False
    )
    stylist_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("stylists.id"), nullable=False
    )

    # Client
    client_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("clients.id"), nullable=True
    )
    client_name: Mapped[str] = mapped_column(String, nullable=False)
    client_phone: Mapped[str] = mapped_column(String, nullable=False)

    # Service
    service_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("services.id"), nullable=False
    )
    service_name: Mapped[str] = mapped_column(String, nullable=False)

    # Créneau
    start_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )
    end_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )
    # time_range tstzrange est ajouté via migration raw SQL (GENERATED ALWAYS)

    # Statut
    status: Mapped[str] = mapped_column(String, default="confirmed", index=True)

    # Source
    booked_by: Mapped[str] = mapped_column(String, default="ai")
    call_log_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("call_logs.id"), nullable=True
    )

    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    price: Mapped[Decimal] = mapped_column(Numeric(8, 2), nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    # Relationships
    salon: Mapped["Salon"] = relationship(back_populates="appointments")  # noqa: F821
    stylist: Mapped["Stylist"] = relationship(  # noqa: F821
        back_populates="appointments"
    )
    service: Mapped["Service"] = relationship()  # noqa: F821
    client: Mapped["Client | None"] = relationship()  # noqa: F821
    call_log: Mapped["CallLog | None"] = relationship()  # noqa: F821
