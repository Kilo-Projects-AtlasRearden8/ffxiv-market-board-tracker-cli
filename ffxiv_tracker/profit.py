"""Profit calculation engine: cost, sale price, profit, ROI."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class ProfitResult:
    """Result of calculating profit for a single recipe."""

    recipe_name: str
    result_item_id: int
    material_cost: int
    sale_price: int
    profit: int
    roi_percent: float
    missing_materials: list[str]

    @property
    def is_profitable(self) -> bool:
        return self.profit > 0

    @property
    def has_complete_data(self) -> bool:
        return len(self.missing_materials) == 0

    def to_dict(self) -> dict[str, Any]:
        return {
            "recipe_name": self.recipe_name,
            "result_item_id": self.result_item_id,
            "material_cost": self.material_cost,
            "sale_price": self.sale_price,
            "profit": self.profit,
            "roi_percent": round(self.roi_percent, 2),
            "is_profitable": self.is_profitable,
            "has_complete_data": self.has_complete_data,
            "missing_materials": self.missing_materials,
        }

    def to_csv_row(self) -> list[str | int | float]:
        return [
            self.recipe_name,
            self.material_cost,
            self.sale_price,
            self.profit,
            round(self.roi_percent, 2),
        ]


def calculate_profit(
    recipe_name: str,
    result_item_id: int,
    material_cost: int,
    sale_price: int,
) -> ProfitResult:
    """Compute profit and ROI for one recipe.

    Args:
        recipe_name: Human-readable name of the recipe.
        result_item_id: FFXIV item ID of the crafted result.
        material_cost: Total gil cost of all materials.
        sale_price: Current market board sale price of the result.

    Returns:
        A ProfitResult with profit and ROI populated.
    """
    profit = sale_price - material_cost
    roi_percent = (profit / material_cost * 100.0) if material_cost > 0 else 0.0
    return ProfitResult(
        recipe_name=recipe_name,
        result_item_id=result_item_id,
        material_cost=material_cost,
        sale_price=sale_price,
        profit=profit,
        roi_percent=roi_percent,
        missing_materials=[],
    )


def calculate_all(
    recipes: list[tuple[str, int, int, int]],
) -> list[ProfitResult]:
    """Calculate profit for many recipes.

    Each tuple is (recipe_name, result_item_id, material_cost, sale_price).

    Returns results sorted by profit descending.
    """
    results = [
        calculate_profit(name, rid, cost, sale)
        for name, rid, cost, sale in recipes
    ]
    results.sort(key=lambda r: r.profit, reverse=True)
    return results