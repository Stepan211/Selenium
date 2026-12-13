from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class InventoryItemPage(BasePage):
    BACK_TO_PRODUCTS_BUTTON=(By.ID, 'back-to-products')
    REMOVE=(By.ID, 'remove')
    ADD_TO_CART=(By.ID, 'add-to-cart')
    INVENTORY_DETAIL_PRICE=(By.CSS_SELECTOR, '.inventory_details_price')
    

    def __init__(self, driver, timeout = 5):
        super().__init__(driver, timeout)

# Возвращает из карточки товара на главную страницу
    def click_back_to_products(self):
        self.click(self.BACK_TO_PRODUCTS_BUTTON)

# Удаляет товар из корзины
    def click_remove(self):
        self.click(self.REMOVE)

# Добавляет товар в корзину
    def click_add_to_cart(self):
        self.click(self.ADD_TO_CART)

# Выводит цену товара
    def print_detail_price(self):
        price = self.driver.find_element(*self.INVENTORY_DETAIL_PRICE).text
        print(price)
        return price
    



