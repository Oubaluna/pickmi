import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, Numeric, String, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Salon(Base):
    __tablename__ = "salons"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id"), unique=True, nullable=False
    )

    name: Mapped[str] = mapped_column(String, nullable=False)
    address: Mapped[str | None] = mapped_column(String, nullable=True)
    city: Mapped[str | None] = mapped_column(String, nullable=True)
    postal_code: Mapped[str | None] = mapped_column(String(5), nullable=True)

    phone: Mapped[str | None] = mapped_column(String, nullable=True)
    ai_phone: Mapped[str | None] = mapped_column(String, nullable=True)
    email: Mapped[str | None] = mapped_column(String, nullable=True)

    # Retell AI
    retell_agent_id: Mapped[str | None] = mapped_column(String, nullable=True)
    retell_phone_number_id: Mapped[str | None] = mapped_column(String, nullable=True)

    # Personnalisation IA
    ai_name: Mapped[str] = mapped_column(String, default="Sophie")
    ai_voice_id: Mapped[str | None] = mapped_column(String, nullable=True)
    greeting_style: Mapped[str] = mapped_column(String, default="formal")

    # Politique
    cancellation_hours: Mapped[int] = mapped_column(Integer, default=24)
    buffer_minutes: Mapped[int] = mapped_column(Integer, default=5)
    accept_walkins: Mapped[bool] = mapped_column(Boolean, default=True)

    # Transfert humain
    handoff_phone: Mapped[str | None] = mapped_column(String, nullable=True)
    handoff_enabled: Mapped[bool] = mapped_column(Boolean, default=True)

    # Abonnement
    trial_ends_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    subscription_status: Mapped[str] = mapped_column(String, default="trial")

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    # Relationships
    user: Mapped["User"] = relationship(back_populates="salon")  # noqa: F821
    stylists: Mapped[list["Stylist"]] = relationship(  # noqa: F821
        back_populates="salon", cascade="all, delete-orphan"
    )
    services: Mapped[list["Service"]] = relationship(  # noqa: F821
        back_populates="salon", cascade="all, delete-orphan"
    )
    appointments: Mapped[list["Appointment"]] = relationship(  # noqa: F821
        back_populates="salon", cascade="all, delete-orphan"
    )
    clients: Mapped[list["Client"]] = relationship(  # noqa: F821
        back_populates="salon", cascade="all, delete-orphan"
    )
    call_logs: Mapped[list["CallLog"]] = relationship(  # noqa: F821
        back_populates="salon", cascade="all, delete-orphan"
    )
