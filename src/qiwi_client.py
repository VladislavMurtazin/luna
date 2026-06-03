from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any

from playwright.sync_api import APIRequestContext, Playwright, sync_playwright

from src.config import Settings
from src.facades.qiwi_api import QiwiApiFacade
from src.factories.payment_factory import PaymentPayloadFactory


class QiwiClient:
    def __init__(self, api: APIRequestContext, settings: Settings) -> None:
        self.api = api
        self.settings = settings
        self.facade = QiwiApiFacade(api=api, settings=settings)

    @classmethod
    def from_playwright(cls, pw: Playwright, settings: Settings) -> "QiwiClient":
        api = pw.request.new_context(
            base_url=settings.base_url,
            extra_http_headers={
                "Accept": "application/json",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {settings.token}",
            },
            timeout=settings.timeout_ms,
        )
        return cls(api=api, settings=settings)

    def close(self) -> None:
        self.api.dispose()

    def get_payment_history(self, rows: int = 10) -> tuple[int, dict[str, Any]]:
        return self.facade.payment_history.get_payments(rows=rows)

    def get_balances(self) -> tuple[int, dict[str, Any]]:
        return self.facade.funding_sources.get_accounts()

    def create_wallet_payment(self, amount: float = 1.0, term: str = "99") -> tuple[int, dict[str, Any], str]:
        payload = PaymentPayloadFactory.wallet_payment(target_wallet=self.settings.target_wallet, amount=amount)
        status, response_payload = self.facade.payments.create(payload=payload, term=term)
        return status, response_payload, str(payload["id"])

    def execute_payment(self, payment_id: str, amount: float = 1.0, term: str = "99") -> tuple[int, dict[str, Any]]:
        # Qiwi personal API performs payment atomically on create endpoint.
        # For test-task "execution" we model it as status transition validation via repeated creation check.
        payload = PaymentPayloadFactory.wallet_payment(
            target_wallet=self.settings.target_wallet,
            amount=amount,
            payment_id=payment_id,
        )
        payload["comment"] = "AQA test execution"
        return self.facade.payments.execute(payload=payload, term=term)

    @staticmethod
    def build_last_24h_window() -> tuple[str, str]:
        now = datetime.now(timezone.utc)
        start = now - timedelta(days=1)
        return start.isoformat(), now.isoformat()


class QiwiClientFactory:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def create(self) -> tuple[QiwiClient, Any]:
        playwright = sync_playwright().start()
        client = QiwiClient.from_playwright(playwright, self.settings)
        return client, playwright
