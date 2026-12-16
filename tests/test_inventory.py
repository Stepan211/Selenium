"""Модуль 2: каталог товаров и сортировка."""
import pytest

from config import Product
from pages.all_products_page import AllProductsPage, SortOption
from pages.product_card_page import InventoryItemPage


def test_catalog_displays_six_products(inventory_page: AllProductsPage) -> None:
    names = inventory_page.get_product_names()
    prices = inventory_page.get_prices()

    assert len(names) == 6, f"Ожидалось 6 товаров, найдено {len(names)}: {names}"
    assert all(price > 0 for price in prices), f"Есть невалидная цена: {prices}"


def test_sort_by_name_ascending(inventory_page: AllProductsPage) -> None:
    inventory_page.sort_by(SortOption.NAME_ASC)

    names = inventory_page.get_product_names()
    assert names == sorted(names), f"Сортировка Name (A to Z) не сработала: {names}"


def test_sort_by_name_descending(inventory_page: AllProductsPage) -> None:
    inventory_page.sort_by(SortOption.NAME_DESC)

    names = inventory_page.get_product_names()
    assert names == sorted(names, reverse=True), (
        f"Сортировка Name (Z to A) не сработала: {names}"
    )


def test_sort_by_price_low_to_high(inventory_page: AllProductsPage) -> None:
    inventory_page.sort_by(SortOption.PRICE_LOW_HIGH)

    prices = inventory_page.get_prices()
    assert prices == sorted(prices), f"Сортировка Price (low to high) не сработала: {prices}"


def test_sort_by_price_high_to_low(inventory_page: AllProductsPage) -> None:
    inventory_page.sort_by(SortOption.PRICE_HIGH_LOW)

    prices = inventory_page.get_prices()
    assert prices == sorted(prices, reverse=True), (
        f"Сортировка Price (high to low) не сработала: {prices}"
    )


def test_open_product_details_and_return(inventory_page: AllProductsPage, driver) -> None:
    inventory_page.open_product(Product.BACKPACK)

    item_page = InventoryItemPage(driver)
    assert item_page.get_item_name() == Product.BACKPACK.title
    assert item_page.get_item_price() == pytest.approx(29.99), (
        f"Неожиданная цена товара: {item_page.get_item_price()}"
    )

    item_page.back_to_products()
    assert inventory_page.get_current_url().endswith("/inventory.html")
