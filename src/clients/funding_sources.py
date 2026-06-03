from __future__ import annotations

from typing import Any

from src.clients.base import BaseQiwiApiClient


class FundingSourcesClient(BaseQiwiApiClient):
    def get_accounts(self) -> tuple[int, dict[str, Any]]:
        response = self.api.get(f"/funding-sources/v2/persons/{self.settings.wallet}/accounts")
        return response.status, self.json_or_fallback(response)
