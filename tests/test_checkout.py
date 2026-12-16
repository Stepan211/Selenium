"""Модуль 4: сквозной Checkout — валидация, математика, завершение, отмена."""
import pytest

from config import Product, TAX_RATE
from pages.all_products_page import AllProductsPage
from pages.cart_page import CartPage
from pages.checkout_complete_page import CheckoutCompletePage
from pages.checkout_step_one_page import CheckoutOnePage
from pages.checkout_step_two_page import CheckoutTwoPage

CUSTOMER_INFO = ("Ivan", "Petrov", "123456")


@pytest.fixture
def checkout_one_page(inventory_page: AllProductsPage, driver) -> CheckoutOnePage:
    """Предусловие: бэкпэк в корзине, открыт шаг 1 checkout."""
    inventory_page.add_to_cart(Product.BACKPACK)
    inventory_page.cart.open()
    CartPage(driver).checkout()
    return CheckoutOnePage(driver)


def test_checkout_completes_order_with_correct_total(checkout_one_page: CheckoutOnePage, driver) -> None:
    checkout_one_page.fill_customer_info(*CUSTOMER_INFO)
    checkout_one_page.continue_click()

    step_two = CheckoutTwoPage(driver)
    item_total = step_two.get_item_total()
    tax = step_two.get_tax_amount()

    assert tax == pytest.approx(item_total * TAX_RATE, abs=0.01), (
        f"Налог {tax} не равен 8% от {item_total}"
    )
    assert step_two.get_total_amount() == pytest.approx(item_total + tax, abs=0.01), (
        f"Итог {step_two.get_total_amount()} != {item_total} + {tax}"
    )

    step_two.finish_click()

    complete = CheckoutCompletePage(driver)
    assert complete.get_header_text() == "Thank you for your order!"

    complete.back_home()
    inventory = AllProductsPage(driver)
    assert inventory.cart.get_items_count() == 0, "После заказа корзина должна быть пуста"


@pytest.mark.parametrize(
    "first_name, last_name, postal_code, expected_error",
    [
        pytest.param("", "Petrov", "123456", "Error: First Name is required", id="empty_first_name"),
        pytest.param("Ivan", "", "123456", "Error: Last Name is required", id="empty_last_name"),
        pytest.param("Ivan", "Petrov", "", "Error: Postal Code is required", id="empty_postal_code"),
        pytest.param("", "", "", "Error: First Name is required", id="all_empty"),
    ],
)
def test_checkout_validates_customer_fields(
    checkout_one_page: CheckoutOnePage,
    first_name: str,
    last_name: str,
    postal_code: str,
    expected_error: str,
) -> None:
    checkout_one_page.fill_customer_info(first_name, last_name, postal_code)
    checkout_one_page.continue_click()

    assert expected_error in checkout_one_page.get_error_text()


def test_cancel_checkout_from_step_one_keeps_cart(checkout_one_page: CheckoutOnePage, driver) -> None:
    checkout_one_page.fill_customer_info(*CUSTOMER_INFO)
    checkout_one_page.cancel_click()

    assert "cart" in driver.current_url, "Cancel должен вернуть в корзину"
    cart = CartPage(driver)
    assert cart.get_item_names() == ["Sauce Labs Backpack"], "Корзина не должна очищаться при отмене"


def test_cancel_checkout_from_step_two_returns_to_catalog(checkout_one_page: CheckoutOnePage, driver) -> None:
    checkout_one_page.fill_customer_info(*CUSTOMER_INFO)
    checkout_one_page.continue_click()

    CheckoutTwoPage(driver).cancel_click()

    # Фактическое поведение saucedemo: Cancel на шаге 2 ведёт в каталог
    assert "inventory" in driver.current_url, (
        f"Cancel на шаге 2 должен вернуть в каталог, URL: {driver.current_url}"
    )

