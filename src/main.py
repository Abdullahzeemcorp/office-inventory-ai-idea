"""CLI demo tying together inventory tracking, low-stock detection, and price lookup."""

from inventory import Inventory, Item
from price_lookup import get_best_price


def build_demo_inventory() -> Inventory:
    inv = Inventory()
    inv.register_item(Item("0001", "Printer Paper A4", "stationery", quantity=3, reorder_threshold=5))
    inv.register_item(Item("0002", "Coffee Pods", "kitchen", quantity=20, reorder_threshold=10))
    inv.register_item(Item("0003", "USB-C Cable", "IT", quantity=2, reorder_threshold=4))
    return inv


def print_reorder_report(inv: Inventory) -> None:
    low_stock = inv.low_stock_items()
    if not low_stock:
        print("No items need reordering.")
        return

    print("Reorder list:")
    for item in low_stock:
        quote = get_best_price(item.name)
        if quote:
            price_str = f"{quote.price} {quote.currency} from {quote.supplier}"
        else:
            price_str = "no price data available"
        print(f"  - {item.name} ({item.quantity}/{item.reorder_threshold} {item.unit}): best price {price_str}")


if __name__ == "__main__":
    inventory = build_demo_inventory()
    inventory.scan_out("0001", 1)
    print_reorder_report(inventory)
