from __future__ import annotations

import pytest

from src.config import Settings
from src.qiwi_client import QiwiClientFactory


@pytest.fixture(scope="session")
def settings() -> Settings:
    return Settings.from_env()


@pytest.fixture(scope="session")
def qiwi_client(settings: Settings):
    factory = QiwiClientFactory(settings)
    client, playwright = factory.create()
    try:
        yield client
    finally:
        client.close()
        playwright.stop()
