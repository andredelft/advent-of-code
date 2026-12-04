from itertools import product

from lib.field import Field


def parse_input(input_string: str):
    return Field(input_string)


def solve_a(input_string: str):
    field = parse_input(input_string)

    num_squares = 0

    for (y1, x1), char in field.enumerate():
        if char != "#":
            continue

        y2 = y1
        for x2 in range(x1 + 1, field.width):
            if field[y2, x2] != "#":
                continue

            delta = x2 - x1

            c3 = (y1 + delta, x1)
            c4 = (y2 + delta, x2)

            if not (field.contains(c3) and field.contains(c4)):
                continue

            if field[c3] == "#" and field[c4] == "#":
                num_squares += 1

    return num_squares


def solve_b(input_string: str):
    field = parse_input(input_string)

    num_squares = 0

    for (y1, x1), char in field.enumerate():
        if char != "#":
            continue

        for y2, x2 in product(range(y1, field.height), range(x1 + 1, field.width)):
            if field[y2, x2] != "#":
                continue

            delta_y = y2 - y1
            delta_x = x2 - x1

            c3 = (y1 + delta_x, x1 - delta_y)
            c4 = (y2 + delta_x, x2 - delta_y)

            if not (field.contains(c3) and field.contains(c4)):
                continue

            if field[c3] == "#" and field[c4] == "#":
                num_squares += 1

    return num_squares
