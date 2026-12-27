import pytest

from src.main import Category, Product


@pytest.fixture(autouse=True)
def reset_counters():
    """Сброс счётчиков перед каждым тестом."""
    Category.category_count = 0
    Category.product_count = 0
    yield


# --- Тесты из ДЗ 14.1 (обновлённые) ---

def test_product_init():
    product = Product("Товар", "Описание", 100.5, 10)
    assert product.name == "Товар"
    assert product.description == "Описание"
    assert product.price == 100.5
    assert product.quantity == 10


def test_category_init():
    product = Product("Товар", "Описание", 100.5, 10)
    category = Category("Категория", "Описание категории", [product])
    assert category.name == "Категория"
    assert category.description == "Описание категории"
    # Геттер products теперь возвращает строку
    assert "Товар" in category.products
    assert "100.5 руб." in category.products
    assert "Остаток: 10 шт." in category.products


def test_category_without_products():
    category = Category("Пустая категория", "Описание")
    assert category.products == ""


def test_category_count():
    Category("Категория 1", "Описание")
    Category("Категория 2", "Описание")
    assert Category.category_count == 2


def test_product_count():
    p1 = Product("Товар 1", "Описание", 100, 1)
    p2 = Product("Товар 2", "Описание", 200, 2)
    Category("Категория", "Описание", [p1, p2])
    assert Category.product_count == 2


# --- Новые тесты для ДЗ 14.2 ---

def test_add_product():
    category = Category("Категория", "Описание")
    product = Product("Товар", "Описание", 100.0, 1)
    category.add_product(product)
    assert "Товар" in category.products
    assert "100.0 руб." in category.products
    assert "Остаток: 1 шт." in category.products


def test_add_product_increases_product_count():
    category = Category("Категория", "Описание")
    category.add_product(Product("Т1", "О", 10.0, 1))
    category.add_product(Product("Т2", "О", 20.0, 2))
    assert Category.product_count == 2


def test_products_getter_template():
    product = Product("Яблоко", "Фрукт", 80.0, 15)
    category = Category("Фрукты", "Описание", [product])
    expected = "Яблоко, 80.0 руб. Остаток: 15 шт.\n"
    assert category.products == expected


def test_price_setter_positive():
    product = Product("Товар", "Описание", 100.0, 1)
    product.price = 200.0
    assert product.price == 200.0


def test_price_setter_zero(capsys):
    product = Product("Товар", "Описание", 100.0, 1)
    product.price = 0
    assert product.price == 100.0
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out


def test_price_setter_negative(capsys):
    product = Product("Товар", "Описание", 100.0, 1)
    product.price = -50
    assert product.price == 100.0
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out


def test_new_product():
    data = {
        "name": "Ноутбук",
        "description": "Для работы",
        "price": 50000.0,
        "quantity": 2,
    }
    product = Product.new_product(data)
    assert product.name == "Ноутбук"
    assert product.description == "Для работы"
    assert product.price == 50000.0
    assert product.quantity == 2
