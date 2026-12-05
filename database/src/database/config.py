
from pathlib import Path
from pydantic import Field

from pydantic_settings import BaseSettings, SettingsConfigDict


DATABASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    host: str = "localhost"
    port: int = 5432
    name: str = "diplome"
    user: str = "diplome_user"
    password: str
    jwt_secret_key: str = Field(min_length=32)
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    allowed_hosts: list[str] = ["localhost", "127.0.0.1"]
    cors_origins: list[str] = []

    model_config = SettingsConfigDict(
        env_file=DATABASE_DIR / ".env",
        env_file_encoding="utf-8",
        env_prefix="DB_",
        extra="ignore",
        
    )


settings = Settings()
