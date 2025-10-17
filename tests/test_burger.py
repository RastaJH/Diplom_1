import pytest
from unittest.mock import Mock


class TestBurger:
    
    def test_set_buns_sets_bun(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    @pytest.mark.parametrize("ingredient_index", [0, 1, 2])
    def test_add_ingredient_appends_to_list(self, burger, ingredient_index, mock_ingredient):
        burger.add_ingredient(mock_ingredient)
        assert mock_ingredient in burger.ingredients

    def test_remove_ingredient_removes_correct_item(self, burger, mock_ingredients):
        for ing in mock_ingredients:
            burger.add_ingredient(ing)
        
        burger.remove_ingredient(1)
        assert mock_ingredients[1] not in burger.ingredients
        assert len(burger.ingredients) == 2

    @pytest.mark.parametrize("invalid_index", [5, 100])
    def test_remove_ingredient_with_invalid_index_raises(self, burger, invalid_index, mock_ingredient):
        burger.add_ingredient(mock_ingredient)
        with pytest.raises(IndexError):
            burger.remove_ingredient(invalid_index)
        assert burger.ingredients == [mock_ingredient]

    def test_remove_ingredient_with_negative_index(self, burger, mock_ingredients):
        for ing in mock_ingredients[:2]:
            burger.add_ingredient(ing)
        
        burger.remove_ingredient(-1)
        assert mock_ingredients[1] not in burger.ingredients
        assert burger.ingredients == [mock_ingredients[0]]

    @pytest.mark.parametrize("bun_price,ing1_price,ing2_price,expected", [
        (100, 50, 25, 275),  
        (50, 10, 15, 125),  
        (200, 0, 0, 400),    
        (0, 100, 100, 200),
    ])
    def test_get_price_calculates_correctly(self, burger, bun_price, ing1_price, ing2_price, expected):
        bun = Mock()
        bun.get_price.return_value = bun_price
        ing1, ing2 = Mock(), Mock()
        ing1.get_price.return_value = ing1_price
        ing2.get_price.return_value = ing2_price

        burger.set_buns(bun)
        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)

        assert burger.get_price() == expected

    def test_get_price_without_bun_raises(self, burger, mock_ingredient):
        burger.add_ingredient(mock_ingredient)
        with pytest.raises(AttributeError):
            burger.get_price()

    def test_get_price_without_ingredients(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.get_price() == 200

    def test_move_ingredient_changes_order(self, burger, mock_ingredients):
        for ing in mock_ingredients:
            burger.add_ingredient(ing)
        
        original_order = burger.ingredients.copy()
        burger.move_ingredient(0, 2)
        
        assert burger.ingredients != original_order
        assert burger.ingredients[0] == mock_ingredients[1]
        assert burger.ingredients[1] == mock_ingredients[2]
        assert burger.ingredients[2] == mock_ingredients[0]

    def test_move_ingredient_same_index_no_change(self, burger, mock_ingredients):
        for ing in mock_ingredients:
            burger.add_ingredient(ing)
        
        original_order = burger.ingredients.copy()
        burger.move_ingredient(1, 1)
        
        assert burger.ingredients == original_order

    def test_get_receipt_contains_all_parts(self, burger, mock_bun, mock_ingredient):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)

        receipt = burger.get_receipt()

        assert mock_bun.get_name() in receipt
        assert mock_ingredient.get_name() in receipt
        assert str(burger.get_price()) in receipt

    def test_get_receipt_without_bun_raises(self, burger):
        with pytest.raises(AttributeError):
            burger.get_receipt()

    def test_get_receipt_with_ingredients_only(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        receipt = burger.get_receipt()
        
        assert mock_bun.get_name() in receipt
        assert "100" in receipt 

    def test_get_receipt_format_correct(self, burger):
        bun = Mock()
        bun.get_name.return_value = "Test Bun"
        bun.get_price.return_value = 100
        
        ingredient = Mock()
        ingredient.get_name.return_value = "Test Ingredient"
        ingredient.get_type.return_value = "test_type"
        ingredient.get_price.return_value = 50
        
        burger.set_buns(bun)
        burger.add_ingredient(ingredient)
        
        receipt = burger.get_receipt()
        
        expected_lines = [
            "(==== Test Bun ====)",
            "= test_type Test Ingredient =",
            "(==== Test Bun ====)",
            "",
            "Price: 250"
        ]
        
        receipt_lines = receipt.split('\n')
        assert receipt_lines == expected_lines

    def test_initial_state(self, burger):
        assert burger.bun is None
        assert burger.ingredients == []

    def test_multiple_ingredient_operations(self, burger, mock_ingredients):
        for ing in mock_ingredients:
            burger.add_ingredient(ing)
        assert len(burger.ingredients) == 3
        
        burger.remove_ingredient(1)
        assert len(burger.ingredients) == 2
        assert mock_ingredients[1] not in burger.ingredients
        
        burger.move_ingredient(0, 1)
        assert burger.ingredients[1] == mock_ingredients[0]