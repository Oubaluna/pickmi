from sqlalchemy import Column, ForeignKey, Table
from sqlalchemy.dialects.postgresql import UUID

from app.models.base import Base

stylist_services = Table(
    "stylist_services",
    Base.metadata,
    Column(
        "stylist_id",
        UUID(as_uuid=True),
        ForeignKey("stylists.id", ondelete="CASCADE"),
        primary_key=True,
    ),
    Column(
        "service_id",
        UUID(as_uuid=True),
        ForeignKey("services.id", ondelete="CASCADE"),
        primary_key=True,
    ),
)
