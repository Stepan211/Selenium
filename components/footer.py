from enum import Enum
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC


class SocialNetwork(str, Enum):
    TWITTER = 'Twitter'
    FACEBOOK = 'Facebook'
    LINKEDIN = 'LinkedIn'

class Footer:
    ROOT_LOCATOR = (By.TAG_NAME, "footer")
    SOCIAL_LINK_XPATH = "//footer//a[normalize-space()='{name}']"

def __init__(self, driver: WebDriver, timeout: int = 5):
    self.driver = driver
    self.wait = WebDriverWait(driver,   timeout)

def is_visible(self) -> bool:
    return self.wait.until(EC.visibility_of_element_located(self.ROOT_LOCATOR)).is_displayed()

def get_social_link_href(self, network: SocialNetwork) -> str:
    locator = (By.XPATH, self.SOCIAL_LINK_XPATH.format(name=network.value))
    element = self.wait.until(EC.visibility_of_element_located(locator))
    return element.get_attribute("href") 

def scroll_to_elemnt(self, locator: tuple[str, str]) -> WebElement:
    element = self.wait.until(EC.presence_of_element_located(locator))
    self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    return element