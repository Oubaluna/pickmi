from datetime import date, time
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class WeeklyScheduleItem(BaseModel):
    day_of_week: int  # 0=lundi, 6=dimanche
    is_working: bool
    start_time: str | None = None  # "09:00"
    end_time: str | None = None  # "19:00"
    break_start: str | None = None  # "12:00"
    break_end: str | None = None  # "14:00"


class WeeklyScheduleResponse(BaseModel):
    id: UUID
    stylist_id: UUID
    day_of_week: int
    is_working: bool
    start_time: time | None
    end_time: time | None
    break_start: time | None
    break_end: time | None

    model_config = ConfigDict(from_attributes=True)


class WeeklyScheduleBulkUpdate(BaseModel):
    schedules: list[WeeklyScheduleItem]


class ScheduleOverrideCreate(BaseModel):
    date: date
    override_type: str  # "off", "custom", "holiday"
    start_time: str | None = None
    end_time: str | None = None
    reason: str | None = None


class ScheduleOverrideResponse(BaseModel):
    id: UUID
    stylist_id: UUID
    date: date
    override_type: str
    start_time: time | None
    end_time: time | None
    reason: str | None

    model_config = ConfigDict(from_attributes=True)
