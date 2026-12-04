import pytest
from y2026.d02.fulminating_farmland import solve_a, solve_b

TEST_INPUT = "rybryb"


@pytest.fixture
def test_input():
    return TEST_INPUT


@pytest.fixture
def expected_solution_a():
    return 16


@pytest.fixture
def expected_solution_b():
    return 193050


def test_solve_a(test_input, expected_solution_a):
    assert solve_a(test_input) == expected_solution_a


def test_solve_b(test_input, expected_solution_b):
    assert solve_b(test_input) == expected_solution_b
