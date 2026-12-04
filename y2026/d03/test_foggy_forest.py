import pytest
from y2026.d03.foggy_forest import solve_a, solve_b

TEST_INPUT_A = """\
.##..
.##.#
.....
#.##.
..##."""


TEST_INPUT_B = """\
#.###
.##.#
##.##
.#.#.
.##.#"""


@pytest.fixture
def test_input_a():
    return TEST_INPUT_A


@pytest.fixture
def test_input_b():
    return TEST_INPUT_B


@pytest.fixture
def expected_solution_a():
    return 2


@pytest.fixture
def expected_solution_b():
    return 5


def test_solve_a(test_input_a, expected_solution_a):
    assert solve_a(test_input_a) == expected_solution_a


def test_solve_b(test_input_b, expected_solution_b):
    assert solve_b(test_input_b) == expected_solution_b
