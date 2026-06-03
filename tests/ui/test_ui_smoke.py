from __future__ import annotations

import pytest
from playwright.sync_api import sync_playwright

from src.ui.pages.qiwi_home_page import QiwiHomePage


@pytest.mark.skip(reason="UI placeholder for production-like template extension")
def test_ui_smoke_qiwi_homepage():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        page = browser.new_page()
        home = QiwiHomePage(page)
        home.open("https://qiwi.com")
        assert home.is_loaded()
        browser.close()
