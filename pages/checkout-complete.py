from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutCompletePage(BasePage):
    BACK_HOME_BUTTON=(By.ID, 'back-to-products')
    GENERATE_PDF_ORDER_BUTTON=(By.ID, 'generate-pdf-order')

    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

    def back_home_click(self):
        self.click(self.BACK_HOME_BUTTON)

    def generate_pdf_click(self):
        self.click(self.GENERATE_PDF_ORDER_BUTTON)
