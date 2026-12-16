"""Страница детальной информации о товаре."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage, Locator


class InventoryItemPage(BasePage):
    BACK_TO_PRODUCTS_BUTTON: Locator = (By.CSS_SELECTOR, "[data-test='back-to-products']")
    ADD_TO_CART_BUTTON: Locator = (By.CSS_SELECTOR, "[data-test='add-to-cart']")
    REMOVE_BUTTON: Locator = (By.CSS_SELECTOR, "[data-test='remove']")
    ITEM_NAME: Locator = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    ITEM_PRICE: Locator = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")

    def get_item_name(self) -> str:
        return self.get_text(self.ITEM_NAME)

    def get_item_price(self) -> float:
        return float(self.get_text(self.ITEM_PRICE).replace("$", ""))

    def add_to_cart(self) -> None:
        self.click(self.ADD_TO_CART_BUTTON)

    def remove_from_cart(self) -> None:
        self.click(self.REMOVE_BUTTON)

    def back_to_products(self) -> None:
        self.click(self.BACK_TO_PRODUCTS_BUTTON)
