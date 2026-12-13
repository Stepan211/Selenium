from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutOnePage(BasePage):
    FIRST_NAME_INPUT=(By.ID, 'first-name')
    LAST_NAME_INPUT=(By.ID, 'last-name')
    POSTAL_CODE_INPUT=(By.ID, 'postal-code')
    CANCEL_BUTTON=(By.ID, 'cancel')
    CONTINUE_BUTTON=(By.ID, 'continue')
    ERROR_MESSAGE_CHECKOUT=(By.XPATH, '//h3[@data-test="error"]')

    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

    def enter_first_name(self, firstname):
        self.type_text(self.FIRST_NAME_INPUT, firstname)

    def enter_last_name(self, lastname):
        self.type_text(self.LAST_NAME_INPUT, lastname)

    def enter_postal_code(self, postalcode):
        self.type_text(self.POSTAL_CODE_INPUT, postalcode)

    def cancel_click(self):
        self.click(self.CANCEL_BUTTON)

    def continue_click(self):
        self.click(self.CONTINUE_BUTTON)

# Метод для проверки перехода на след.этап

    def proceed_to_checkout(self, firstname, lastname, postalcode):
        self.enter_first_name(firstname)
        self.enter_last_name(lastname)
        self.enter_postal_code(postalcode)
        self.continue_click()

    def get_error_text(self):
        return self.get_text(self.ERROR_MESSAGE_CHECKOUT)