from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class StylistCreate(BaseModel):
    name: str
    color: str = "#3B82F6"
    phone: str | None = None
    specialties: str | None = None


class StylistUpdate(BaseModel):
    name: str | None = None
    color: str | None = None
    phone: str | None = None
    specialties: str | None = None
    is_active: bool | None = None
    sort_order: int | None = None


class StylistResponse(BaseModel):
    id: UUID
    salon_id: UUID
    name: str
    color: str
    is_active: bool
    sort_order: int
    phone: str | None
    specialties: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
