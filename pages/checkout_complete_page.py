"""Checkout, шаг 3: подтверждение заказа (/checkout-complete.html)."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage, Locator


class CheckoutCompletePage(BasePage):
    COMPLETE_HEADER: Locator = (By.CSS_SELECTOR, "[data-test='complete-header']")
    BACK_HOME_BUTTON: Locator = (By.CSS_SELECTOR, "[data-test='back-to-products']")

    def get_header_text(self) -> str:
        return self.get_text(self.COMPLETE_HEADER)

    def back_home(self) -> None:
        self.click(self.BACK_HOME_BUTTON)
