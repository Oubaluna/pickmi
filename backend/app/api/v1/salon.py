from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.middleware.auth import get_current_user_id
from app.models.salon import Salon
from app.models.user import User
from app.schemas.salon import SalonResponse, SalonUpdate

router = APIRouter()


async def _get_user(db: AsyncSession, supabase_uid: str) -> User:
    result = await db.execute(
        select(User).where(User.supabase_uid == supabase_uid)
    )
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")
    return user


@router.get("/me", response_model=SalonResponse | None)
async def get_my_salon(
    user_id: str = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    """Récupère le salon de l'utilisateur connecté."""
    user = await _get_user(db, user_id)
    result = await db.execute(select(Salon).where(Salon.user_id == user.id))
    salon = result.scalar_one_or_none()
    return salon


@router.put("/me", response_model=SalonResponse)
async def update_my_salon(
    data: SalonUpdate,
    user_id: str = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    """Met à jour les informations du salon."""
    user = await _get_user(db, user_id)
    result = await db.execute(select(Salon).where(Salon.user_id == user.id))
    salon = result.scalar_one_or_none()
    if not salon:
        raise HTTPException(status_code=404, detail="Salon non trouvé")

    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(salon, key, value)

    await db.flush()
    await db.refresh(salon)
    return salon
