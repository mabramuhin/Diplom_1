class TestDatabase:
    def test_available_buns(self, database):
        buns = database.available_buns()

        assert isinstance(buns, list)
        assert len(buns) > 0

    def test_available_ingredients(self, database):
        ingredients = database.available_ingredients()

        assert isinstance(ingredients, list)
        assert len(ingredients) > 0
