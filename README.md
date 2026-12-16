<div align="center">

# 🛒 Selena — автотесты Swag Labs

**UI-автотесты для [saucedemo.com](https://www.saucedemo.com) на Python + Selenium + Pytest**
Чистый Page Object Model · явные ожидания · независимые тесты · headless-прогон

![Python](https://img.shields.io/badge/Python-3.15-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-4.54-43B02A?style=for-the-badge&logo=selenium&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-9.2-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![Tests](https://img.shields.io/badge/tests-44%20passed-brightgreen?style=for-the-badge&logo=checkmarx&logoColor=white)

</div>

---

## 📖 О проекте

Учебный e-commerce проект **Swag Labs** автоматизирован по модулям полного цикла:
авторизация (все 6 встроенных ролей), каталог с сортировкой, корзина, сквозной
checkout с проверкой математики налога (8%), навигация и UI.

Каждый тест — атомарная бизнес-проверка: локаторы и работа с драйвером полностью
инкапсулированы в Page Objects, тесты читаются как сценарии из чек-листа QA.

---

## 🏗 Архитектура

```mermaid
flowchart TD
    T[tests/<br/>test_login · test_inventory<br/>test_cart · test_checkout · test_navigation]
    C[conftest.py<br/>фикстуры: driver · login_page · inventory_page]
    CFG[config.py<br/>BASE_URL · роли · товары · TAX_RATE]
    P[pages/<br/>LoginPage · AllProductsPage · InventoryItemPage<br/>CartPage · Checkout 1/2/3]
    B[BasePage<br/>click · type_text · get_text<br/>wait · is_present · refresh]
    COMP[components/<br/>CartWidget · Footer · SidebarAccordion]
    D[🌐 Chrome headless<br/>saucedemo.com]

    T --> C
    T --> P
    T --> CFG
    C --> P
    C --> CFG
    P -- наследуют --> B
    B -- содержит --> COMP
    P --> D
    COMP --> D
```

**Поток выполнения теста:**

```
фикстура (driver → login → предусловие)
        │
        ▼
   тест (бизнес-сценарий)
        │  вызывает только методы Page Object
        ▼
   Page Object (локаторы + ожидания)  ──►  components (общие виджеты)
        │
        ▼
   assert с понятным сообщением об ошибке
```

### Ключевые принципы

| Принцип | Реализация |
|---|---|
| 🎯 Чистый POM | В тестах нет ни одного `find_element` — только вызовы страниц |
| ⏳ Явные ожидания | `WebDriverWait` + `expected_conditions` везде, ноль `time.sleep()` |
| 🏷 Надёжные локаторы | Приоритет: `data-test` → ID → лаконичный CSS |
| 🧩 Инкапсуляция | Общий код в `BasePage`, переиспользуемое — в `components/` |
| 🔒 Независимость | Каждый тест со своим драйвером; предусловия — фикстуры |
| 📦 Тест-данные | URL/credentials/товары — только в `config.py` |
| ✅ Типизация | Type hints во всех методах, PEP 8 |

---

## 📁 Структура проекта

```text
Selenium/
├── config.py                      # ⚙️ един источник тестовых данных
├── conftest.py                    # 🎬 фикстуры: driver, login_page, inventory_page
├── pytest.ini                     # testpaths = tests
├── requirements.txt
│
├── components/                    # 🔁 переиспользуемые виджеты шапки/подвала
│   ├── cart_widget.py             #    иконка корзины + бейдж количества
│   ├── footer.py                  #    соцссылки (X / Facebook / LinkedIn)
│   └── sidebar_accordion.py       #    бургер-меню
│
├── pages/                         # 📄 Page Objects (наследуют BasePage)
│   ├── base_page.py               #    обёртки: click, type_text, get_text, is_present…
│   ├── login_page.py              #    /               — форма входа
│   ├── all_products_page.py       #    /inventory.html — каталог + сортировка
│   ├── product_card_page.py       #    детали товара
│   ├── cart_page.py               #    /cart.html      — корзина
│   ├── checkout_step_one_page.py  #    /checkout-step-one.html — данные покупателя
│   ├── checkout_step_two_page.py  #    /checkout-step-two.html — сводка + суммы
│   └── checkout_complete_page.py  #    /checkout-complete.html — подтверждение
│
└── tests/                         # 🧪 44 теста в 5 модулях
    ├── test_login.py              #    15: роли, валидация, redirect без сессии, logout
    ├── test_inventory.py          #     6: карточки, 4 сортировки, детали товара
    ├── test_cart.py               #     9: добавление/удаление, бейдж, F5, empty cart
    ├── test_checkout.py           #     7: e2e-заказ, налог 8%, валидация, отмена
    └── test_navigation.py         #     7: бургер-меню, Reset App State, футер
```

---

## 🧪 Покрытие чек-листа

| Модуль | Позитив | Негатив / валидация | Граничные | Безопасность / состояние |
|---|---|---|---|---|
| **Авторизация** | вход 5 ролей (parametrize) | locked_out, пустые поля, невалидная пара | — | 5 protected-URL → редирект, logout |
| **Каталог** | 6 карточек, детали товара | — | все 4 сортировки | — |
| **Корзина** | add/remove из каталога и карточки, состав | — | empty-cart checkout, F5 | persistence бейджа |
| **Checkout** | e2e: заказ → «Thank you!» | 4 кейса пустых полей | налог = 8%, total = subtotal + tax | отмена с шагов 1 и 2 |
| **Навигация/UI** | бургер-меню, Reset App State | — | — | 3 соцссылки футера |

### Матрица ролей

| Роль | Ожидаемое поведение | Проверка |
|---|---|---|
| `standard_user` | успешный вход | ✅ e2e через фикстуру `inventory_page` |
| `problem_user` | вход + известные UI-баги | ✅ smoke-вход |
| `performance_glitch_user` | вход с задержкой | ✅ вход |
| `error_user` | вход + баги оформления | ✅ вход |
| `visual_user` | вход + визуальные расхождения | ✅ вход |
| `locked_out_user` | вход заблокирован | ✅ точный текст ошибки |

---

## 🚀 Быстрый старт

```powershell
# 1. Клонировать и перейти в проект
cd Selenium

# 2. Создать окружение (если ещё нет)
python -m venv venv
venv\Scripts\pip install -r requirements.txt

# 3. Запустить все тесты
venv\Scripts\python -m pytest

# Полезные варианты
venv\Scripts\python -m pytest -v                          # подробный вывод
venv\Scripts\python -m pytest tests/test_checkout.py      # один модуль
venv\Scripts\python -m pytest -k "sort"                   # по ключевому слову
venv\Scripts\python -m pytest --collect-only -q           # список тестов без запуска
```

> 💻 Chrome должен быть установлен. Selenium Manager сам подберёт
> совместимый chromedriver — ничего скачивать не нужно.

### ⚠️ Особенности запуска на Windows + Chrome 159

Драйвер намеренно запускается с флагами:

```python
options.add_argument("--headless=new")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--window-size=1920,1080")
```

- Без `--no-sandbox` рендерер падает с `tab crashed` в ряде окружений.
- `--disable-dev-shm-usage` (флаг для Linux/CI) **ломает** Chrome на Windows — не добавляйте его.
- Для отладки вручную раскомментируйте headless-флаг в `conftest.py` — браузер откроется видимым.

---

## 🔍 Зафиксированные особенности saucedemo

Реальное поведение сайта зафиксировано в тестах и может отличаться от устаревших чек-листов:

| Ожидание «по старым чек-листам» | Реальность 2026 |
|---|---|
| Checkout с пустой корзиной блокируется | Открывает шаг 1 |
| Cancel на шаге 2 возвращает в корзину | Возвращает в **каталог** |
| Twitter в футере | Заменён на **X** (`data-test="social-x"`, x.com) |
| Футер на всех страницах | На странице логина футера **нет** |
| ID кнопок уникальны | `add-to-cart` дублируется → используются `data-test="add-to-cart-<slug>"` |

---

## ➕ Как добавить тест

1. **Нужен новый локатор?** — добавьте его как константу в соответствующую Page Object.
2. **Нужны тест-данные (роль, товар, URL)?** — только в `config.py`.
3. **Нужно предусловие (логин, корзина)?** — фикстура в `conftest.py`, не в теле теста.
4. **Пишите тест** — вызовы только методов страниц, `assert` с внятным сообщением:

```python
def test_sort_by_price_low_to_high(inventory_page: AllProductsPage) -> None:
    inventory_page.sort_by(SortOption.PRICE_LOW_HIGH)

    prices = inventory_page.get_prices()
    assert prices == sorted(prices), f"Сортировка не сработала: {prices}"
```

---

<div align="center">

**Учебный проект по автоматизации тестирования · Selenium 4 + Pytest**

*44 теста · 5 модулей · 0 `time.sleep()` · 0 локаторов вне POM*

</div>
