from decimal import Decimal

from pydantic import BaseModel


class OnboardingStep1(BaseModel):
    """Étape 1 : Informations du salon."""

    name: str
    address: str | None = None
    city: str | None = None
    postal_code: str | None = None
    phone: str | None = None
    email: str | None = None


class OnboardingHourItem(BaseModel):
    day_of_week: int
    is_working: bool
    start_time: str | None = None  # "09:00"
    end_time: str | None = None  # "19:00"
    break_start: str | None = None  # "12:00"
    break_end: str | None = None  # "14:00"


class OnboardingStep2(BaseModel):
    """Étape 2 : Horaires d'ouverture."""

    hours: list[OnboardingHourItem]


class OnboardingStylistItem(BaseModel):
    name: str
    color: str = "#3B82F6"
    phone: str | None = None
    specialties: str | None = None


class OnboardingServiceItem(BaseModel):
    name: str
    category: str = "coupe"
    duration_minutes: int
    processing_minutes: int = 0
    price: Decimal
    price_max: Decimal | None = None


class OnboardingStep3(BaseModel):
    """Étape 3 : Équipe & Prestations."""

    stylists: list[OnboardingStylistItem]
    services: list[OnboardingServiceItem]


class OnboardingStep4(BaseModel):
    """Étape 4 : Aperçu IA — finalisation."""

    ai_name: str = "Sophie"
    greeting_style: str = "formal"


class OnboardingStatusResponse(BaseModel):
    onboarding_step: int
    onboarding_completed: bool
