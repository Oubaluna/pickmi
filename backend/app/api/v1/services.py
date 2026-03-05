from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.middleware.auth import get_current_user_id
from app.models.salon import Salon
from app.models.service import Service
from app.models.user import User
from app.schemas.service import ServiceCreate, ServiceResponse, ServiceUpdate

router = APIRouter()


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


@router.get("/", response_model=list[ServiceResponse])
async def list_services(
    user_id: str = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    salon = await _get_salon_for_user(db, user_id)
    result = await db.execute(
        select(Service)
        .where(Service.salon_id == salon.id)
        .order_by(Service.sort_order)
    )
    return result.scalars().all()


@router.post("/", response_model=ServiceResponse, status_code=201)
async def create_service(
    data: ServiceCreate,
    user_id: str = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    salon = await _get_salon_for_user(db, user_id)
    service = Service(salon_id=salon.id, **data.model_dump())
    db.add(service)
    await db.flush()
    await db.refresh(service)
    return service


@router.get("/{service_id}", response_model=ServiceResponse)
async def get_service(
    service_id: UUID,
    user_id: str = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    salon = await _get_salon_for_user(db, user_id)
    result = await db.execute(
        select(Service).where(
            Service.id == service_id, Service.salon_id == salon.id
        )
    )
    service = result.scalar_one_or_none()
    if not service:
        raise HTTPException(status_code=404, detail="Prestation non trouvée")
    return service


@router.put("/{service_id}", response_model=ServiceResponse)
async def update_service(
    service_id: UUID,
    data: ServiceUpdate,
    user_id: str = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    salon = await _get_salon_for_user(db, user_id)
    result = await db.execute(
        select(Service).where(
            Service.id == service_id, Service.salon_id == salon.id
        )
    )
    service = result.scalar_one_or_none()
    if not service:
        raise HTTPException(status_code=404, detail="Prestation non trouvée")

    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(service, key, value)

    await db.flush()
    await db.refresh(service)
    return service


@router.delete("/{service_id}", status_code=204)
async def delete_service(
    service_id: UUID,
    user_id: str = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    salon = await _get_salon_for_user(db, user_id)
    result = await db.execute(
        select(Service).where(
            Service.id == service_id, Service.salon_id == salon.id
        )
    )
    service = result.scalar_one_or_none()
    if not service:
        raise HTTPException(status_code=404, detail="Prestation non trouvée")
    await db.delete(service)
