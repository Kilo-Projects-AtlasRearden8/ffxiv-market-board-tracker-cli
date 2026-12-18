"""Recipe data model: loading, validating, and representing crafting recipes."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class Material:
    """A single material required by a recipe."""

    item_id: int
    name: str
    quantity: int

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Material":
        return cls(
            item_id=int(data["item_id"]),
            name=str(data["name"]),
            quantity=int(data["quantity"]),
        )


@dataclass
class Recipe:
    """A crafting recipe: inputs (materials) and one output item."""

    name: str
    result_item_id: int
    materials: list[Material] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Recipe":
        return cls(
            name=str(data["name"]),
            result_item_id=int(data["result_item_id"]),
            materials=[Material.from_dict(m) for m in data.get("materials", [])],
        )

    def material_cost(self, prices: dict[int, int]) -> int:
        """Total gil cost of all materials, using current prices (0 if unknown)."""
        total = 0
        for mat in self.materials:
            total += prices.get(mat.item_id, 0) * mat.quantity
        return total

    def missing_materials(self, prices: dict[int, int]) -> list[str]:
        """Names of materials that have no price data."""
        return [mat.name for mat in self.materials if mat.item_id not in prices]


@dataclass
class RecipeBook:
    """A collection of recipes loaded from a JSON file."""

    recipes: list[Recipe] = field(default_factory=list)

    @classmethod
    def from_file(cls, path: str | Path) -> "RecipeBook":
        p = Path(path)
        with p.open("r", encoding="utf-8") as f:
            raw = json.load(f)
        return cls.from_dict(raw)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "RecipeBook":
        return cls(recipes=[Recipe.from_dict(r) for r in data.get("recipes", [])])

    def find_by_name(self, name: str) -> Recipe | None:
        for recipe in self.recipes:
            if recipe.name.lower() == name.lower():
                return recipe
        return None

    def validate(self) -> list[str]:
        """Return a list of human-readable validation problems (empty if OK)."""
        problems: list[str] = []
        seen: set[str] = set()
        for recipe in self.recipes:
            if not recipe.name:
                problems.append("Recipe with empty name")
            elif recipe.name in seen:
                problems.append(f"Duplicate recipe name: {recipe.name}")
            seen.add(recipe.name)
            if recipe.result_item_id <= 0:
                problems.append(f"Recipe '{recipe.name}': invalid result_item_id {recipe.result_item_id}")
            if not recipe.materials:
                problems.append(f"Recipe '{recipe.name}': no materials listed")
            for mat in recipe.materials:
                if mat.item_id <= 0:
                    problems.append(f"Recipe '{recipe.name}': invalid item_id {mat.item_id} for material '{mat.name}'")
                if mat.quantity <= 0:
                    problems.append(f"Recipe '{recipe.name}': invalid quantity {mat.quantity} for material '{mat.name}'")
        return problems