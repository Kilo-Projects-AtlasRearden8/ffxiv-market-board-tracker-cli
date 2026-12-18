"""Tests for the profit calculation engine.

These tests run fully offline with mocked data — no network required.
"""

from ffxiv_tracker.profit import calculate_profit, calculate_all


def test_calculate_profit_basic():
    result = calculate_profit(
        recipe_name="Iron Ingot",
        result_item_id=12348,
        material_cost=4200,
        sale_price=5100,
    )
    assert result.recipe_name == "Iron Ingot"
    assert result.material_cost == 4200
    assert result.sale_price == 5100
    assert result.profit == 900
    assert result.is_profitable is True
    assert result.roi_percent == 900 / 4200 * 100.0


def test_calculate_profit_loss():
    result = calculate_profit(
        recipe_name="Mythril Ingot",
        result_item_id=12349,
        material_cost=12500,
        sale_price=12000,
    )
    assert result.profit == -500
    assert result.is_profitable is False
    assert result.roi_percent == -500 / 12500 * 100.0


def test_calculate_profit_zero_cost():
    result = calculate_profit(
        recipe_name="Free Item",
        result_item_id=99999,
        material_cost=0,
        sale_price=100,
    )
    assert result.profit == 100
    assert result.roi_percent == 0.0


def test_calculate_profit_breakeven():
    result = calculate_profit("Breakeven Item", 1, 500, 500)
    assert result.profit == 0
    assert result.is_profitable is False
    assert result.roi_percent == 0.0


def test_calculate_all_sorted_by_profit():
    recipes = [
        ("A", 1, 100, 200),    # profit 100
        ("B", 2, 500, 600),    # profit 100
        ("C", 3, 1000, 1500),  # profit 500
    ]
    results = calculate_all(recipes)
    assert results[0].profit == 500
    assert results[0].recipe_name == "C"
    assert results[-1].profit == 100


def test_to_dict():
    result = calculate_profit("Test", 1, 100, 150)
    d = result.to_dict()
    assert d["recipe_name"] == "Test"
    assert d["material_cost"] == 100
    assert d["sale_price"] == 150
    assert d["profit"] == 50
    assert d["is_profitable"] is True
    assert d["has_complete_data"] is True
    assert d["missing_materials"] == []