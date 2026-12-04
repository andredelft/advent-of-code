import pytest
from y2026.d04.perilous_pier import solve_a, solve_b

TEST_INPUT = """\
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""


@pytest.fixture
def test_input():
    return TEST_INPUT


@pytest.fixture
def expected_solution_a():
    return 16


@pytest.fixture
def expected_solution_b():
    return None


def test_solve_a(test_input, expected_solution_a):
    assert solve_a(test_input) == expected_solution_a


def test_solve_b(test_input, expected_solution_b):
    assert solve_b(test_input) == expected_solution_b
