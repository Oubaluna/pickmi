from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.middleware.auth import get_current_user
from app.models.user import User

router = APIRouter()


@router.post("/sync")
async def sync_user(
    user_payload: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Sync Supabase user to local DB. Called after login/register."""
    supabase_uid = user_payload["sub"]
    email = user_payload.get("email")

    result = await db.execute(
        select(User).where(User.supabase_uid == supabase_uid)
    )
    user = result.scalar_one_or_none()

    if not user:
        user = User(supabase_uid=supabase_uid, email=email)
        db.add(user)
        await db.flush()

    return {
        "id": str(user.id),
        "supabase_uid": user.supabase_uid,
        "email": user.email,
        "onboarding_step": user.onboarding_step,
        "onboarding_completed": user.onboarding_completed,
    }
