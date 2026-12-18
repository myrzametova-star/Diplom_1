from unittest.mock import Mock
import pytest
from praktikum.burger import Burger


class TestBurger:

    def test_init_burger_empty_bun_and_ingredients(self):
        burger = Burger()
        assert burger.bun is None
        assert burger.ingredients == []

    def test_set_buns_sets_bun_correctly(self):
        burger = Burger()
        mock_bun = Mock()
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    def test_add_ingredient_appends_to_list(self):
        burger = Burger()
        mock_ingredient = Mock()
        burger.add_ingredient(mock_ingredient)
        assert burger.ingredients == [mock_ingredient]

    def test_remove_ingredient_deletes_by_index(self):
        burger = Burger()
        mock_ing_1 = Mock()
        mock_ing_2 = Mock()
        burger.add_ingredient(mock_ing_1)
        burger.add_ingredient(mock_ing_2)

        burger.remove_ingredient(0)
        assert burger.ingredients == [mock_ing_2]

    def test_move_ingredient_changes_order(self):
        burger = Burger()
        mock_ing_1 = Mock()
        mock_ing_2 = Mock()
        mock_ing_3 = Mock()
        burger.add_ingredient(mock_ing_1)
        burger.add_ingredient(mock_ing_2)
        burger.add_ingredient(mock_ing_3)

        burger.move_ingredient(0, 2)
        assert burger.ingredients == [mock_ing_2, mock_ing_3, mock_ing_1]

    @pytest.mark.parametrize(
        'bun_price, ingredient_prices, expected_total',
        [
            (100, [], 200),
            (100, [50], 250),
            (150.5, [20.5, 30.0, 49.5], 401.0),
        ]
    )
    def test_get_price_calculates_total_correctly(self, bun_price, ingredient_prices, expected_total):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_price.return_value = bun_price
        burger.set_buns(mock_bun)

        for price in ingredient_prices:
            mock_ing = Mock()
            mock_ing.get_price.return_value = price
            burger.add_ingredient(mock_ing)

        assert burger.get_price() == expected_total

    def test_get_receipt_formats_output_correctly(self):
        burger = Burger()

        mock_bun = Mock()
        mock_bun.get_name.return_value = 'black bun'
        mock_bun.get_price.return_value = 100
        burger.set_buns(mock_bun)

        mock_sauce = Mock()
        mock_sauce.get_type.return_value = 'SAUCE'
        mock_sauce.get_name.return_value = 'hot sauce'
        mock_sauce.get_price.return_value = 100

        mock_filling = Mock()
        mock_filling.get_type.return_value = 'FILLING'
        mock_filling.get_name.return_value = 'cutlet'
        mock_filling.get_price.return_value = 200

        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)

        expected_receipt = (
            '(==== black bun ====)\n'
            '= sauce hot sauce =\n'
            '= filling cutlet =\n'
            '(==== black bun ====)\n'
            '\n'
            'Price: 500'
        )
        assert burger.get_receipt() == expected_receipt

