from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")
    
    # Application
    APP_NAME: str = "Flask REST API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    TESTING: bool = False
    
    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 5000
    
    # Database
    DATABASE_URL: str = "postgresql://user:password@localhost:5432/dbname"
    SQLALCHEMY_TRACK_MODIFICATIONS: bool = False
    
    # Security
    SECRET_KEY: str = "change-this-to-a-random-secret-key"
    JWT_SECRET_KEY: str = "change-this-to-another-random-secret-key"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # CORS
    CORS_ORIGINS: list[str] = ["http://localhost:3000"]
    
    # Rate Limiting
    RATELIMIT_STORAGE_URI: str = "memory://"
    RATELIMIT_DEFAULT: str = "200 per day;50 per hour"


@lru_cache()
def get_settings() -> Settings:
    return Settings()


settings = get_settings()

