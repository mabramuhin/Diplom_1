from unittest.mock import Mock
import pytest
from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.database import Database
from praktikum.ingredient import Ingredient
from tests.data import EXPECTED_BUN_NAME, EXPECTED_BUN_PRICE, EXPECTED_INGREDIENT_TYPE, EXPECTED_INGREDIENT_NAME, \
    EXPECTED_INGREDIENT_PRICE


@pytest.fixture
def bun():
    return Bun(EXPECTED_BUN_NAME, EXPECTED_BUN_PRICE)

@pytest.fixture
def ingredient():
    return Ingredient(EXPECTED_INGREDIENT_TYPE, EXPECTED_INGREDIENT_NAME, EXPECTED_INGREDIENT_PRICE)

@pytest.fixture
def database():
    return Database()

@pytest.fixture
def burger():
    return Burger()

@pytest.fixture
def mock_bun():
    mock_bun = Mock(spec=Bun)
    mock_bun.get_name.return_value = EXPECTED_BUN_NAME
    mock_bun.get_price.return_value = EXPECTED_BUN_PRICE

    return mock_bun

@pytest.fixture
def mock_ingredient():
    mock_ingredient = Mock(spec=Ingredient)
    mock_ingredient.get_name.return_value = EXPECTED_INGREDIENT_NAME
    mock_ingredient.get_price.return_value = EXPECTED_INGREDIENT_PRICE
    mock_ingredient.get_type.return_value = EXPECTED_INGREDIENT_TYPE

    return mock_ingredient
