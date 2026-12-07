from itertools import chain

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

    c1 = (47, 30)
    c2 = (29, 59)
    c3 = (56, 35)

    corners = [node for node, cs in connections.items() if len(cs) == 2]

    # return (
    #     get_distance(1, 1533),
    #     get_distance(2, 1533),
    #     get_distance(3, 1533),
    #     get_distance(1, 2026),
    #     get_distance(2, 2026),
    #     get_distance(3, 2026),
    # )

    return [[get_distance(n, node) for n in [1, 2, 3]] for node in corners]
