from __future__ import annotations

from dataclasses import dataclass
import os

from dotenv import load_dotenv


load_dotenv()


@dataclass(frozen=True)
class Settings:
    base_url: str
    wallet: str
    token: str
    target_wallet: str
    timeout_ms: int

    @staticmethod
    def from_env() -> "Settings":
        return Settings(
            base_url=os.getenv("QIWI_BASE_URL", "https://edge.qiwi.com"),
            wallet=os.getenv("QIWI_WALLET", "79999999999"),
            token=os.getenv("QIWI_TOKEN", "replace_me"),
            target_wallet=os.getenv("QIWI_TARGET_WALLET", "79111111111"),
            timeout_ms=int(os.getenv("QIWI_TIMEOUT_MS", "30000")),
        )
