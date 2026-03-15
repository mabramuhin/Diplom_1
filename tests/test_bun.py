from tests.data import EXPECTED_BUN_NAME, EXPECTED_BUN_PRICE


class TestBun:
    def test_get_name(self, bun):
        assert bun.get_name() == EXPECTED_BUN_NAME

    def test_get_price(self, bun):
        assert bun.get_price() == EXPECTED_BUN_PRICE
