from praktikum.bun import Bun
from data import BUN_NAME, BUN_PRICE


class TestBun:

    def test_bun_name_price_true(self):
        bun = Bun(BUN_NAME, BUN_PRICE)
        assert bun.name == 'Флюоресцентная булка R2-D3' and bun.price == 988

    def test_get_bun_name_true(self):
        bun = Bun(BUN_NAME, BUN_PRICE)
        assert bun.get_name() == 'Флюоресцентная булка R2-D3'

    def test_get_bun_price_true(self):
        bun = Bun(BUN_NAME, BUN_PRICE)
        assert bun.get_price() == 988