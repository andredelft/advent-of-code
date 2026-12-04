from collections import Counter
from lib.regex import parse_numbers
from lib.array import product


def parse_input(input_string: str):
    return Counter(parse_numbers(input_string))


def solve_a(input_string: str):
    ids = parse_input(input_string)

    return product([n for (n, _) in ids.most_common(3)])


def solve_b(input_string: str):
    ids = parse_input(input_string)

    return product([n for (n, _) in ids.most_common()[-3:]])
