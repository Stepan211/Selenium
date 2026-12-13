from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class CartWidget:
    CART_LINK = (By.XPATH, '//a[@data-test="shopping-cart-link"]')
    CART_BADGE = (By.XPATH, '//*[@data-test="shopping-cart-badge"]')

def __init__(self, driver:WebDriver, timeout: int = 5):
    self.driver = driver
    self.wait = WebDriverWait(driver, timeout)

# Открывает корзину
def open(self):
    self.wait.until(EC.element_to_be_clickable(self.CART_LINK)).click()

# Возвращает количество товаров на бейдже корзины (0, если бейджа нет)
def get_items_count(self) -> int:
    try:
        badge = self.wait.until(EC.visibility_of_element_located(self.CART_BADGE))
        return int(badge.text)
    except TimeoutException:
        return 0
    