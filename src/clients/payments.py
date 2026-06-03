from __future__ import annotations

from typing import Any

from src.clients.base import BaseQiwiApiClient


class PaymentsClient(BaseQiwiApiClient):
    def create(self, payload: dict[str, Any], term: str = "99") -> tuple[int, dict[str, Any]]:
        response = self.api.post(f"/sinap/api/v2/terms/{term}/payments", data=payload)
        return response.status, self.json_or_fallback(response)

    def execute(self, payload: dict[str, Any], term: str = "99") -> tuple[int, dict[str, Any]]:
        response = self.api.post(f"/sinap/api/v2/terms/{term}/payments", data=payload)
        return response.status, self.json_or_fallback(response)
