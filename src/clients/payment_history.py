from __future__ import annotations

from typing import Any

from src.clients.base import BaseQiwiApiClient


class PaymentHistoryClient(BaseQiwiApiClient):
    def get_payments(self, rows: int = 10) -> tuple[int, dict[str, Any]]:
        response = self.api.get(
            f"/payment-history/v2/persons/{self.settings.wallet}/payments",
            params={"rows": rows},
        )
        return response.status, self.json_or_fallback(response)
