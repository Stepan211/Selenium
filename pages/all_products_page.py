from enum import Enum
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class SortOption(str, Enum):
    NAME_ASC = "Name (A to Z)"
    NAME_DESC = "Name (Z to A)"
    PRICE_LOW_HIGH = "Price (low to high)"
    PRICE_HIGH_LOW = "Price (high to low)"


class AllProductsPage(BasePage):
    # Локаторы
    PRODUCT_CARD=(By.CSS_SELECTOR, '.inventory_item_name')
    ADD_TO_CART_BUTTON=(By.ID, 'add-to-cart')
    REMOVE_BUTTON=(By.ID, 'remove-sauce-labs-backpack')
    SORT_SELECT = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    INVENTORY_ITEM_NAME=(By.CSS_SELECTOR, 'inventory_item_name ')


    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

    def click_product_card(self):
        self.click(self.PRODUCT_CARD)

    def click_add_to_cart(self):
        self.click(self.ADD_TO_CART_BUTTON)

    def click_remove(self):
        self.click(self.REMOVE_BUTTON)

    def sort_by(self, option: SortOption) -> None:
        select_element = self.wait.until(EC.visibility_of_element_located(self.SORT_SELECT))
        Select(select_element).select_by_visible_text(option.value)

    def print_count_item(self):
    # Находим все карточки и сохраняем в список
        items = self.driver.find_elements(*self.INVENTORY_ITEM_NAME)
    # Считаем длину списка и выводим в консоль
        print(f"Количество товаров на странице: {len(items)}")
        return len(items)


