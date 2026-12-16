"""Checkout, шаг 2: сводка заказа (/checkout-step-two.html)."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage, Locator


class CheckoutTwoPage(BasePage):
    CART_ITEM_NAME: Locator = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    SUBTOTAL_LABEL: Locator = (By.CSS_SELECTOR, "[data-test='subtotal-label']")
    TAX_LABEL: Locator = (By.CSS_SELECTOR, "[data-test='tax-label']")
    TOTAL_LABEL: Locator = (By.CSS_SELECTOR, "[data-test='total-label']")
    FINISH_BUTTON: Locator = (By.ID, "finish")
    CANCEL_BUTTON: Locator = (By.ID, "cancel")

    def get_item_names(self) -> list[str]:
        return self.get_texts(self.CART_ITEM_NAME)

    @staticmethod
    def _parse_amount(text: str) -> float:
        """'Item total: $29.99' -> 29.99"""
        _, _, value = text.partition(":")
        return float(value.replace("$", "").strip())

    def get_item_total(self) -> float:
        return self._parse_amount(self.get_text(self.SUBTOTAL_LABEL))

    def get_tax_amount(self) -> float:
        return self._parse_amount(self.get_text(self.TAX_LABEL))

    def get_total_amount(self) -> float:
        return self._parse_amount(self.get_text(self.TOTAL_LABEL))

    def finish_click(self) -> None:
        self.click(self.FINISH_BUTTON)

    def cancel_click(self) -> None:
        self.click(self.CANCEL_BUTTON)
