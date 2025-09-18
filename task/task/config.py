from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Data
    INIT_ASSETS: list[str] = ["EURUSD", "USDJPY", "GBPUSD", "AUDUSD", "USDCAD"]

    # Request
    QUOTES_URL: str = "https://rates.emcont.com/"
    QUOTES_FETCH_TIME_PERIOD: int = 1  # in seconds

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
