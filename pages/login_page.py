"""Страница логина Swag Labs."""
from selenium.webdriver.common.by import By

from config import DEFAULT_PASSWORD, UserRole
from pages.base_page import BasePage, Locator


class LoginPage(BasePage):
    USERNAME_INPUT: Locator = (By.CSS_SELECTOR, '[data-test="username"]')
    PASSWORD_INPUT: Locator = (By.CSS_SELECTOR, '[data-test="password"]')
    LOGIN_BUTTON: Locator = (By.CSS_SELECTOR, '[data-test="login-button"]')
    ERROR_MESSAGE: Locator = (By.CSS_SELECTOR, '[data-test="error"]')

    def enter_username(self, username: str) -> None:
        self.type_text(self.USERNAME_INPUT, username)

    def enter_password(self, password: str) -> None:
        self.type_text(self.PASSWORD_INPUT, password)

    def click_login(self) -> None:
        self.click(self.LOGIN_BUTTON)

    def login(self, user: UserRole) -> None:
        """Полный вход под встроенной ролью (пароль стандартный)."""
        self.enter_username(user.value)
        self.enter_password(DEFAULT_PASSWORD)
        self.click_login()

    def get_error_text(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)
