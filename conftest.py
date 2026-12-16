"""Общие фикстуры: драйвер, подготовленные страницы."""
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from config import BASE_URL, UserRole
from pages.all_products_page import AllProductsPage
from pages.login_page import LoginPage


def build_driver() -> webdriver.Chrome:
    """Chrome в headless-режиме с флагами, проверенными на Windows."""
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--window-size=1920,1080")
    return webdriver.Chrome(options=options)


@pytest.fixture
def driver():
    """Функциональный драйвер, независимый для каждого теста."""
    driver = build_driver()
    yield driver
    driver.quit()


@pytest.fixture
def login_page(driver) -> LoginPage:
    """Предусловие: открыта страница логина."""
    page = LoginPage(driver)
    page.open(BASE_URL)
    return page


@pytest.fixture
def inventory_page(driver, login_page) -> AllProductsPage:
    """Предусловие: выполнен вход под standard_user, открыт каталог."""
    login_page.login(UserRole.STANDARD)
    page = AllProductsPage(driver)
    page.find(AllProductsPage.PAGE_TITLE)
    return page
