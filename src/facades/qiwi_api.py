from __future__ import annotations

from playwright.sync_api import APIRequestContext

from src.clients.funding_sources import FundingSourcesClient
from src.clients.payment_history import PaymentHistoryClient
from src.clients.payments import PaymentsClient
from src.config import Settings


class QiwiApiFacade:
    def __init__(self, api: APIRequestContext, settings: Settings) -> None:
        self.payment_history = PaymentHistoryClient(api, settings)
        self.funding_sources = FundingSourcesClient(api, settings)
        self.payments = PaymentsClient(api, settings)
