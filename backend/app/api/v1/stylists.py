from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.middleware.auth import get_current_user_id
from app.models.salon import Salon
from app.models.stylist import Stylist
from app.models.user import User
from app.schemas.stylist import StylistCreate, StylistResponse, StylistUpdate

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


@router.get("/", response_model=list[StylistResponse])
async def list_stylists(
    user_id: str = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    salon = await _get_salon_for_user(db, user_id)
    result = await db.execute(
        select(Stylist)
        .where(Stylist.salon_id == salon.id)
        .order_by(Stylist.sort_order)
    )
    return result.scalars().all()


@router.post("/", response_model=StylistResponse, status_code=201)
async def create_stylist(
    data: StylistCreate,
    user_id: str = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    salon = await _get_salon_for_user(db, user_id)
    stylist = Stylist(salon_id=salon.id, **data.model_dump())
    db.add(stylist)
    await db.flush()
    await db.refresh(stylist)
    return stylist


@router.get("/{stylist_id}", response_model=StylistResponse)
async def get_stylist(
    stylist_id: UUID,
    user_id: str = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    salon = await _get_salon_for_user(db, user_id)
    result = await db.execute(
        select(Stylist).where(
            Stylist.id == stylist_id, Stylist.salon_id == salon.id
        )
    )
    stylist = result.scalar_one_or_none()
    if not stylist:
        raise HTTPException(status_code=404, detail="Coiffeur non trouvé")
    return stylist


@router.put("/{stylist_id}", response_model=StylistResponse)
async def update_stylist(
    stylist_id: UUID,
    data: StylistUpdate,
    user_id: str = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    salon = await _get_salon_for_user(db, user_id)
    result = await db.execute(
        select(Stylist).where(
            Stylist.id == stylist_id, Stylist.salon_id == salon.id
        )
    )
    stylist = result.scalar_one_or_none()
    if not stylist:
        raise HTTPException(status_code=404, detail="Coiffeur non trouvé")

    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(stylist, key, value)

    await db.flush()
    await db.refresh(stylist)
    return stylist


@router.delete("/{stylist_id}", status_code=204)
async def delete_stylist(
    stylist_id: UUID,
    user_id: str = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    salon = await _get_salon_for_user(db, user_id)
    result = await db.execute(
        select(Stylist).where(
            Stylist.id == stylist_id, Stylist.salon_id == salon.id
        )
    )
    stylist = result.scalar_one_or_none()
    if not stylist:
        raise HTTPException(status_code=404, detail="Coiffeur non trouvé")
    await db.delete(stylist)
