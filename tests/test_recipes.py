"""Tests for recipe data model and pricing."""

from ffxiv_tracker.recipes import Material, Recipe, RecipeBook


def test_material_from_dict():
    mat = Material.from_dict({"item_id": 1001, "name": "Wind Shard", "quantity": 4})
    assert mat.item_id == 1001
    assert mat.name == "Wind Shard"
    assert mat.quantity == 4


def test_recipe_material_cost():
    recipe = Recipe(
        name="Test",
        result_item_id=1,
        materials=[
            Material(item_id=10, name="A", quantity=2),
            Material(item_id=20, name="B", quantity=3),
        ],
    )
    prices = {10: 50, 20: 30}
    assert recipe.material_cost(prices) == 2 * 50 + 3 * 30  # 190


def test_recipe_missing_materials():
    recipe = Recipe(
        name="Test",
        result_item_id=1,
        materials=[
            Material(item_id=10, name="A", quantity=2),
            Material(item_id=20, name="B", quantity=3),
        ],
    )
    prices = {10: 50}  # missing item 20
    missing = recipe.missing_materials(prices)
    assert missing == ["B"]


def test_recipe_book_validate():
    book = RecipeBook.from_dict({
        "recipes": [
            {"name": "A", "result_item_id": 1, "materials": [{"item_id": 10, "name": "X", "quantity": 1}]},
            {"name": "A", "result_item_id": 2, "materials": [{"item_id": 20, "name": "Y", "quantity": 1}]},  # duplicate
        ]
    })
    problems = book.validate()
    assert any("Duplicate" in p for p in problems)


def test_recipe_book_find_by_name():
    book = RecipeBook.from_dict({
        "recipes": [
            {"name": "Iron Ingot", "result_item_id": 1, "materials": []},
        ]
    })
    found = book.find_by_name("iron ingot")
    assert found is not None
    assert found.name == "Iron Ingot"
    assert book.find_by_name("Nonexistent") is None