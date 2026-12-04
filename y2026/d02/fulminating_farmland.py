from collections import Counter

COLOR_POSITIONS = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def get_distance(program: str):
    distance = 0

    for char in program:
        color_position = COLOR_POSITIONS[char]

        if distance % 6 >= color_position:
            distance += 6

        distance += color_position - (distance % 6)

    return distance


def solve_a(input_string: str):
    return get_distance(input_string)


def solve_b(input_string: str):
    c = Counter(input_string)

    program = "".join(char * c[char] for char in "rvbgyo")

    return get_distance(program)
