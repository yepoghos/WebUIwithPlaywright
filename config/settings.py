"""Central configuration, sourced from environment (.env)."""

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


def _as_bool(value: str) -> bool:
    return value.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Settings:
    base_url: str = os.getenv("BASE_URL", "http://uitestingplayground.com")
    browser: str = os.getenv("BROWSER", "chromium")
    headless: bool = _as_bool(os.getenv("HEADLESS", "true"))
    default_timeout: int = int(os.getenv("DEFAULT_TIMEOUT", "30000"))


settings = Settings()
