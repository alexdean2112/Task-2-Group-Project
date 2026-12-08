vendors = []
import csv

def add_vendor(name, food_type, pitch_location):
    if type(name) != str or type(food_type) != str or type(pitch_location) != str:
        return "Wrong data type input."

    if name == "" or food_type == "" or pitch_location == "":
        return "Empty Input."

    for vendor in vendors:
        if vendor["name"] == name.lower():
            return "Vendor Already Exists."

    vendors.append({"name": name.lower(), "food_type": food_type.lower(), "pitch_location": pitch_location.lower()})
    return "Vendor Added."

def view_vendor(name):
    try:
        standardised_name = name.strip().casefold()
    except AttributeError:
        return "Wrong data type input."
    for vendor in vendors:
        if vendor["name"] == standardised_name:
            return vendor
    return "Vendor Not Found."

def update_vendor(name, updated_field, new_value):
    try:
        standardised_name = name.strip().casefold()
        standardised_value = new_value.strip().casefold()
    except AttributeError:
        return "Wrong data type input."
    if updated_field not in ["name", "food_type", "pitch_location"]:
        return "Invalid Field."
    if standardised_value == "":
        return "Empty Input."
    for vendor in vendors:
        if vendor["name"] == standardised_name:
            vendor[updated_field] = standardised_value
            return "Vendor Updated."
    return "Vendor Not Found."

def delete_vendor(name):
    try:
        standardised_name = name.strip().casefold()
    except AttributeError:
        return "Wrong data type input."
    for vendor in vendors:
        if vendor["name"] == standardised_name:
            vendors.remove(vendor)
            return "Vendor Deleted."
    return "Vendor Not Found."

def vendors_writecsv(vendors="vendors_sample.csv"):
    with open ('vendors_sample.csv', 'w', newline='') as vendor_csv:
        vendors_writer = csv.writer(vendor_csv)
        vendors_writer.writerow(["name", "food_type", "pitch_location"])
        vendors_writer.writerows(vendors)

def vendors_readcsv(vendors="vendors_sample.csv"):
    pass