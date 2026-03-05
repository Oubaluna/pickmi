import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, Numeric, String, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Service(Base):
    __tablename__ = "services"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    salon_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("salons.id", ondelete="CASCADE"), nullable=False
    )

    name: Mapped[str] = mapped_column(String, nullable=False)
    category: Mapped[str] = mapped_column(String, default="coupe")

    duration_minutes: Mapped[int] = mapped_column(Integer, nullable=False)
    processing_minutes: Mapped[int] = mapped_column(Integer, default=0)

    price: Mapped[Decimal] = mapped_column(Numeric(8, 2), nullable=False)
    price_max: Mapped[Decimal | None] = mapped_column(Numeric(8, 2), nullable=True)

    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    # Relationships
    salon: Mapped["Salon"] = relationship(back_populates="services")  # noqa: F821
    stylists: Mapped[list["Stylist"]] = relationship(  # noqa: F821
        secondary="stylist_services", back_populates="services"
    )
