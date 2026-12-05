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

    initial_data = pmf.read_csv("test_file.csv")

    assert pmf.add_performer("", "b", "c", "test_file.csv") == "Fail - Name"
    assert pmf.add_performer("a", "", "c", "test_file.csv") == "Fail - Genre"
    assert pmf.add_performer("a", "b", "", "test_file.csv") == "Fail - Email"
    assert pmf.add_performer("j", "k", "l", "test_file.csv") == "Pass"

    pmf.write_csv(initial_data, "test_file.csv")


def test_update_performer():

    assert pmf.update_performer(
        "a", "", 0, "test_file.csv") == "Fail - Invalid Entry"

    initial_data = pmf.read_csv("test_file.csv")

    assert pmf.update_performer("a", "z", 0, "test_file.csv") == "Pass"

    updated_data = pmf.read_csv("test_file.csv")
    assert updated_data == [["z", "b", "c"], ["d", "e", "f"], ["g", "h", "i"]]

    assert pmf.update_performer("b", "z", 1, "test_file.csv") == "Pass"

    updated_data = pmf.read_csv("test_file.csv")
    assert updated_data == [["z", "z", "c"], ["d", "e", "f"], ["g", "h", "i"]]

    assert pmf.update_performer("c", "z", 2, "test_file.csv") == "Pass"

    updated_data = pmf.read_csv("test_file.csv")
    assert updated_data == [["z", "z", "z"], ["d", "e", "f"], ["g", "h", "i"]]

    pmf.write_csv(initial_data, "test_file.csv")


def test_delete_performer():

    initial_data = pmf.read_csv("test_file.csv")

    assert pmf.delete_performer("a", 0, "test_file.csv") == "Pass"

    updated_data = pmf.read_csv("test_file.csv")
    assert updated_data == [["d", "e", "f"], ["g", "h", "i"]]

    assert pmf.delete_performer("e", 1, "test_file.csv") == "Pass"

    updated_data = pmf.read_csv("test_file.csv")
    assert updated_data == [["g", "h", "i"]]

    assert pmf.delete_performer("i", 2, "test_file.csv") == "Pass"

    updated_data = pmf.read_csv("test_file.csv")
    assert updated_data == []

    assert pmf.delete_performer(
        "a", 0, "test_file.csv") == "Fail - Value Not Found"

    pmf.write_csv(initial_data, "test_file.csv")
