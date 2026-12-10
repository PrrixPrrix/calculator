import pytest

from batch_calculator import process_calculation
from calculator import add, subtract, multiply, divide


def check_ok(row, expected):
    status, result, error = process_calculation(*row)
    assert (status, error) == ("OK", "")
    assert result == pytest.approx(expected)


def test_four_operations():
    check_ok(("add", "7", "4"), 11)
    check_ok(("subtract", "-3", "8"), -11)
    check_ok(("multiply", "1.5", "-6"), -9)
    check_ok(("divide", "10", "4"), 2.5)


def test_whitespace_and_zero():
    check_ok(("  add ", " 0 ", " 2.25 "), 2.25)


def test_unknown_operation():
    assert process_calculation("Add", "1", "2") == ("ERROR", "", "UNKNOWN_OPERATION")


def test_invalid_number():
    assert process_calculation("add", "", "2") == ("ERROR", "", "INVALID_NUMBER")
    assert process_calculation("add", "x", "2") == ("ERROR", "", "INVALID_NUMBER")


def test_division_by_zero():
    assert process_calculation("divide", "5", "0") == ("ERROR", "", "DIVISION_BY_ZERO")


def test_error_priority():
    assert process_calculation("bad", "x", "0") == ("ERROR", "", "UNKNOWN_OPERATION")
    assert process_calculation("divide", "x", "0") == ("ERROR", "", "INVALID_NUMBER")


def test_original_functions_still_work():
    assert add(2, 3) == 5
    assert subtract(2, 3) == -1
    assert multiply(2, 3) == 6
    assert divide(6, 3) == 2
