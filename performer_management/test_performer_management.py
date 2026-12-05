import performer_management_functionality as pmf
import pytest as pytest


def test_read_csv():

    test_data = [
        ["a", "b", "c"],
        ["d", "e", "f"],
        ["g", "h", "i"]
    ]

    data = pmf.read_csv("test_file.csv")

    assert test_data == data


def test_write_csv():

    initial_data = pmf.read_csv("test_file.csv")

    test_data = [
        ["A", "B", "C"],
        ["D", "E", "F"],
        ["G", "H", "I"]
    ]

    pmf.write_csv(test_data, "test_file.csv")

    assert test_data == pmf.read_csv("test_file.csv")

    pmf.write_csv(initial_data, "test_file.csv")

    assert initial_data == pmf.read_csv("test_file.csv")


def test_add_performer():

    pass


def test_update_performer():

    pass


def test_delete_performer():

    pass
