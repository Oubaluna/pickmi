from datetime import time

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.middleware.auth import get_current_db_user
from app.models.salon import Salon
from app.models.schedule import WeeklySchedule
from app.models.service import Service
from app.models.stylist import Stylist
from app.models.stylist_service import stylist_services
from app.models.user import User
from app.schemas.onboarding import (
    OnboardingStatusResponse,
    OnboardingStep1,
    OnboardingStep2,
    OnboardingStep3,
    OnboardingStep4,
)

router = APIRouter()

# Horaires par défaut français
DEFAULT_HOURS = [
    {"day_of_week": 0, "is_working": False},  # Lundi
    {
        "day_of_week": 1,
        "is_working": True,
        "start_time": "09:00",
        "end_time": "19:00",
        "break_start": "12:00",
        "break_end": "14:00",
    },  # Mardi
    {
        "day_of_week": 2,
        "is_working": True,
        "start_time": "09:00",
        "end_time": "19:00",
        "break_start": "12:00",
        "break_end": "14:00",
    },  # Mercredi
    {
        "day_of_week": 3,
        "is_working": True,
        "start_time": "09:00",
        "end_time": "19:00",
        "break_start": "12:00",
        "break_end": "14:00",
    },  # Jeudi
    {
        "day_of_week": 4,
        "is_working": True,
        "start_time": "09:00",
        "end_time": "19:00",
        "break_start": "12:00",
        "break_end": "14:00",
    },  # Vendredi
    {
        "day_of_week": 5,
        "is_working": True,
        "start_time": "09:00",
        "end_time": "19:00",
        "break_start": "12:00",
        "break_end": "14:00",
    },  # Samedi
    {"day_of_week": 6, "is_working": False},  # Dimanche
]

DEFAULT_SERVICES = [
    {"name": "Coupe femme", "category": "coupe", "duration_minutes": 45, "price": 35},
    {"name": "Coupe homme", "category": "coupe", "duration_minutes": 30, "price": 22},
    {"name": "Coupe enfant", "category": "coupe", "duration_minutes": 20, "price": 15},
    {"name": "Brushing", "category": "coiffage", "duration_minutes": 30, "price": 25},
    {
        "name": "Coloration",
        "category": "couleur",
        "duration_minutes": 60,
        "processing_minutes": 30,
        "price": 55,
    },
    {
        "name": "Mèches / Balayage",
        "category": "couleur",
        "duration_minutes": 120,
        "price": 75,
    },
    {"name": "Soin", "category": "soin", "duration_minutes": 20, "price": 20},
    {"name": "Barbe", "category": "barbe", "duration_minutes": 15, "price": 12},
]

STYLIST_COLORS = ["#3B82F6", "#EF4444", "#10B981", "#F59E0B", "#8B5CF6", "#EC4899"]


def _parse_time(t: str | None) -> time | None:
    if t is None:
        return None
    parts = t.split(":")
    return time(int(parts[0]), int(parts[1]))


async def _get_salon(db: AsyncSession, user: User) -> Salon:
    result = await db.execute(select(Salon).where(Salon.user_id == user.id))
    salon = result.scalar_one_or_none()
    if not salon:
        raise HTTPException(status_code=404, detail="Salon non trouvé")
    return salon


@router.get("/status", response_model=OnboardingStatusResponse)
async def get_onboarding_status(
    user: User = Depends(get_current_db_user),
):
    """Récupère l'état d'avancement de l'onboarding."""
    return OnboardingStatusResponse(
        onboarding_step=user.onboarding_step,
        onboarding_completed=user.onboarding_completed,
    )


@router.put("/step/1")
async def onboarding_step_1(
    data: OnboardingStep1,
    user: User = Depends(get_current_db_user),
    db: AsyncSession = Depends(get_db),
):
    """Étape 1 : Créer le salon avec les infos de base."""

    # Check if salon already exists (resume)
    result = await db.execute(select(Salon).where(Salon.user_id == user.id))
    salon = result.scalar_one_or_none()

    if salon:
        # Update existing
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(salon, key, value)
    else:
        # Create new salon
        salon = Salon(user_id=user.id, **data.model_dump())
        db.add(salon)
        await db.flush()

    user.onboarding_step = max(user.onboarding_step, 1)
    await db.flush()
    await db.refresh(salon)

    return {"salon_id": str(salon.id), "step": 1}


@router.put("/step/2")
async def onboarding_step_2(
    data: OnboardingStep2,
    user: User = Depends(get_current_db_user),
    db: AsyncSession = Depends(get_db),
):
    """Étape 2 : Configurer les horaires (appliqués à tous les coiffeurs)."""
    salon = await _get_salon(db, user)

    # Get or create a default stylist if none exists
    result = await db.execute(
        select(Stylist).where(Stylist.salon_id == salon.id)
    )
    stylists = result.scalars().all()

    if not stylists:
        # Create a default "Moi" stylist
        stylist = Stylist(salon_id=salon.id, name="Moi", color=STYLIST_COLORS[0])
        db.add(stylist)
        await db.flush()
        stylists = [stylist]

    # Apply hours to all stylists
    for stylist in stylists:
        # Delete existing schedules
        existing = await db.execute(
            select(WeeklySchedule).where(WeeklySchedule.stylist_id == stylist.id)
        )
        for schedule in existing.scalars().all():
            await db.delete(schedule)

        # Create new schedules
        for hour_item in data.hours:
            schedule = WeeklySchedule(
                stylist_id=stylist.id,
                day_of_week=hour_item.day_of_week,
                is_working=hour_item.is_working,
                start_time=_parse_time(hour_item.start_time),
                end_time=_parse_time(hour_item.end_time),
                break_start=_parse_time(hour_item.break_start),
                break_end=_parse_time(hour_item.break_end),
            )
            db.add(schedule)

    user.onboarding_step = max(user.onboarding_step, 2)
    await db.flush()

    return {"step": 2}


@router.put("/step/3")
async def onboarding_step_3(
    data: OnboardingStep3,
    user: User = Depends(get_current_db_user),
    db: AsyncSession = Depends(get_db),
):
    """Étape 3 : Configurer l'équipe et les prestations."""
    salon = await _get_salon(db, user)

    # Delete existing stylists (cascade deletes schedules)
    existing_stylists = await db.execute(
        select(Stylist).where(Stylist.salon_id == salon.id)
    )
    for s in existing_stylists.scalars().all():
        await db.delete(s)

    # Delete existing services
    existing_services = await db.execute(
        select(Service).where(Service.salon_id == salon.id)
    )
    for s in existing_services.scalars().all():
        await db.delete(s)

    await db.flush()

    # Create stylists
    new_stylists = []
    for i, stylist_data in enumerate(data.stylists):
        stylist = Stylist(
            salon_id=salon.id,
            name=stylist_data.name,
            color=stylist_data.color or STYLIST_COLORS[i % len(STYLIST_COLORS)],
            phone=stylist_data.phone,
            specialties=stylist_data.specialties,
            sort_order=i,
        )
        db.add(stylist)
        new_stylists.append(stylist)

    # Create services
    new_services = []
    for i, service_data in enumerate(data.services):
        service = Service(
            salon_id=salon.id,
            name=service_data.name,
            category=service_data.category,
            duration_minutes=service_data.duration_minutes,
            processing_minutes=service_data.processing_minutes,
            price=service_data.price,
            price_max=service_data.price_max,
            sort_order=i,
        )
        db.add(service)
        new_services.append(service)

    await db.flush()

    # Assign all services to all stylists by default
    for stylist in new_stylists:
        for service in new_services:
            await db.execute(
                stylist_services.insert().values(
                    stylist_id=stylist.id, service_id=service.id
                )
            )

    # Create default weekly schedules for each new stylist
    for stylist in new_stylists:
        for hour in DEFAULT_HOURS:
            schedule = WeeklySchedule(
                stylist_id=stylist.id,
                day_of_week=hour["day_of_week"],
                is_working=hour["is_working"],
                start_time=_parse_time(hour.get("start_time")),
                end_time=_parse_time(hour.get("end_time")),
                break_start=_parse_time(hour.get("break_start")),
                break_end=_parse_time(hour.get("break_end")),
            )
            db.add(schedule)

    user.onboarding_step = max(user.onboarding_step, 3)
    await db.flush()

    return {"step": 3, "stylists": len(new_stylists), "services": len(new_services)}


@router.put("/step/4")
async def onboarding_step_4(
    data: OnboardingStep4,
    user: User = Depends(get_current_db_user),
    db: AsyncSession = Depends(get_db),
):
    """Étape 4 : Finaliser l'onboarding — configurer l'IA et activer."""
    salon = await _get_salon(db, user)

    salon.ai_name = data.ai_name
    salon.greeting_style = data.greeting_style

    user.onboarding_step = 4
    user.onboarding_completed = True

    await db.flush()

    return {"step": 4, "onboarding_completed": True}
