"""Checkout, шаг 1: данные покупателя (/checkout-step-one.html)."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage, Locator


class CheckoutOnePage(BasePage):
    FIRST_NAME_INPUT: Locator = (By.CSS_SELECTOR, "[data-test='firstName']")
    LAST_NAME_INPUT: Locator = (By.CSS_SELECTOR, "[data-test='lastName']")
    POSTAL_CODE_INPUT: Locator = (By.CSS_SELECTOR, "[data-test='postalCode']")
    CONTINUE_BUTTON: Locator = (By.CSS_SELECTOR, "[data-test='continue']")
    CANCEL_BUTTON: Locator = (By.CSS_SELECTOR, "[data-test='cancel']")
    ERROR_MESSAGE: Locator = (By.CSS_SELECTOR, "[data-test='error']")

    def enter_first_name(self, first_name: str) -> None:
        self.type_text(self.FIRST_NAME_INPUT, first_name)

    def enter_last_name(self, last_name: str) -> None:
        self.type_text(self.LAST_NAME_INPUT, last_name)

    def enter_postal_code(self, postal_code: str) -> None:
        self.type_text(self.POSTAL_CODE_INPUT, postal_code)

    def fill_customer_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_postal_code(postal_code)

    def continue_click(self) -> None:
        self.click(self.CONTINUE_BUTTON)

    def cancel_click(self) -> None:
        self.click(self.CANCEL_BUTTON)

    def get_error_text(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)
