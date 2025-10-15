import pytest
from unittest.mock import Mock, patch
from praktikum.burger import Burger


@pytest.fixture
def burger():
    return Burger()


class TestBurger:
    
    def test_set_buns_sets_bun(self, burger):
        bun = Mock()
        burger.set_buns(bun)
        assert burger.bun == bun

    @pytest.mark.parametrize("ingredient_index", [0, 1, 2])
    def test_add_ingredient_appends_to_list(self, burger, ingredient_index):
        ingredient = Mock()
        burger.add_ingredient(ingredient)
        assert ingredient in burger.ingredients

    def test_remove_ingredient_removes_correct_item(self, burger):
        ing1, ing2, ing3 = Mock(), Mock(), Mock()
        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)
        burger.add_ingredient(ing3)
        burger.remove_ingredient(1)
        assert ing2 not in burger.ingredients
        assert len(burger.ingredients) == 2

    @pytest.mark.parametrize("invalid_index", [5, 100]) 
    def test_remove_ingredient_with_invalid_index_raises(self, burger, invalid_index):
        ing = Mock()
        burger.add_ingredient(ing)
        with pytest.raises(IndexError):
            burger.remove_ingredient(invalid_index)
        assert burger.ingredients == [ing]

    def test_remove_ingredient_with_negative_index(self, burger):
        ing1, ing2 = Mock(), Mock()
        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)
        burger.remove_ingredient(-1)
        assert ing2 not in burger.ingredients
        assert burger.ingredients == [ing1]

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

    def test_get_price_without_bun_raises(self, burger):
        ing = Mock()
        ing.get_price.return_value = 30
        burger.add_ingredient(ing)
        with pytest.raises(AttributeError):
            burger.get_price()

    def test_get_price_without_ingredients(self, burger):
        bun = Mock()
        bun.get_price.return_value = 100
        burger.set_buns(bun)
        assert burger.get_price() == 200

    def test_move_ingredient(self, burger):
        ing1, ing2, ing3 = Mock(), Mock(), Mock()
        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)
        burger.add_ingredient(ing3)
        burger.move_ingredient(0, 2)
        assert burger.ingredients[0] == ing2
        assert burger.ingredients[1] == ing3
        assert burger.ingredients[2] == ing1

    @pytest.mark.parametrize("index1,index2", [
        (0, 0),
        (1, 1),
        (0, 2),
        (2, 0), 
    ])
    def test_move_ingredient_various_positions(self, burger, index1, index2):
        ingredients = [Mock() for _ in range(3)]
        for ing in ingredients:
            burger.add_ingredient(ing)
        original_order = burger.ingredients.copy()
        burger.move_ingredient(index1, index2)
        if index1 != index2:
            assert burger.ingredients != original_order

    def test_get_receipt_contains_all_parts(self, burger):
        bun = Mock()
        bun.get_name.return_value = "Sesame Bun"
        bun.get_price.return_value = 100

        ing1 = Mock()
        ing1.get_name.return_value = "Patty"
        ing1.get_type.return_value = "filling"
        ing1.get_price.return_value = 200

        ing2 = Mock()
        ing2.get_name.return_value = "Cheese"
        ing2.get_type.return_value = "topping"
        ing2.get_price.return_value = 50

        burger.set_buns(bun)
        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)

        receipt = burger.get_receipt()

        assert bun.get_name() in receipt
        assert ing1.get_name() in receipt
        assert ing2.get_name() in receipt
        assert str(burger.get_price()) in receipt

    def test_get_receipt_without_bun_raises(self, burger):
        with pytest.raises(AttributeError):
            burger.get_receipt()

    def test_get_receipt_with_ingredients_only(self, burger):
        bun = Mock()
        bun.get_name.return_value = "Test Bun"
        bun.get_price.return_value = 50
        burger.set_buns(bun)
        receipt = burger.get_receipt()
        assert "Test Bun" in receipt
        assert "100" in receipt  # 50 * 2

    def test_get_receipt_format(self, burger):
        bun = Mock()
        bun.get_name.return_value = "Test Bun"
        bun.get_price.return_value = 100
        
        ing = Mock()
        ing.get_name.return_value = "Test Ingredient"
        ing.get_type.return_value = "test_type"
        ing.get_price.return_value = 50
        
        burger.set_buns(bun)
        burger.add_ingredient(ing)
        
        receipt = burger.get_receipt()

        lines = receipt.split('\n')

        assert "test_type" in receipt.lower()
        assert "Test Ingredient" in receipt
        assert "250" in receipt  # 100*2 + 50 = 250

    def test_initial_state(self, burger):
        """Проверяет начальное состояние бургера"""
        assert burger.bun is None
        assert burger.ingredients == []

    def test_multiple_ingredient_operations(self, burger):
        """Комплексный тест операций с ингредиентами"""
        ingredients = [Mock() for _ in range(5)]
        
        for ing in ingredients:
            burger.add_ingredient(ing)
        assert len(burger.ingredients) == 5
        
        burger.remove_ingredient(2)
        assert len(burger.ingredients) == 4
        assert ingredients[2] not in burger.ingredients
        
        burger.move_ingredient(0, 3)
        assert burger.ingredients[3] == ingredients[0]