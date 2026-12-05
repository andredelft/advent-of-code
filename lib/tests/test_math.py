from lib.math import get_nth_digit, sieve, get_highest_power
import pytest

test_cases_nth_digit = [
    (100, 2, 1),
    (25, 0, 5),
    (14001, 1, 0),
    (25, 4, 0),
]


@pytest.mark.parametrize("number, n, expected", test_cases_nth_digit)
def test_get_nth_digit(number, n, expected):
    assert get_nth_digit(number, n) == expected


test_cases_highest_power = [(8, 2, 3), (20, 3, 2), (1, 23, 0)]


@pytest.mark.parametrize("n, a, expected_power", test_cases_highest_power)
def test_get_highest_power(n, a, expected_power):
    assert get_highest_power(n, a) == expected_power


test_cases_sieve = [
    (((1, 13), (2, 7), (3, 5)), 443),
    (((0, 3), (3, 4), (4, 5)), 39),
]


@pytest.mark.parametrize("args, expected", test_cases_sieve)
def test_sieve(args, expected):
    assert sieve(*args) == expected
