"""Модуль 3: корзина — добавление/удаление, бейдж, persistence."""
from config import Product
from pages.all_products_page import AllProductsPage
from pages.cart_page import CartPage
from pages.product_card_page import InventoryItemPage


def test_add_products_from_catalog_updates_badge(inventory_page: AllProductsPage) -> None:
    inventory_page.add_to_cart(Product.BACKPACK)
    inventory_page.add_to_cart(Product.BOLT_T_SHIRT)

    assert inventory_page.cart.get_items_count() == 2, (
        f"Бейдж корзины должен показывать 2, показывает {inventory_page.cart.get_items_count()}"
    )
    assert not inventory_page.is_add_button_visible(Product.BACKPACK), (
        "Кнопка Add to cart должна смениться на Remove"
    )


def test_remove_product_from_catalog_clears_badge(inventory_page: AllProductsPage) -> None:
    inventory_page.add_to_cart(Product.BACKPACK)
    inventory_page.remove_from_cart(Product.BACKPACK)

    assert inventory_page.cart.get_items_count() == 0
    assert inventory_page.is_add_button_visible(Product.BACKPACK), (
        "Кнопка должна снова стать Add to cart"
    )


def test_add_to_cart_from_product_page(inventory_page: AllProductsPage, driver) -> None:
    inventory_page.open_product(Product.BIKE_LIGHT)

    item_page = InventoryItemPage(driver)
    item_page.add_to_cart()
    item_page.back_to_products()

    assert inventory_page.cart.get_items_count() == 1


def test_remove_from_product_page(inventory_page: AllProductsPage, driver) -> None:
    inventory_page.add_to_cart(Product.ONESIE)

    inventory_page.open_product(Product.ONESIE)
    item_page = InventoryItemPage(driver)
    item_page.remove_from_cart()
    item_page.back_to_products()

    assert inventory_page.cart.get_items_count() == 0


def test_cart_shows_added_products(inventory_page: AllProductsPage, driver) -> None:
    inventory_page.add_to_cart(Product.BACKPACK)
    inventory_page.add_to_cart(Product.ONESIE)

    inventory_page.cart.open()
    cart = CartPage(driver)

    assert cart.get_item_names() == ["Sauce Labs Backpack", "Sauce Labs Onesie"], (
        f"Неожиданный состав корзины: {cart.get_item_names()}"
    )


def test_remove_product_from_cart(inventory_page: AllProductsPage, driver) -> None:
    inventory_page.add_to_cart(Product.BACKPACK)

    inventory_page.cart.open()
    cart = CartPage(driver)
    cart.remove_item(Product.BACKPACK)

    assert cart.get_item_names() == [], "Товар должен быть удалён из корзины"
    assert cart.cart.get_items_count() == 0, "Бейдж корзины должен обнулиться"


def test_cart_badge_persists_after_refresh(inventory_page: AllProductsPage) -> None:
    inventory_page.add_to_cart(Product.FLEECE_JACKET)

    inventory_page.refresh()

    assert inventory_page.cart.get_items_count() == 1, (
        "Счётчик бейджа не сохраняется после перезагрузки страницы"
    )


def test_continue_shopping_returns_to_catalog(inventory_page: AllProductsPage, driver) -> None:
    inventory_page.add_to_cart(Product.BOLT_T_SHIRT)
    inventory_page.cart.open()

    CartPage(driver).continue_shopping()

    assert "inventory" in driver.current_url, "Continue Shopping должен вернуть в каталог"



def test_checkout_with_empty_cart_opens_step_one(inventory_page: AllProductsPage, driver) -> None:
    inventory_page.cart.open()
    CartPage(driver).checkout()

    # Фактическое поведение saucedemo: шаг 1 открывается даже с пустой корзиной
    assert "checkout-step-one" in driver.current_url, (
        f"Checkout при пустой корзине должен открыть шаг 1, URL: {driver.current_url}"
    )
