import pytest
import vendor_management
from vendor_management import (
    add_vendor,
    view_vendor,
    update_vendor,
    delete_vendor,
)

def test_add_vendor():
    vendor_management.vendors.clear()
    assert add_vendor("Chuck", "Burger", "South Field") == "Vendor Added."
    assert vendor_management.vendors == [
        {"name": "chuck", "food_type": "burger", "pitch_location": "south field"}
        ]
    assert add_vendor("Chuck", 69, "South Field") == "Wrong data type input."
    assert add_vendor("", "Burger", "South Field") == "Empty Input."
    assert add_vendor("chuck", "Pizza", "North Field") == "Vendor Already Exists."
    assert len(vendor_management.vendors) == 1

def test_view_vendor():
    vendor_management.vendors.clear()
    add_vendor("Chuck", "Burger", "South Field")
    assert view_vendor("Chuck") == {"name": "chuck", "food_type": "burger", "pitch_location": "south field"}
    assert view_vendor("CHUCK") == {"name": "chuck", "food_type": "burger", "pitch_location": "south field"}
    assert view_vendor("Taco Town") == "Vendor Not Found."
    assert view_vendor(42) == "Wrong data type input."

def test_update_vendor():
    pass

def test_delete_vendor():
    pass