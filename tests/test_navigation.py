"""Модуль 5: навигация — бургер-меню, Reset App State, футер."""
import pytest

from components.footer import SocialNetwork
from components.sidebar_accordion import AccordionSection
from config import Product
from pages.all_products_page import AllProductsPage


def test_burger_menu_opens_and_shows_sections(inventory_page: AllProductsPage) -> None:
    inventory_page.sidebar.open_menu()

    assert inventory_page.sidebar.is_section_visible(AccordionSection.ALL_ITEMS), (
        "Пункт All Items не отобразился в меню"
    )
    assert inventory_page.sidebar.is_section_visible(AccordionSection.LOGOUT)
    assert inventory_page.sidebar.is_section_visible(AccordionSection.RESET_APP_STATE)


def test_sidebar_all_items_returns_to_catalog(inventory_page: AllProductsPage, driver) -> None:
    inventory_page.sidebar.open_menu()
    inventory_page.sidebar.click_section(AccordionSection.ALL_ITEMS)

    assert "inventory" in driver.current_url, "All Items должен вести на каталог"


def test_reset_app_state_clears_cart(inventory_page: AllProductsPage) -> None:
    inventory_page.add_to_cart(Product.BACKPACK)

    inventory_page.sidebar.open_menu()
    inventory_page.sidebar.click_section(AccordionSection.RESET_APP_STATE)

    assert inventory_page.cart.get_items_count() == 0, (
        "Reset App State должен очищать корзину и бейдж"
    )
    assert inventory_page.get_current_url().endswith("/inventory.html")


@pytest.mark.parametrize(
    "network, expected_host",
    [
        pytest.param(SocialNetwork.X, "x.com", id="x"),
        pytest.param(SocialNetwork.FACEBOOK, "facebook.com", id="facebook"),
        pytest.param(SocialNetwork.LINKEDIN, "linkedin.com", id="linkedin"),
    ],
)
def test_footer_social_links_point_to_social_networks(
    inventory_page: AllProductsPage, network: SocialNetwork, expected_host: str
) -> None:
    href = inventory_page.footer.get_social_link_href(network)

    assert href is not None and expected_host in href, (
        f"Ссылка {network.value} ведёт не туда: {href}"
    )


def test_footer_is_visible_on_catalog(inventory_page: AllProductsPage) -> None:
    assert inventory_page.footer.is_visible(), "Футер не отображается на странице каталога"

