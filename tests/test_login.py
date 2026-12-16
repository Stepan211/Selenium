"""Модуль 1: авторизация и управление сессией."""
import pytest

from components.sidebar_accordion import AccordionSection
from config import BASE_URL, DEFAULT_PASSWORD, LOGINABLE_ROLES, UserRole
from pages.all_products_page import AllProductsPage
from pages.login_page import LoginPage

PROTECTED_PAGES = [
    "inventory.html",
    "cart.html",
    "checkout-step-one.html",
    "checkout-step-two.html",
    "checkout-complete.html",
]


@pytest.mark.parametrize("user", LOGINABLE_ROLES, ids=lambda role: role.value)
def test_valid_login_opens_catalog(user: UserRole, login_page: LoginPage, driver) -> None:
    login_page.login(user)

    inventory = AllProductsPage(driver)
    assert inventory.get_current_url().endswith("/inventory.html"), (
        f"Пользователь {user.value} не попал в каталог: {inventory.get_current_url()}"
    )
    assert inventory.get_page_title() == "Products"


def test_locked_out_user_is_blocked(login_page: LoginPage) -> None:
    login_page.login(UserRole.LOCKED_OUT)

    assert "locked out" in login_page.get_error_text().lower()


def test_empty_username_shows_error(login_page: LoginPage) -> None:
    login_page.enter_username("")
    login_page.enter_password(DEFAULT_PASSWORD)
    login_page.click_login()

    assert "Username is required" in login_page.get_error_text()


def test_empty_password_shows_error(login_page: LoginPage) -> None:
    login_page.enter_username(UserRole.STANDARD.value)
    login_page.enter_password("")
    login_page.click_login()

    assert "Password is required" in login_page.get_error_text()


def test_invalid_credentials_show_match_error(login_page: LoginPage) -> None:
    login_page.enter_username("no_such_user")
    login_page.enter_password("wrong_password")
    login_page.click_login()

    assert "do not match any user" in login_page.get_error_text()


@pytest.mark.parametrize("protected_page", PROTECTED_PAGES)
def test_protected_page_redirects_without_session(protected_page: str, driver) -> None:
    driver.get(f"{BASE_URL}/{protected_page}")

    assert driver.current_url.rstrip("/") == BASE_URL.rstrip("/"), (
        f"Страница {protected_page} открыта без авторизации: {driver.current_url}"
    )


def test_logout_returns_to_login_page(login_page: LoginPage, driver) -> None:
    login_page.login(UserRole.STANDARD)

    inventory = AllProductsPage(driver)
    inventory.sidebar.open_menu()
    inventory.sidebar.click_section(AccordionSection.LOGOUT)

    assert driver.current_url.rstrip("/") == BASE_URL.rstrip("/"), (
        f"После logout не выполнен редирект на логин: {driver.current_url}"
    )
    assert login_page.find(LoginPage.USERNAME_INPUT).is_displayed()
