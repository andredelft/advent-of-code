from y2026.d05.fancy_microwave import octal
import pytest

test_cases_octal = [(125, 175), (900, 1604)]


@pytest.mark.parametrize("n, expected_octal", test_cases_octal)
def test_octal(n, expected_octal):
    assert octal(n) == expected_octal
