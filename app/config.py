from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings"""

    APP_NAME: str = "Farmer-to-Market"
    SECRET_KEY: str = "change-this-to-a-long-random-secret-in-production-please"
    DATABASE_URL: str = "sqlite:///./farmertomarket.db"
    SESSION_MAX_AGE: int = 60 * 60 * 24 * 7  # 7 days

    class Config:
        env_file = ".env"


@lru_cache()
def get_settings() -> Settings:
    return Settings()
