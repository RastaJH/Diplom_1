import pytest
from unittest.mock import Mock
from praktikum.burger import Burger


@pytest.fixture
def burger():
    return Burger()


@pytest.fixture
def mock_bun():
    bun = Mock()
    bun.get_name.return_value = "Test Bun"
    bun.get_price.return_value = 100
    return bun


@pytest.fixture
def mock_ingredient():
    ingredient = Mock()
    ingredient.get_name.return_value = "Test Ingredient"
    ingredient.get_type.return_value = "filling"
    ingredient.get_price.return_value = 50
    return ingredient


@pytest.fixture
def mock_ingredients():
    ingredients = []
    for i in range(3):
        ing = Mock()
        ing.get_name.return_value = f"Ingredient {i}"
        ing.get_type.return_value = "filling"
        ing.get_price.return_value = 10 + i * 10
        ingredients.append(ing)
    return ingredients