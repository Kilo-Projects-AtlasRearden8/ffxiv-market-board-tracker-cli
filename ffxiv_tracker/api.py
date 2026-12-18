"""Universalis API client: fetch market board prices (no API key required)."""

from __future__ import annotations

import requests
from typing import Any


class UniversalisClient:
    """Thin client around the public Universalis FFXIV market board API."""

    BASE_URL = "https://universalis.app/api/v2"

    def __init__(self, data_center: str, world: str, timeout: int = 15) -> None:
        self.data_center = data_center
        self.world = world
        self.timeout = timeout
        self._session = requests.Session()

    def get_price(self, item_id: int) -> int | None:
        """Fetch the latest sale price for an item on the given world.

        Returns the price in gil, or None if no data is available.
        """
        url = f"{self.BASE_URL}/{self.data_center}/{item_id}"
        try:
            response = self._session.get(url, timeout=self.timeout)
            response.raise_for_status()
        except requests.RequestException:
            return None

        data: dict[str, Any] = response.json()
        listings = data.get("listings", [])
        if not listings:
            return None

        # Return the cheapest listing price (hq or nq, whatever is listed)
        prices = []
        for listing in listings:
            price = listing.get("price")
            if price is not None:
                prices.append(int(price))
        if not prices:
            return None
        return min(prices)

    def get_prices(self, item_ids: list[int]) -> dict[int, int]:
        """Fetch prices for multiple items. Returns a dict of item_id -> price.

        Items with no data are omitted.
        """
        result: dict[int, int] = {}
        for item_id in item_ids:
            price = self.get_price(item_id)
            if price is not None:
                result[item_id] = price
        return result