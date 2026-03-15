from unittest.mock import Mock

import pytest
from praktikum.ingredient import Ingredient


class TestBurger:

    def test_set_bun(self, burger, mock_bun):
        burger.set_buns(mock_bun)

        assert burger.bun == mock_bun

    def test_add_ingredient(self, burger, mock_ingredient):
        burger.add_ingredient(mock_ingredient)

        assert burger.ingredients == [mock_ingredient]

    def test_remove_ingredient(self, burger, mock_ingredient):
        burger.add_ingredient(mock_ingredient)
        burger.remove_ingredient(0)

        assert burger.ingredients == []

    def test_move_ingredient(self, burger):
        ingredient_1 = Mock(spec=Ingredient)
        ingredient_2 = Mock(spec=Ingredient)
        ingredient_3 = Mock(spec=Ingredient)

        burger.add_ingredient(ingredient_1)
        burger.add_ingredient(ingredient_2)
        burger.add_ingredient(ingredient_3)

        burger.move_ingredient(0, 2)

        assert burger.ingredients == [ingredient_2, ingredient_3, ingredient_1]

    @pytest.mark.parametrize(
        "ingredient_prices, expected_price",
        [
            ([], 300),
            ([100], 400),
            ([100, 150], 550),
        ]
    )
    def test_get_price(self, burger, mock_bun, ingredient_prices, expected_price):
        burger.set_buns(mock_bun)

        for price in ingredient_prices:
            ing = Mock(spec=Ingredient)
            ing.get_price.return_value = price
            burger.add_ingredient(ing)

        assert burger.get_price() == expected_price

    def test_get_receipt(self, burger, mock_bun, mock_ingredient):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)

        receipt = burger.get_receipt()

        expected_receipt = (
            f"(==== some bun ====)\n"
            "= sauce some ingredient =\n"
            "(==== some bun ====)\n\n"
            "Price: 500"
        )

        assert receipt == expected_receipt