from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class ServiceCreate(BaseModel):
    name: str
    category: str = "coupe"
    duration_minutes: int
    processing_minutes: int = 0
    price: Decimal
    price_max: Decimal | None = None


class ServiceUpdate(BaseModel):
    name: str | None = None
    category: str | None = None
    duration_minutes: int | None = None
    processing_minutes: int | None = None
    price: Decimal | None = None
    price_max: Decimal | None = None
    is_active: bool | None = None
    sort_order: int | None = None


class ServiceResponse(BaseModel):
    id: UUID
    salon_id: UUID
    name: str
    category: str
    duration_minutes: int
    processing_minutes: int
    price: Decimal
    price_max: Decimal | None
    is_active: bool
    sort_order: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
