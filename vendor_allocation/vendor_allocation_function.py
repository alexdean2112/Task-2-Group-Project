import sys
sys.path.insert(1, "../Task-2-Group-Project")
from performer_management import performer_management_functionality as pmf
from performer_management.performer_management_functionality import (
    read_csv,
    write_csv
)

def assign_vendor(vendor,stage):
    allocation = read_csv("vendor_allocation/vendor_allocation")
    vendors = read_csv("vendor_management/vendors_sample.csv")
    stages = read_csv("stage_management/stages_sample.csv")


def remove_vendor():
    pass