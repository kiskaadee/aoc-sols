import pytest
from solutions.days.day06 import (
    find_center,
    find_coordinates,
    resolve_graph,
    shortest_distance,
)

SAMPLE_MANUAL = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""".strip()

SAMPLE_GRAPH: dict[int, set[int]] = {
    1: {3, 4, 6},
    2: {5, 9},
    3: {1, 8},
    4: {1, 9},
    5: {2, 6, 7},
    6: {1, 5, 8, 9},
    7: {5, 8},
    8: {3, 6, 7},
    9: {2, 4, 6},
}

PART2_GRAPH: dict[int, set[int]] = {
    1: {16, 18, 23},
    2: {3, 4, 19},
    3: {2, 14, 17},
    4: {2, 5, 11},
    5: {4, 18},
    6: {7, 12, 25},
    7: {6, 9, 21},
    8: {13, 14, 17},
    9: {7, 10, 12, 15},
    10: {9, 20, 21, 24},
    11: {4, 18, 19, 23},
    12: {6, 9, 16, 23},
    13: {8, 20, 24},
    14: {3, 8},
    15: {9, 19, 23, 24},
    16: {1, 12, 25},
    17: {3, 8, 19, 24},
    18: {1, 5, 11},
    19: {2, 11, 15, 17},
    20: {10, 13, 22},
    21: {7, 10, 22},
    22: {20, 21},
    23: {1, 11, 12, 15},
    24: {10, 13, 15, 17},
    25: {6, 16},
}


@pytest.fixture
def resolved_sample_graph() -> dict[int, set[int]]:
    """Return a freshly parsed graph from SAMPLE_MANUAL for isolated test runs."""
    return resolve_graph(SAMPLE_MANUAL)


def test_resolve_graph() -> None:
    """Verify raw adjacency text parses into a bidirectional adjacency map."""
    assert resolve_graph(SAMPLE_MANUAL) == SAMPLE_GRAPH


@pytest.mark.xfail(reason="TDD Red: feature not implemented yet")
@pytest.mark.parametrize(
    ("graph", "start", "targets", "expected"),
    [
        # Sample graph paths
        (SAMPLE_GRAPH, 6, (6,), (0,)),
        (SAMPLE_GRAPH, 6, (1, 5, 8, 9), (1, 1, 1, 1)),
        (SAMPLE_GRAPH, 3, (2, 7), (3, 3)),
        # Disconnected / missing node handling
        (SAMPLE_GRAPH, 1, (99,), (None,)),
        (SAMPLE_GRAPH, 99, (1, 2), (None, None)),
        (SAMPLE_GRAPH, 1, (), ()),
        # Part 2 graph paths
        (PART2_GRAPH, 15, (15, 1, 22), (0, 2, 4)),
    ],
)
def test_shortest_distance(
    graph: dict[int, set[int]],
    start: int,
    targets: tuple[int, ...],
    expected: tuple[int | None, ...],
) -> None:
    """Ensure shortest_distance computes exact hop counts and handles unreachable nodes."""
    assert shortest_distance(graph, start, *targets) == expected


@pytest.mark.parametrize(
    ("graph", "expected_center"),
    [
        (SAMPLE_GRAPH, 6),
        (PART2_GRAPH, 15),
    ],
)
def test_find_center(graph: dict[int, set[int]], expected_center: int) -> None:
    """Confirm find_center identifies the node minimizing maximum/total distance."""
    assert find_center(graph) == expected_center


@pytest.mark.xfail(reason="TDD Red: feature not implemented yet")
def test_find_coordinates_sample(resolved_sample_graph: dict[int, set[int]]) -> None:
    """Verify coordinate triangulation on the small sample graph."""
    result = find_coordinates(
        graph=resolved_sample_graph,
        c1=(11, 20),
        c2=(10, 22),
        c3=(12, 20),
        target=2,
    )
    assert result == (12, 22)


@pytest.mark.xfail(reason="TDD Red: feature not implemented yet")
def test_find_coordinates_part2() -> None:
    """Verify coordinate triangulation on the full Part 2 graph."""
    result = find_coordinates(
        graph=PART2_GRAPH,
        c1=(28, 49),
        c2=(26, 46),
        c3=(26, 47),
        target=12,
    )
    assert result == (29, 48)
