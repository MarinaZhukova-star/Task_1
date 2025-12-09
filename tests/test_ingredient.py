import pytest
from praktikum.ingredient import Ingredient

class TestIngredient:
    @pytest.mark.parametrize("type, name, price", [
            ("Соус", "Традиционный галактический", 15),
            ("Начинка", "Говяжий метеорит (отбивная)", 3000),
        ])
    def test_ingredients(self, type, name, price):
        ingredient = Ingredient(type, name, price)
        assert ingredient.get_name() == name
        assert ingredient.get_type() == type
        assert ingredient.get_price() == price



