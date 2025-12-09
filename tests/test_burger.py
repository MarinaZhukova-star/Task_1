import pytest
from unittest.mock import Mock
from praktikum.burger import Burger
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING
from praktikum.ingredient import Ingredient
from data import mock_bun_price, mock_ingredient_price



class TestBurger:

    @pytest.mark.parametrize('bun_name', ['Флюоресцентная булка R2-D3', 'Краторная булка N-200i'])
    def test_set_buns(self, bun_name):
        burger = Burger()
        assert burger.bun == burger.set_buns(bun_name)

    @pytest.mark.parametrize('ingredient', ['Соус с шипами Антарианского плоскоходца', 'Говяжий метеорит (отбивная)'])
    def test_add_ingredient(self, ingredient):
        burger = Burger()
        burger.add_ingredient(ingredient)
        assert burger.ingredients == [ingredient]

    @pytest.mark.parametrize('ingredient_type', [INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING])
    def test_remove_ingredient(self, ingredient_type):
        burger = Burger()
        ingredient = Ingredient(ingredient_type, 'Соус с шипами Антарианского плоскоходца', 'Говяжий метеорит (отбивная)')
        burger.add_ingredient(ingredient)
        index_ingredient = burger.ingredients.index(ingredient)
        burger.remove_ingredient(index_ingredient)
        assert burger.ingredients == []

    @pytest.mark.parametrize('ingredient_type', [INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING])
    def test_move_ingredient(self, ingredient_type):
        burger = Burger()
        first_ingredient = Ingredient(ingredient_type, 'Соус с шипами Антарианского плоскоходца', 88)
        second_ingredient = Ingredient(ingredient_type, 'Соус традиционный галактический', 15)
        burger.add_ingredient(first_ingredient)
        burger.add_ingredient(second_ingredient)
        burger.move_ingredient(0, 1)
        assert burger.ingredients.index(first_ingredient) == 1

    def test_get_price(self):
        burger = Burger()
        mock_bun = Mock()
        mock_ingredient = Mock()
        mock_bun.get_price.return_value = mock_bun_price
        mock_ingredient.get_price.return_value = mock_ingredient_price
        burger.bun = mock_bun
        burger.ingredients = [mock_ingredient]
        assert burger.get_price() == mock_bun_price * 2 + mock_ingredient_price