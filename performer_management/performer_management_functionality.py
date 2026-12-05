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


def update_performer():

    pass


def delete_performer():

    pass
