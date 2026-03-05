from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+asyncpg://pickmi:pickmi_dev@db:5432/pickmi"
    DATABASE_URL_SYNC: str = "postgresql://pickmi:pickmi_dev@db:5432/pickmi"
    REDIS_URL: str = "redis://redis:6379/0"

    SUPABASE_URL: str = ""
    SUPABASE_SECRET_KEY: str = ""
    # JWKS URL is derived from SUPABASE_URL if not set explicitly
    SUPABASE_JWKS_URL: str = ""

    CORS_ORIGINS: list[str] = [
        "http://localhost:5173",
        "http://localhost:4173",
    ]

    ENVIRONMENT: str = "development"

    @property
    def jwks_url(self) -> str:
        if self.SUPABASE_JWKS_URL:
            return self.SUPABASE_JWKS_URL
        return f"{self.SUPABASE_URL}/auth/v1/.well-known/jwks.json"

    model_config = {"env_file": ".env", "extra": "ignore"}


settings = Settings()
