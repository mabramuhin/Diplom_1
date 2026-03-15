from tests.data import EXPECTED_INGREDIENT_TYPE, EXPECTED_INGREDIENT_NAME, EXPECTED_INGREDIENT_PRICE


class TestIngredient:
    def test_get_type(self, ingredient):
        assert ingredient.get_type() == EXPECTED_INGREDIENT_TYPE

    def test_get_name(self, ingredient):
        assert ingredient.get_name() == EXPECTED_INGREDIENT_NAME

    def test_get_price(self, ingredient):
        assert ingredient.get_price() == EXPECTED_INGREDIENT_PRICE
