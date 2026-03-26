from logic import (
    calculate_average,
    get_letter_grade,
    check_pass_fail,
    get_performance_message
)


def test_calculate_average():
    assert calculate_average(90, 80, 70) == 80.0


def test_get_letter_grade():
    assert get_letter_grade(85) == "B"


def test_check_pass_fail():
    assert check_pass_fail("A") == "Pass"
    assert check_pass_fail("F") == "Fail"


def test_get_performance_message():
    assert get_performance_message("C") == "You are doing okay."
