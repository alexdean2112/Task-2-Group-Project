import csv as csv


def read_csv(filename):

    data = []

    with open(filename, "r") as csv_file:
        csv_reader = csv.reader(csv_file)

        for line in csv_reader:
            data.append(line)

    return data


def write_csv(data, filename):

    with open(filename, "w", newline="") as csv_file:
        csv_writer = csv.writer(csv_file)
        csv_writer.writerows(data)


def add_performer(name, genre, email, filename):

    if name == "":
        return "Fail - Name"
    elif genre == "":
        return "Fail - Genre"
    elif email == "":
        return "Fail - Email"

    data = read_csv(filename)

    new_performer = [name, genre, email]
    data.append(new_performer)

    write_csv(data, filename)

    return "Pass"


def update_performer(initial_value, update_value, integer, filename):

    if update_value == "":
        return "Fail - Invalid Entry"

    data = read_csv(filename)
    new_data = []
    for item in data:
        if item[integer] == initial_value:
            item[integer] = update_value
            new_data.append(item)
        else:
            new_data.append(item)

    write_csv(new_data, filename)

    return "Pass"


def delete_performer(variable, integer, filename):

    data = read_csv(filename)
    new_data = []

    for item in data:
        if item[integer] == variable:
            pass
        else:
            new_data.append(item)

    if data == new_data:
        return "Fail - Value Not Found"

    write_csv(new_data, filename)

    return "Pass"
