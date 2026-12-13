from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    CONTINUE_SHOPPING_BUTTON=(By.ID, 'continue-shopping')
    CHECKOUT_BUTTON=(By.ID, 'checkout')

    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

    def remove_item_by_name(self, item_slug: str):
        locator = (By.ID, f'remove-{item_slug}')
        self.click(locator)

    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING_BUTTON)

    def checkout(self):
        self.click(self.CHECKOUT_BUTTON)

    