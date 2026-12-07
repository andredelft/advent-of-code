import pytest
from y2026.d06.obscured_airfield import solve_a, solve_b

TEST_INPUT = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""


@pytest.fixture
def test_input():
    return TEST_INPUT


@pytest.fixture
def expected_solution_a():
    return None


@pytest.fixture
def expected_solution_b():
    return None


def test_solve_a(test_input, expected_solution_a):
    assert solve_a(test_input) == expected_solution_a


def test_solve_b(test_input, expected_solution_b):
    assert solve_b(test_input) == expected_solution_b
