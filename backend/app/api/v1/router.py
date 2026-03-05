from fastapi import APIRouter

from app.api.v1.auth import router as auth_router
from app.api.v1.onboarding import router as onboarding_router
from app.api.v1.salon import router as salon_router
from app.api.v1.stylists import router as stylists_router
from app.api.v1.services import router as services_router
from app.api.v1.schedules import router as schedules_router

api_router = APIRouter()

api_router.include_router(auth_router, prefix="/auth", tags=["auth"])
api_router.include_router(salon_router, prefix="/salon", tags=["salon"])
api_router.include_router(onboarding_router, prefix="/onboarding", tags=["onboarding"])
api_router.include_router(stylists_router, prefix="/stylists", tags=["stylists"])
api_router.include_router(services_router, prefix="/services", tags=["services"])
api_router.include_router(schedules_router, prefix="/schedules", tags=["schedules"])
