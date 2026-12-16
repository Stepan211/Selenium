"""Футер приложения: соцссылки и видимость подвала."""
from enum import Enum

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

Locator = tuple[str, str]


class SocialNetwork(str, Enum):
    """Соцссылки футера: значения совпадают с data-test-атрибутами."""

    X = "social-x"
    FACEBOOK = "social-facebook"
    LINKEDIN = "social-linkedin"


class Footer:
    ROOT_LOCATOR: Locator = (By.CSS_SELECTOR, "[data-test='footer']")

    def __init__(self, driver: WebDriver, timeout: int = 5) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def is_visible(self) -> bool:
        try:
            self.wait.until(EC.visibility_of_element_located(self.ROOT_LOCATOR))
            return True
        except TimeoutException:
            return False

    def get_social_link_href(self, network: SocialNetwork) -> str:
        locator: Locator = (By.CSS_SELECTOR, f"[data-test='{network.value}']")
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.get_attribute("href")

    def scroll_to_element(self, locator: Locator) -> WebElement:
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        return element
