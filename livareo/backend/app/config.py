"""Configuration par variables d'environnement (aucun secret dans le code ni dans l'APK)."""
from functools import lru_cache

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="LIVAREO_", env_file=".env", extra="ignore")

    database_url: str = "postgresql+psycopg://livareo:livareo@db:5432/livareo"
    # Secret de signature des jetons : 32 caractères minimum, généré par `openssl rand -hex 32`.
    jwt_secret: str = Field(min_length=32)
    jwt_ttl_hours: int = 24 * 7
    # Serveur VROOM interne (réseau Docker), jamais exposé directement aux téléphones.
    vroom_url: str = "http://vroom:3000"
    proofs_dir: str = "/data/proofs"
    max_proof_bytes: int = 5 * 1024 * 1024
    max_sync_operations: int = 500
    max_optimize_jobs: int = 500
    cors_origins: list[str] = []
    login_attempts_per_minute: int = 5

    @field_validator("jwt_secret")
    @classmethod
    def not_placeholder(cls, v: str) -> str:
        if "change" in v.lower() or len(set(v)) < 8:
            raise ValueError("LIVAREO_JWT_SECRET doit être une valeur aléatoire (openssl rand -hex 32)")
        return v


@lru_cache
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]
