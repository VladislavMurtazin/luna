from __future__ import annotations

from src.ui.pages.base_page import BasePage


class QiwiHomePage(BasePage):
    def is_loaded(self) -> bool:
        return self.page.url.startswith("https://qiwi.com")
