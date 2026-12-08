import pytest
import vendor_management
from vendor_management import (
    add_vendor,
    view_vendor,
    update_vendor,
    delete_vendor,
    vendors_readcsv,
    vendors_writecsv,
)

def test_add_vendor():
    saved_vendors = vendors_readcsv()
    vendors_writecsv([])
    assert add_vendor("Chuck", "Burger", "South Field") == "Vendor Added."
    assert vendors_readcsv() == [
        ["chuck", "burger", "south field"]
        ]
    assert add_vendor("Chuck", 69, "South Field") == "Wrong data type input."
    assert add_vendor("", "Burger", "South Field") == "Empty Input."
    assert add_vendor("chuck", "Pizza", "North Field") == "Vendor Already Exists."
    assert len(vendors_readcsv()) == 1
    vendors_writecsv(saved_vendors)

def test_view_vendor():
    saved_vendors = vendors_readcsv()
    vendors_writecsv([])
    add_vendor("Chuck", "Burger", "South Field")
    assert view_vendor("Chuck") == ["chuck", "burger", "south field"]
    assert view_vendor("CHUCK") == ["chuck", "burger", "south field"]
    assert view_vendor("Taco Town") == "Vendor Not Found."
    assert view_vendor(42) == "Wrong data type input."
    vendors_writecsv(saved_vendors)

def test_update_vendor():
    saved_vendors = vendors_readcsv()
    vendors_writecsv([])
    add_vendor("Chuck", "Burger", "South Field")
    assert update_vendor("Chuck", "food_type", "Hot Dog") == "Vendor Updated."
    assert vendors_readcsv()[0] == ["chuck", "hot dog", "south field"]
    assert update_vendor("Chuck", "pitch_location", "North Field") == "Vendor Updated."
    assert update_vendor("Chuck", "name", "Chuck's Grill") == "Vendor Updated."
    assert vendors_readcsv()[0] == ["chuck's grill", "hot dog", "north field"]
    assert update_vendor("Taco Town", "food_type", "Tacos") == "Vendor Not Found."
    assert update_vendor("Chuck's Grill", "price", "5") == "Invalid Field."
    assert update_vendor("Chuck's Grill", "food_type", "") == "Empty Input."
    assert update_vendor("Chuck's Grill", "food_type", 42) == "Wrong data type input."
    vendors_writecsv(saved_vendors)

def test_delete_vendor():
    saved_vendors = vendors_readcsv()
    vendors_writecsv([])
    add_vendor("Chuck", "Burger", "South Field")
    assert delete_vendor("Chuck") == "Vendor Deleted."
    assert vendors_readcsv() == []
    assert delete_vendor("Taco Town") == "Vendor Not Found."
    assert delete_vendor(42) == "Wrong data type input."
    vendors_writecsv(saved_vendors)