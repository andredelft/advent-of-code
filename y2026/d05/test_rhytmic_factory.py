import pytest
from y2026.d05.rhytmic_factory import solve_a, solve_b

TEST_INPUT = """[9] [*9] [/2] [1->9] [oct] [bksp]"""


@pytest.fixture
def test_input():
    return TEST_INPUT


@pytest.fixture
def expected_solution_a():
    return 4268


@pytest.fixture
def expected_solution_b():
    return 35332647


def test_solve_a(test_input, expected_solution_a):
    assert solve_a(test_input) == expected_solution_a


def test_solve_b(test_input, expected_solution_b):
    assert solve_b(test_input) == expected_solution_b
