from __future__ import annotations

from typing import Any

from playwright.sync_api import APIRequestContext

from src.config import Settings


class BaseQiwiApiClient:
    def __init__(self, api: APIRequestContext, settings: Settings) -> None:
        self.api = api
        self.settings = settings

    @staticmethod
    def json_or_fallback(response: Any) -> dict[str, Any]:
        try:
            body = response.json()
            if isinstance(body, dict):
                return body
            return {"raw": body}
        except Exception:
            return {"raw_text": response.text()}
