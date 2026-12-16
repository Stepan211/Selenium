"""Бургер-меню (sidebar) приложения Swag Labs."""
from enum import Enum

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

Locator = tuple[str, str]


class AccordionSection(str, Enum):
    ALL_ITEMS = "All Items"
    DYNAMIC_CATALOG = "Dynamic Catalog"
    ABOUT = "About"
    LOGOUT = "Logout"
    RESET_APP_STATE = "Reset App State"


class AccordionItems(str, Enum):
    LAZY_LOAD = "Lazy Load"
    SPINNER = "Spinner"
    SLIDER = "Slider"


class SidebarAccordion:
    OPEN_MENU_BUTTON: Locator = (By.ID, "react-burger-menu-btn")
    CLOSE_MENU_BUTTON: Locator = (By.ID, "react-burger-cross-btn")
    MENU_LINK_XPATH = "//nav//*[(self::a or self::span)][normalize-space()='{name}']"

    def __init__(self, driver: WebDriver, timeout: int = 5) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open_menu(self) -> None:
        self.wait.until(EC.element_to_be_clickable(self.OPEN_MENU_BUTTON)).click()

    def close_menu(self) -> None:
        self.wait.until(EC.element_to_be_clickable(self.CLOSE_MENU_BUTTON)).click()

    def click_section(self, section: AccordionSection) -> None:
        locator: Locator = (
            By.XPATH,
            self.MENU_LINK_XPATH.format(name=section.value),
        )
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def is_section_visible(self, section: AccordionSection, timeout: int = 2) -> bool:
        locator: Locator = (
            By.XPATH,
            self.MENU_LINK_XPATH.format(name=section.value),
        )
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def click_item(self, section: AccordionSection, item: AccordionItems) -> None:
        """Клик по подразделу раскрывающегося раздела (Dynamic Catalog)."""
        self.click_section(section)
        locator: Locator = (
            By.XPATH,
            self.MENU_LINK_XPATH.format(name=item.value),
        )
        self.wait.until(EC.element_to_be_clickable(locator)).click()
