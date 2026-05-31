from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# Project root: api/  (this file is api/app/core/config.py -> parents[2])
BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    # --- Database ---
    DATABASE_URL: str

    # --- Security ---
    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    ALGORITHM: str = "HS256"

    # --- App ---
    PROJECT_NAME: str = "Media Platform API"
    DEBUG: bool = False

    # --- Media storage ---
    MEDIA_ROOT: str = "media"
    MAX_IMAGE_MB: int = 5
    MAX_VIDEO_MB: int = 100

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    @property
    def media_path(self) -> Path:
        """Absolute path to the media storage directory."""
        return BASE_DIR / self.MEDIA_ROOT


settings = Settings()
