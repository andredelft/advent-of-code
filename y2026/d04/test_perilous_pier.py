import pytest
from y2026.d04.perilous_pier import solve_a, solve_b

TEST_INPUT_A = """\
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""


@pytest.fixture
def test_input_a():
    return TEST_INPUT_A


TEST_INPUT_B = """\
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""


@pytest.fixture
def test_input_b():
    return TEST_INPUT_B


@pytest.fixture
def expected_solution_a():
    return 16


@pytest.fixture
def expected_solution_b():
    return 16


def test_solve_a(test_input_a, expected_solution_a):
    assert solve_a(test_input_a) == expected_solution_a


def test_solve_b(test_input_b, expected_solution_b):
    assert solve_b(test_input_b) == expected_solution_b
