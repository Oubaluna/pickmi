import uuid
from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Stylist(Base):
    __tablename__ = "stylists"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    salon_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("salons.id", ondelete="CASCADE"), nullable=False
    )

    name: Mapped[str] = mapped_column(String, nullable=False)
    color: Mapped[str] = mapped_column(String(7), default="#3B82F6")
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)

    phone: Mapped[str | None] = mapped_column(String, nullable=True)
    specialties: Mapped[str | None] = mapped_column(Text, nullable=True)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    # Relationships
    salon: Mapped["Salon"] = relationship(back_populates="stylists")  # noqa: F821
    services: Mapped[list["Service"]] = relationship(  # noqa: F821
        secondary="stylist_services", back_populates="stylists"
    )
    schedules: Mapped[list["WeeklySchedule"]] = relationship(  # noqa: F821
        back_populates="stylist", cascade="all, delete-orphan"
    )
    schedule_overrides: Mapped[list["ScheduleOverride"]] = relationship(  # noqa: F821
        back_populates="stylist", cascade="all, delete-orphan"
    )
    appointments: Mapped[list["Appointment"]] = relationship(  # noqa: F821
        back_populates="stylist"
    )
