from .fancy_microwave import press_button
from itertools import product


def parse_input(input_string: str):
    return input_string.split(" ")


def explore(
    reached_numbers: set[int], unexplored_numbers: set[int], buttons: list[str]
):
    new_numbers: set[int] = set()
    for n, button in product(unexplored_numbers, buttons):
        new_number = press_button(n, button)

        if new_number not in reached_numbers:
            new_numbers.add(new_number)

    unexplored_numbers = new_numbers
    reached_numbers |= new_numbers

    return unexplored_numbers


def solve_a(input_string: str):
    buttons = parse_input(input_string)

    reached_numbers = {0}
    unexplored_numbers = {0}

    for _ in range(3):
        unexplored_numbers = explore(reached_numbers, unexplored_numbers, buttons)

    return sum(reached_numbers)


def solve_b(input_string: str):
    buttons = parse_input(input_string)

    reached_numbers = {0}
    unexplored_numbers = {0}

    while unexplored_numbers:
        unexplored_numbers = explore(reached_numbers, unexplored_numbers, buttons)

    return sum(reached_numbers)
