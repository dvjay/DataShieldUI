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
    
    # Database - Oracle Configuration
    ORACLE_USER: str = "your_user"
    ORACLE_PASSWORD: str = "your_password"
    ORACLE_HOST: str = "localhost"
    ORACLE_PORT: int = 1521
    ORACLE_SERVICE_NAME: str = "ORCLPDB1"  # or SID
    
    # Constructed DATABASE_URL for Oracle
    @property
    def DATABASE_URL(self) -> str:
        """Construct Oracle database URL."""
        return f"oracle+oracledb://{self.ORACLE_USER}:{self.ORACLE_PASSWORD}@{self.ORACLE_HOST}:{self.ORACLE_PORT}/?service_name={self.ORACLE_SERVICE_NAME}"
    
    SQLALCHEMY_TRACK_MODIFICATIONS: bool = False
    SQLALCHEMY_ENGINE_OPTIONS: dict = {
        "pool_pre_ping": True,
        "pool_recycle": 3600,
        "pool_size": 10,
        "max_overflow": 20
    }
    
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


# If your Oracle database uses SID instead of Service Name, modify the `DATABASE_URL` property
# @property
# def DATABASE_URL(self) -> str:
#     """Construct Oracle database URL with SID."""
#     return f"oracle+oracledb://{self.ORACLE_USER}:{self.ORACLE_PASSWORD}@{self.ORACLE_HOST}:{self.ORACLE_PORT}/{self.ORACLE_SERVICE_NAME}"