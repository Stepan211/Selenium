"""Базовый класс всех Page Objects: явные ожидания и обёртки над элементами."""
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from components.cart_widget import CartWidget
from components.footer import Footer
from components.sidebar_accordion import SidebarAccordion
from config import DEFAULT_TIMEOUT

Locator = tuple[str, str]


class BasePage:
    def __init__(self, driver: WebDriver, timeout: int = DEFAULT_TIMEOUT) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.sidebar = SidebarAccordion(driver)
        self.cart = CartWidget(driver)
        self.footer = Footer(driver)

    def open(self, url: str) -> None:
        self.driver.get(url)

    def refresh(self) -> None:
        self.driver.refresh()

    def find(self, locator: Locator) -> WebElement:
        """Ждёт появления элемента и возвращает его (видимость)."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator: Locator) -> list[WebElement]:
        self.wait.until(EC.presence_of_element_located(locator))
        return self.driver.find_elements(*locator)

    def click(self, locator: Locator) -> None:
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator: Locator, text: str) -> None:
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator: Locator) -> str:
        return self.find(locator).text

    def get_texts(self, locator: Locator) -> list[str]:
        return [element.text for element in self.find_all(locator)]

    def is_present(self, locator: Locator, timeout: int = 3) -> bool:
        """Проверяет наличие элемента без исключения по таймауту."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def get_current_url(self) -> str:
        return self.driver.current_url
