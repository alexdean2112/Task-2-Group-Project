import csv


def read_csv(filename):

    data = []

    with open(filename, "r") as csv_file:
        csv_reader = csv.reader(csv_file)

        for line in csv_reader:
            data.append(line)

    return data


def write_csv(data, filename):

    pass


def add_performer():

    pass


def update_performer():

    pass


def delete_performer():

    pass
