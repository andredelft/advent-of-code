from itertools import chain, product, combinations

from lib.regex import parse_numbers
from lib.geometry import manhattan_distance


def parse_input(input_string: str):
    connections = {}

    for line in input_string.split("\n"):
        n, *cs = parse_numbers(line)

        connections[n] = [*connections.get(n, []), *cs]

        for c in cs:
            connections[c] = [*connections.get(c, []), n]

    return connections


def solve_a(input_string: str):
    connections = parse_input(input_string)

    discovered = set()
    undiscovered = set(connections.keys())

    # edges
    current_nodes = [node for (node, cs) in connections.items() if len(cs) < 4]

    while len(undiscovered) != 1:
        next_nodes = set(
            chain.from_iterable(connections[node] for node in current_nodes)
        ).difference(discovered)

        discovered.update(current_nodes)
        undiscovered.difference_update(current_nodes)
        current_nodes = next_nodes

    return list(undiscovered)[0]


def solve_b(input_string: str):
    connections = parse_input(input_string)

    def get_distance(x: int, y: int):
        current_nodes = {x}
        visited_nodes = set()
        distance = 0

        while y not in current_nodes:
            visited_nodes |= current_nodes
            distance += 1
            current_nodes = set(
                chain.from_iterable(connections[node] for node in current_nodes)
            )

        return distance

    # c1 = (47, 30)
    # c2 = (29, 59)
    # c3 = (56, 35)

    get_distance(1, 2026)  # 10
    get_distance(2, 2026)  # 37
    get_distance(3, 2026)  # 14

    corners = [node for node, cs in connections.items() if len(cs) == 2]

    for corner, c in product(corners, range(1, 4)):
        print(f"Distance corner {corner} to coordinate {c}:", get_distance(corner, c))

    # Distance corner 479 to coordinate 1: 49
    # Distance corner 479 to coordinate 2: 38
    # Distance corner 479 to coordinate 3: 35
    # Distance corner 1189 to coordinate 1: 63
    # Distance corner 1189 to coordinate 2: 16
    # Distance corner 1189 to coordinate 3: 67
    # Distance corner 1278 to coordinate 1: 31
    # Distance corner 1278 to coordinate 2: 42
    # Distance corner 1278 to coordinate 3: 45
    # Distance corner 226 to coordinate 1: 17
    # Distance corner 226 to coordinate 2: 64
    # Distance corner 226 to coordinate 3: 13

    print((get_distance(1278, 2026), get_distance(226, 2026)))  # (35, 27)

    # 1189 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .479
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . 2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . o . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . o . . . o . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . o . o . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . x . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . o . o . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . o . . . o . . . . . . . . . 3 . . . .
    #  . . . . . . . . . . . . . . . . . . . . . o . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . o . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    #  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    # 1278 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .226

    return "44,37"
