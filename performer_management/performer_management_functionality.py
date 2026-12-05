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


def add_performer():

    pass


def update_performer():

    pass


def delete_performer():

    pass
