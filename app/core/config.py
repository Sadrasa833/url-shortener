from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    PROJECT_NAME: str = "URL Shortener API"
    DATABASE_URL: str = "sqlite:///./shortener.db"
    BASE_URL: str = "http://127.0.0.1:8000"
    # Comma-separated frontend origins, for example:
    # https://your-frontend.example,https://www.example.com
    CORS_ORIGINS: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
