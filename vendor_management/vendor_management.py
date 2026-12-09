import csv

def add_vendor(name, food_type, pitch_location):
    vendors = vendors_readcsv()
    if type(name) != str or type(food_type) != str or type(pitch_location) != str:
        return "Wrong data type input."
    if name.strip() == "" or food_type.strip() == "" or pitch_location.strip() == "":
        return "Empty Input."
    for vendor in vendors:
        if vendor[0] == name.lower().strip():
            return "Vendor Already Exists."
    vendors.append([name.lower().strip(), food_type.lower().strip(), pitch_location.lower().strip()])
    vendors_writecsv(vendors)
    return "Vendor Added."

def view_vendor(name):
    vendors = vendors_readcsv()
    try:
        standardised_name = name.strip().casefold()
    except AttributeError:
        return "Wrong data type input."
    for vendor in vendors:
        if vendor[0] == standardised_name:
            return vendor
    return "Vendor Not Found."

def update_vendor(name, updated_field, new_value):
    vendors = vendors_readcsv()
    if updated_field == "name": index = 0
    elif updated_field == "food_type": index = 1
    elif updated_field == "pitch_location": index = 2
    else: return "Invalid Field."
    try:
        standardised_name = name.strip().casefold()
        standardised_value = new_value.strip().casefold()
    except AttributeError:
        return "Wrong data type input."
    
    if standardised_value == "":
        return "Empty Input."
    for vendor in vendors:
        if vendor[0] == standardised_name:
            vendor[index] = standardised_value
            vendors_writecsv(vendors)
            return "Vendor Updated."
    return "Vendor Not Found."

def delete_vendor(name):
    vendors = vendors_readcsv()
    try:
        standardised_name = name.strip().casefold()
    except AttributeError:
        return "Wrong data type input."
    for vendor in vendors:
        if vendor[0] == standardised_name:
            vendors.remove(vendor)
            vendors_writecsv(vendors)
            return "Vendor Deleted."
    return "Vendor Not Found."

def vendors_writecsv(vendors):
    with open ('vendors_sample.csv', 'w', newline='') as vendor_csv:
        vendors_writer = csv.writer(vendor_csv)
        vendors_writer.writerow(["name", "food_type", "pitch_location"])
        vendors_writer.writerows(vendors)

def vendors_readcsv():
    vendors = []
    with open ('vendors_sample.csv', 'r') as vendor_csv:
        vendors_reader = csv.reader(vendor_csv)
        next(vendors_reader)
        for row in vendors_reader:
            vendors.append([row[0].lower(), row[1].lower(), row[2].lower()])
        return vendors

def vendors_main():
    while True:
        print("\nWelcome to the Vendor Management System!")
        print("1. Add Vendor")
        print("2. View Vendor")
        print("3. Update Vendor")
        print("4. Delete Vendor")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            name = input("Enter vendor name: ")
            food_type = input("Enter food type: ")
            pitch_location = input("Enter pitch location: ")
            result = add_vendor(name, food_type, pitch_location)
            print(result)
        elif choice == "2":
            name = input("Enter vendor name to view: ")
            result = view_vendor(name)
            print(result)
        elif choice == "3":
            name = input("Enter vendor name to update: ")
            updated_field = input("Enter field to update (name, food_type, pitch_location): ")
            new_value = input(f"Enter new value for {updated_field}: ")
            result = update_vendor(name, updated_field, new_value)
            print(result)
        elif choice == "4":
            name = input("Enter vendor name to delete: ")
            result = delete_vendor(name)
            print(result)
        elif choice == "5":
            print("Exiting the system. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
