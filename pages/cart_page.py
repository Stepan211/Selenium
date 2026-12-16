"""Корзина (/cart.html)."""
from selenium.webdriver.common.by import By

from config import Product
from pages.base_page import BasePage, Locator


class CartPage(BasePage):
    CHECKOUT_BUTTON: Locator = (By.CSS_SELECTOR, "[data-test='checkout']")
    CONTINUE_SHOPPING_BUTTON: Locator = (By.CSS_SELECTOR, "[data-test='continue-shopping']")
    CART_ITEM_NAME: Locator = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")

    def get_item_names(self) -> list[str]:
        """Имена товаров в корзине; пустой список, если корзина пуста."""
        if not self.is_present(self.CART_ITEM_NAME):
            return []
        return self.get_texts(self.CART_ITEM_NAME)

    def remove_item(self, product: Product) -> None:
        self.click((By.CSS_SELECTOR, f'[data-test="remove-{product.slug}"]'))

    def continue_shopping(self) -> None:
        self.click(self.CONTINUE_SHOPPING_BUTTON)

    def checkout(self) -> None:
        self.click(self.CHECKOUT_BUTTON)

