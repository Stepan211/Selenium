from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutTwoPage(BasePage):
    CANCEL_BUTTON=(By.ID, 'cancel')
    FINISH_BUTTON=(By.ID, 'finish')
    TOTAL_PRICE=(By.CSS_SELECTOR, '.summary_total_label')

    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

    def cancel_click(self):
        self.click(self.CANCEL_BUTTON)

    def finish_click(self):
        self.click(self.FINISH_BUTTON)

    def print_total_price(self):
        total_price = self.driver.find_element(*self.TOTAL_PRICE).text
        print(total_price)
        return total_price