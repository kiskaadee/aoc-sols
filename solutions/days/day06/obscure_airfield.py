from math import isqrt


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


if __name__ == "__main__":
    print("Hello from the Airfield!")
