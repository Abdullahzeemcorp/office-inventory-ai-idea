from inventory import Inventory, Item


def test_scan_out_reduces_quantity():
    inv = Inventory()
    inv.register_item(Item("A1", "Stapler", "stationery", quantity=5, reorder_threshold=2))
    inv.scan_out("A1", 2)
    assert inv.all_items()[0].quantity == 3


def test_low_stock_detection():
    inv = Inventory()
    inv.register_item(Item("A1", "Stapler", "stationery", quantity=1, reorder_threshold=2))
    inv.register_item(Item("A2", "Notebook", "stationery", quantity=10, reorder_threshold=2))
    low = inv.low_stock_items()
    assert len(low) == 1
    assert low[0].barcode == "A1"


def test_scan_out_insufficient_stock_raises():
    inv = Inventory()
    inv.register_item(Item("A1", "Stapler", "stationery", quantity=1, reorder_threshold=2))
    try:
        inv.scan_out("A1", 5)
        assert False, "expected ValueError"
    except ValueError:
        pass
