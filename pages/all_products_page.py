"""Каталог товаров (/inventory.html) и сортировка."""
from enum import Enum

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from config import Product
from pages.base_page import BasePage, Locator


class SortOption(str, Enum):
    NAME_ASC = "Name (A to Z)"
    NAME_DESC = "Name (Z to A)"
    PRICE_LOW_HIGH = "Price (low to high)"
    PRICE_HIGH_LOW = "Price (high to low)"


class AllProductsPage(BasePage):
    PAGE_TITLE: Locator = (By.CSS_SELECTOR, "[data-test='title']")
    PRODUCT_NAME: Locator = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    PRODUCT_PRICE: Locator = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    SORT_DROPDOWN: Locator = (By.CSS_SELECTOR, "[data-test='product-sort-container']")

    def get_page_title(self) -> str:
        return self.get_text(self.PAGE_TITLE)

    def get_product_names(self) -> list[str]:
        """Имена товаров в текущем порядке отображения."""
        return self.get_texts(self.PRODUCT_NAME)

    def get_prices(self) -> list[float]:
        """Цены товаров в текущем порядке отображения."""
        return [
            float(price.replace("$", ""))
            for price in self.get_texts(self.PRODUCT_PRICE)
        ]

    def sort_by(self, option: SortOption) -> None:
        dropdown = self.wait.until(
            EC.visibility_of_element_located(self.SORT_DROPDOWN)
        )
        Select(dropdown).select_by_visible_text(option.value)

    def open_product(self, product: Product) -> None:
        """Открывает страницу товара кликом по его названию."""
        locator: Locator = (
            By.XPATH,
            f'//a[normalize-space()="{product.title}"]',
        )
        self.click(locator)

    def add_to_cart(self, product: Product) -> None:
        self.click((By.CSS_SELECTOR, f'[data-test="add-to-cart-{product.slug}"]'))

    def remove_from_cart(self, product: Product) -> None:
        self.click((By.CSS_SELECTOR, f'[data-test="remove-{product.slug}"]'))

    def is_add_button_visible(self, product: Product) -> bool:
        return self.is_present(
            (By.CSS_SELECTOR, f'[data-test="add-to-cart-{product.slug}"]')
        )
