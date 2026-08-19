"""Core inventory tracking logic for the Smart Office Inventory Assistant demo."""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Item:
    barcode: str
    name: str
    category: str
    quantity: int
    reorder_threshold: int
    unit: str = "pcs"


class Inventory:
    """In-memory inventory store keyed by barcode."""

    def __init__(self):
        self._items: dict[str, Item] = {}
        self._log: list[tuple[str, str, int, datetime]] = []

    def register_item(self, item: Item) -> None:
        self._items[item.barcode] = item

    def scan_out(self, barcode: str, count: int = 1) -> Item:
        item = self._get(barcode)
        if count > item.quantity:
            raise ValueError(f"Not enough stock for {item.name}: have {item.quantity}, need {count}")
        item.quantity -= count
        self._log.append((barcode, "scan_out", count, datetime.now()))
        return item

    def restock(self, barcode: str, count: int) -> Item:
        item = self._get(barcode)
        item.quantity += count
        self._log.append((barcode, "restock", count, datetime.now()))
        return item

    def low_stock_items(self) -> list[Item]:
        return [item for item in self._items.values() if item.quantity <= item.reorder_threshold]

    def all_items(self) -> list[Item]:
        return list(self._items.values())

    def _get(self, barcode: str) -> Item:
        if barcode not in self._items:
            raise KeyError(f"Unknown barcode: {barcode}")
        return self._items[barcode]
