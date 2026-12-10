import sys
from collections import deque
from math import isqrt

from solutions import set_input


def _node_from_line(line: str) -> tuple[int, set[int]]:
    """Parses a manual entry and returns a tuple representing a node, and connected edges"""
    node_part, edges_part = line.strip().split("-", maxsplit=1)
    node_id: int = int(node_part)
    edges: set[int] = {int(edge) for edge in edges_part.split(",") if edge.strip()}
    return node_id, edges


def _with_edge(neighbors: set[int] | None, target: int) -> set[int]:
    """Return a new neighbor set including target"""
    return (neighbors or set()) | {target}


def resolve_graph(manual: str) -> dict[int, set[int]]:
    """Parse the manual into an undirected adjacency list."""

    if not manual.strip():
        raise ValueError("Instructions manual cannot be empty")

    graph: dict[int, set[int]] = {}

    lines = manual.strip().splitlines()

    for line in lines:
        node_id, edges = _node_from_line(line)
        graph[node_id] = graph.get(node_id, set()) | edges

        for edge in edges:
            graph[edge] = _with_edge(graph.get(edge), node_id)

    return graph


def find_center(graph: dict[int, set[int]]) -> int:
    """Diagonal traversal through the grid to find the ID of the central node"""
    size = len(graph)
    if not graph:
        raise ValueError("Graph cannot be empty.")
    if size == 1:
        return next(iter(graph))
    steps = (isqrt(size) - 1) // 2
    current = next(node for node, edges in graph.items() if len(edges) == 2)
    visited = {current}

    for _ in range(steps):
        a, b = graph[current] - visited
        visited |= {a, b}
        (current,) = (graph[a] & graph[b]) - {current}

    return current


def shortest_distance(
    graph: dict[int, set[int]], start: int, *targets: int
) -> tuple[int | None, ...]:
    """Calculates the shortest distances from a start node to multiple target nodes"""
    if not targets:
        return ()
    distances: dict[int, int] = {
        start: 0,
    }
    remaining: set[int] = set(targets) - {start}
    to_visit: deque[int] = deque([start])

    while to_visit and remaining:
        current = to_visit.popleft()
        next_dist = distances[current] + 1

        for neighbor in graph[current]:
            if neighbor not in distances:
                distances[neighbor] = next_dist
                remaining.discard(neighbor)
                if not remaining:
                    break
                to_visit.append(neighbor)
    return tuple(distances.get(target) for target in targets)


def manhattan_perimeter_scanline(x: int, y: int, d: int) -> list[tuple[int, int]]:
    if d < 0:
        raise ValueError("Distance `d`  must be a non-negative integer")
    if d == 0:
        return [(x, y)]

    points: list[tuple[int, int]] = []
    for dy in range(-d, d + 1):
        dx = d - abs(dy)
        points.append((x - dx, y + dy))
        if dx != 0:
            points.append((x + dx, y + dy))
    return points


def find_coordinates(
    graph: dict[int, set[int]],
    c1: tuple[int, int],
    c2: tuple[int, int],
    c3: tuple[int, int],
    target: int,
) -> tuple[int, int]:
    """We lack a good description"""

    distances = shortest_distance(graph, target, 1, 2, 3)
    if any(d is None for d in distances):
        raise ValueError("Target is disconnected from one or more anchore nodes")

    d1, d2, d3 = (d for d in distances if d is not None)
    anchors = [(c1, d1), (c2, d2), (c3, d3)]
    anchors.sort(key=lambda item: item[1])

    (base_xy, base_d), (xy2, dist2), (xy3, dist3) = anchors

    candidates = [
        (x, y)
        for x, y in manhattan_perimeter_scanline(*base_xy, base_d)
        if abs(x - xy2[0] + abs(y - xy2[1])) == dist2
        and abs(x - xy3[0] + abs(y - xy3[1])) == dist3
    ]

    if len(candidates) != 1:
        raise ValueError(
            f"Expected 1 unique coordinate, found {len(candidates)}: {candidates}"
        )

    return candidates[0]


if __name__ == "__main__":
    print("Hello from the Airfield!")
    input_path = set_input(filename="day06.txt")

    with open(input_path, "r") as file:
        # Part 1: What is the ID of the light exactly in the middle of the grid?
        ls_graph = resolve_graph(manual=file.read())
        middle_light_id = find_center(ls_graph)
        print(f"Middle light ID: {middle_light_id}", file=sys.stdout)
