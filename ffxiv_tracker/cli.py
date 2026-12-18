"""Command-line interface for the FFXIV Market Board Tracker."""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

from ffxiv_tracker.api import UniversalisClient
from ffxiv_tracker.profit import calculate_all
from ffxiv_tracker.recipes import RecipeBook


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ffxiv-tracker",
        description="FFXIV Market Board Tracker — find profitable crafts from market board prices.",
    )
    sub = parser.add_subparsers(dest="command", help="Available commands")

    # list-recipes
    p_list = sub.add_parser("list-recipes", help="List all recipes in a data file")
    p_list.add_argument("--data", required=True, help="Path to recipe JSON file")

    # show
    p_show = sub.add_parser("show", help="Show details for a single recipe")
    p_show.add_argument("--data", required=True, help="Path to recipe JSON file")
    p_show.add_argument("--recipe", required=True, help="Recipe name to show")

    # add-recipe
    p_add = sub.add_parser("add-recipe", help="Add a new recipe interactively")
    p_add.add_argument("--data", required=True, help="Path to recipe JSON file")

    # validate
    p_val = sub.add_parser("validate", help="Validate a recipe file without fetching prices")
    p_val.add_argument("--data", required=True, help="Path to recipe JSON file")

    # calculate
    p_calc = sub.add_parser("calculate", help="Fetch prices and calculate profits")
    p_calc.add_argument("--data", required=True, help="Path to recipe JSON file")
    p_calc.add_argument("--dc", required=True, help="Data center (e.g. Aether)")
    p_calc.add_argument("--world", required=True, help="World/server name (e.g. Adamantoise)")
    p_calc.add_argument("--recipe", default=None, help="Calculate only this recipe (by name)")
    p_calc.add_argument("--csv", default=None, help="Export results to CSV file")

    return parser


def cmd_list_recipes(args: argparse.Namespace) -> int:
    book = RecipeBook.from_file(args.data)
    problems = book.validate()
    if problems:
        print("Validation warnings:")
        for p in problems:
            print(f"  - {p}")
        print()
    if not book.recipes:
        print("No recipes found.")
        return 0
    print(f"{'Recipe':<40} {'Materials':<12}")
    print("-" * 54)
    for recipe in book.recipes:
        print(f"{recipe.name:<40} {len(recipe.materials):<12}")
    return 0


def cmd_show(args: argparse.Namespace) -> int:
    book = RecipeBook.from_file(args.data)
    recipe = book.find_by_name(args.recipe)
    if recipe is None:
        print(f"Recipe not found: {args.recipe}")
        return 1
    print(f"Recipe: {recipe.name}")
    print(f"Result item ID: {recipe.result_item_id}")
    print(f"Materials ({len(recipe.materials)}):")
    for mat in recipe.materials:
        print(f"  - {mat.name} (item_id={mat.item_id}) x{mat.quantity}")
    return 0


def cmd_add_recipe(args: argparse.Namespace) -> int:
    path = Path(args.data)
    if path.exists():
        book = RecipeBook.from_file(path)
    else:
        book = RecipeBook()

    name = input("Recipe name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return 1
    if book.find_by_name(name):
        print(f"Recipe '{name}' already exists.")
        return 1

    try:
        result_item_id = int(input("Result item ID: ").strip())
    except ValueError:
        print("Item ID must be a number.")
        return 1

    materials: list[dict] = []
    print("Enter materials (blank name to finish):")
    while True:
        mat_name = input("  Material name: ").strip()
        if not mat_name:
            break
        try:
            mat_id = int(input("  Item ID: ").strip())
            qty = int(input("  Quantity: ").strip())
        except ValueError:
            print("  Item ID and quantity must be numbers.")
            continue
        materials.append({"item_id": mat_id, "name": mat_name, "quantity": qty})

    new_recipe = {"name": name, "result_item_id": result_item_id, "materials": materials}
    book.recipes.append(__import__("ffxiv_tracker.recipes", fromlist=["Recipe"]).Recipe.from_dict(new_recipe))

    data = {"recipes": [r.__dict__ for r in book.recipes]}
    with path.open("w", encoding="utf-8") as f:
        import json
        json.dump(data, f, indent=2)

    print(f"Added recipe '{name}' to {path}")
    return 0


def cmd_validate(args: argparse.Namespace) -> int:
    book = RecipeBook.from_file(args.data)
    problems = book.validate()
    if problems:
        print(f"Found {len(problems)} problem(s):")
        for p in problems:
            print(f"  - {p}")
        return 1
    print(f"Recipe file is valid ({len(book.recipes)} recipe(s)).")
    return 0


def cmd_calculate(args: argparse.Namespace) -> int:
    book = RecipeBook.from_file(args.data)
    problems = book.validate()
    if problems:
        print("Validation errors — fix before calculating:")
        for p in problems:
            print(f"  - {p}")
        return 1

    recipes_to_calc = book.recipes
    if args.recipe:
        matched = book.find_by_name(args.recipe)
        if matched is None:
            print(f"Recipe not found: {args.recipe}")
            return 1
        recipes_to_calc = [matched]

    print(f"Fetching prices from Universalis ({args.dc} / {args.world})...")
    client = UniversalisClient(args.dc, args.world)

    # Collect all item IDs we need prices for
    needed_ids: list[int] = []
    for recipe in recipes_to_calc:
        needed_ids.append(recipe.result_item_id)
        for mat in recipe.materials:
            needed_ids.append(mat.item_id)

    prices = client.get_prices(needed_ids)

    results = []
    for recipe in recipes_to_calc:
        cost = recipe.material_cost(prices)
        sale = prices.get(recipe.result_item_id, 0)
        missing = recipe.missing_materials(prices)
        result = __import__("ffxiv_tracker.profit", fromlist=["calculate_profit"]).calculate_profit(
            recipe.name, recipe.result_item_id, cost, sale
        )
        result.missing_materials = missing
        results.append(result)

    results.sort(key=lambda r: r.profit, reverse=True)

    if not results:
        print("No recipes to calculate.")
        return 0

    print()
    print(f"{'Recipe':<34} {'Cost':>8} {'Sale':>8} {'Profit':>8} {'ROI%':>7}")
    print("-" * 72)
    for r in results:
        missing_mark = " *" if r.missing_materials else ""
        print(
            f"{r.recipe_name:<34} {r.material_cost:>8} {r.sale_price:>8} "
            f"{r.profit:>8} {r.roi_percent:>6.2f}%{missing_mark}"
        )
    print()
    if results[0].profit > 0:
        print(f"Top profit: {results[0].recipe_name} ({results[0].profit} gil)")
    else:
        print("No profitable crafts found with current prices.")
    print("* = missing price data for one or more materials")

    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["recipe_name", "material_cost", "sale_price", "profit", "roi_percent"])
            for r in results:
                writer.writerow(r.to_csv_row())
        print(f"Results exported to {args.csv}")

    return 0


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 1

    handlers = {
        "list-recipes": cmd_list_recipes,
        "show": cmd_show,
        "add-recipe": cmd_add_recipe,
        "validate": cmd_validate,
        "calculate": cmd_calculate,
    }

    return handlers[args.command](args)