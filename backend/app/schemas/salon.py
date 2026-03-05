from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class SalonCreate(BaseModel):
    name: str
    address: str | None = None
    city: str | None = None
    postal_code: str | None = None
    phone: str | None = None
    email: str | None = None


class SalonUpdate(BaseModel):
    name: str | None = None
    address: str | None = None
    city: str | None = None
    postal_code: str | None = None
    phone: str | None = None
    email: str | None = None
    ai_name: str | None = None
    greeting_style: str | None = None
    cancellation_hours: int | None = None
    buffer_minutes: int | None = None
    accept_walkins: bool | None = None
    handoff_phone: str | None = None
    handoff_enabled: bool | None = None


class SalonResponse(BaseModel):
    id: UUID
    user_id: UUID
    name: str
    address: str | None
    city: str | None
    postal_code: str | None
    phone: str | None
    ai_phone: str | None
    email: str | None
    ai_name: str
    greeting_style: str
    cancellation_hours: int
    buffer_minutes: int
    accept_walkins: bool
    handoff_phone: str | None
    handoff_enabled: bool
    subscription_status: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
