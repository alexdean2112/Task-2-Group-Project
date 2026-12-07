vendors = []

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
    pass

def update_vendor(name, food_type, pitch_location):
    pass

def delete_vendor(name):
    pass