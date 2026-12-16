"""Виджет корзины в шапке: иконка и бейдж с количеством товаров."""
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

Locator = tuple[str, str]


class CartWidget:
    CART_LINK: Locator = (By.CSS_SELECTOR, '[data-test="shopping-cart-link"]')
    CART_BADGE: Locator = (By.CSS_SELECTOR, '[data-test="shopping-cart-badge"]')

    def __init__(self, driver: WebDriver, timeout: int = 5) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self) -> None:
        """Открывает страницу корзины кликом по иконке."""
        self.wait.until(EC.element_to_be_clickable(self.CART_LINK)).click()

    def get_items_count(self) -> int:
        """Возвращает число товаров на бейдже; 0, если корзина пуста."""
        try:
            badge = WebDriverWait(self.driver, 3).until(
                EC.visibility_of_element_located(self.CART_BADGE)
            )
            return int(badge.text)
        except TimeoutException:
            return 0
