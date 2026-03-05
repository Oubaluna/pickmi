from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.middleware.auth import get_current_user_id
from app.models.salon import Salon
from app.models.schedule import WeeklySchedule
from app.models.stylist import Stylist
from app.models.user import User
from app.schemas.schedule import (
    WeeklyScheduleBulkUpdate,
    WeeklyScheduleResponse,
)

router = APIRouter()


def _parse_time(t: str | None):
    if t is None:
        return None
    from datetime import time

    parts = t.split(":")
    return time(int(parts[0]), int(parts[1]))


async def _get_salon_for_user(db: AsyncSession, supabase_uid: str) -> Salon:
    result = await db.execute(
        select(User).where(User.supabase_uid == supabase_uid)
    )
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")
    result = await db.execute(select(Salon).where(Salon.user_id == user.id))
    salon = result.scalar_one_or_none()
    if not salon:
        raise HTTPException(status_code=404, detail="Salon non trouvé")
    return salon


@router.get("/{stylist_id}", response_model=list[WeeklyScheduleResponse])
async def get_stylist_schedules(
    stylist_id: UUID,
    user_id: str = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    salon = await _get_salon_for_user(db, user_id)

    # Verify stylist belongs to salon
    result = await db.execute(
        select(Stylist).where(
            Stylist.id == stylist_id, Stylist.salon_id == salon.id
        )
    )
    if not result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail="Coiffeur non trouvé")

    result = await db.execute(
        select(WeeklySchedule)
        .where(WeeklySchedule.stylist_id == stylist_id)
        .order_by(WeeklySchedule.day_of_week)
    )
    return result.scalars().all()


@router.put("/{stylist_id}", response_model=list[WeeklyScheduleResponse])
async def update_stylist_schedules(
    stylist_id: UUID,
    data: WeeklyScheduleBulkUpdate,
    user_id: str = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    salon = await _get_salon_for_user(db, user_id)

    result = await db.execute(
        select(Stylist).where(
            Stylist.id == stylist_id, Stylist.salon_id == salon.id
        )
    )
    if not result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail="Coiffeur non trouvé")

    # Delete existing
    existing = await db.execute(
        select(WeeklySchedule).where(WeeklySchedule.stylist_id == stylist_id)
    )
    for schedule in existing.scalars().all():
        await db.delete(schedule)

    await db.flush()

    # Create new
    new_schedules = []
    for item in data.schedules:
        schedule = WeeklySchedule(
            stylist_id=stylist_id,
            day_of_week=item.day_of_week,
            is_working=item.is_working,
            start_time=_parse_time(item.start_time),
            end_time=_parse_time(item.end_time),
            break_start=_parse_time(item.break_start),
            break_end=_parse_time(item.break_end),
        )
        db.add(schedule)
        new_schedules.append(schedule)

    await db.flush()
    for s in new_schedules:
        await db.refresh(s)

    return new_schedules
