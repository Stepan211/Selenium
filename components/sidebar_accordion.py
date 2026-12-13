from enum import Enum
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class AccordionSection(str, Enum):
    ALL_ITEMS = "All Items"
    DYNAMIC_CATALOG = "Dynamic Catalog"
    ABOUT = "About"
    LOGOUT = "Logout"
    RESET_APP_STATE= "Reset App State"

class AccordionItems(str, Enum):
    LAZY_LOAD = "Lazy Load"
    SPINNER = "Spinner"
    SLIDER = "Slider"

class SidebarAccordion:
    OPEN_MENU_BUTTON=(By.ID, 'react-burger-menu-btn')
    CLOSE_MENU_BUTTON=(By.ID, 'react-burger-cross-btn')
    MENU_LINK_XPATH = "//nav//*[normalize-space()='{name}']"

def __init__(self, driver: WebDriver, timeout: int = 5):
    self.driver = driver
    self.wait = WebDriverWait(driver, timeout)

# Открывает аккордеон
def open_menu(self) -> None:
    self.wait.until(EC.element_to_be_clickable(self.OPEN_MENU_BUTTON)).click()

# Закрывает аккордеон
def close_menu(self) -> None:
    self.wait.until(EC.element_to_be_clickable(self.CLOSE_MENU_BUTTON)).click() 

# Открывает секцию
def click_section(self, section: AccordionSection) -> None:
    locator = (By.XPATH, self.MENU_LINK_XPATH.format(name=section.value))
    self.wait.until(EC.element_to_be_clickable(locator)).click()

# Открывает секцию и выбирает нужный раздел
def click_item(self, section: AccordionSection, item: AccordionItems) -> None:
    self.click_section(section)
    locator = (By.XPATH, self.MENU_LINK_XPATH.format(name=item.value))
    self.wait.until(EC.element_to_be_clickable(locator)).click()