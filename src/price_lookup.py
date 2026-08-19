"""Stub price-comparison module.

In a real implementation this would query supplier APIs or scrape supplier
websites for current prices. Here it just returns mock data so the reorder
workflow can be demonstrated end-to-end without any real credentials or
network calls.
"""

from dataclasses import dataclass


@dataclass
class PriceQuote:
    supplier: str
    price: float
    currency: str
    in_stock: bool


# Mock supplier catalog: item name -> list of quotes
_MOCK_CATALOG: dict[str, list[PriceQuote]] = {
    "Printer Paper A4": [
        PriceQuote("Staples", 4.99, "EUR", True),
        PriceQuote("OfficeDepot", 5.49, "EUR", True),
        PriceQuote("LocalSupplier", 4.75, "EUR", False),
    ],
    "Coffee Pods": [
        PriceQuote("Staples", 12.99, "EUR", True),
        PriceQuote("OfficeDepot", 11.50, "EUR", True),
    ],
}


def get_best_price(item_name: str) -> PriceQuote | None:
    """Return the cheapest in-stock quote for an item, or None if unavailable."""
    quotes = [q for q in _MOCK_CATALOG.get(item_name, []) if q.in_stock]
    if not quotes:
        return None
    return min(quotes, key=lambda q: q.price)


def get_all_quotes(item_name: str) -> list[PriceQuote]:
    return _MOCK_CATALOG.get(item_name, [])
