"""Конфигурация и тестовые данные для приложения Swag Labs (saucedemo.com).

Здесь собираются все URL, credentials и доменные перечисления, чтобы
Page Objects и тесты не зависели от хардкода.
"""
from enum import Enum

BASE_URL: str = "https://www.saucedemo.com"
DEFAULT_PASSWORD: str = "secret_sauce"
DEFAULT_TIMEOUT: int = 10

# Ожидаемый курсовой налог для проверки математики Checkout
TAX_RATE: float = 0.08


class UserRole(str, Enum):
    """Встроенные тестовые пользователи Swag Labs."""

    STANDARD = "standard_user"
    LOCKED_OUT = "locked_out_user"
    PROBLEM = "problem_user"
    PERFORMANCE_GLITCH = "performance_glitch_user"
    ERROR = "error_user"
    VISUAL = "visual_user"


# Роли, под которыми вход ожидается успешным
LOGINABLE_ROLES: tuple[UserRole, ...] = (
    UserRole.STANDARD,
    UserRole.PROBLEM,
    UserRole.PERFORMANCE_GLITCH,
    UserRole.ERROR,
    UserRole.VISUAL,
)


class Product(Enum):
    """Товары каталога: slug для data-test-локаторов и отображаемое имя."""

    BACKPACK = ("sauce-labs-backpack", "Sauce Labs Backpack")
    BIKE_LIGHT = ("sauce-labs-bike-light", "Sauce Labs Bike Light")
    BOLT_T_SHIRT = ("sauce-labs-bolt-t-shirt", "Sauce Labs Bolt T-Shirt")
    FLEECE_JACKET = ("sauce-labs-fleece-jacket", "Sauce Labs Fleece Jacket")
    ONESIE = ("sauce-labs-onesie", "Sauce Labs Onesie")
    RED_T_SHIRT = ("test.allthethings()-t-shirt-(red)", "Test.allTheThings() T-Shirt (Red)")

    def __init__(self, slug: str, title: str) -> None:
        self.slug = slug
        self.title = title
