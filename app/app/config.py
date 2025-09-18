from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # CORS
    ALLOWED_HOSTS: list[str] = ["*"]

    # App
    SECRET_KEY: SecretStr
    BROADCAST_CONCURRENCY_LIMIT: int = 10  # max concurrent send for broadcast
    PUBSUB_TIMEOUT: int = 1  # max time to wait for new data in redis channel
    QUOTES_HISTORY_PERIOD: int = (
        30 * 60  # in seconds, how much of history to send to client
    )

    # Resource
    BASE_DIR: Path = Path(__file__).resolve().parents[2]
    RESOURCE_DIR: Path = BASE_DIR / "resource"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
