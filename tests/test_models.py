import pytest

from src.main import Category, Product


@pytest.fixture(autouse=True)
def reset_counters():
    """Сброс счётчиков перед каждым тестом."""
    Category.category_count = 0
    Category.product_count = 0
    yield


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
    assert category.products == [product]


def test_category_without_products():
    category = Category("Пустая категория", "Описание")
    assert category.products == []


def test_category_count():
    Category("Категория 1", "Описание")
    Category("Категория 2", "Описание")
    assert Category.category_count == 2


def test_product_count():
    p1 = Product("Товар 1", "Описание", 100, 1)
    p2 = Product("Товар 2", "Описание", 200, 2)
    Category("Категория", "Описание", [p1, p2])
    assert Category.product_count == 2
