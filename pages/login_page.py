from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class LoginPage(BasePage):
    # Локаторы элементов
    USERNAME_INPUT = (By.ID, 'user-name')
    PASSWORD_INPUT = (By.ID, 'password')
    LOGIN_BUTTON = (By.ID, 'login-button')
    ERROR_MESSAGE_LOGIN = (By.CSS_SELECTOR, '.error-message-container.error')

    def __init__(self, driver):
        super().__init__(driver)

# Используем для атомарных проверок по типу ввода не валидных кейсов
    def enter_login(self, username):                    
        self.type_text(self.USERNAME_INPUT, username)

    def enter_password(self, password):
        self.type_text(self.PASSWORD_INPUT, password)   

    def click_login(self):
        self.click(self.LOGIN_BUTTON)
        
# Используем для кейсов в которых быть авторизованным - это предусловие
    def login(self, username, password):                
        self.enter_login(username)
        self.enter_password(password)
        self.click_login()

# Выводим текст ошибки
    def get_error_text(self):
        return self.get_text(self.ERROR_MESSAGE_LOGIN)

    
    