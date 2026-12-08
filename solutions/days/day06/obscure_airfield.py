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


# def resolve_graph(manual: str) -> LSGraph:
#     if not manual:
#         raise ValueError("Instructions manual cannot be empty")
#     graph: list[LSNode] = []
#
#     manual_lines = sorted(manual.strip().splitlines())
#
#     for line in manual_lines:
#         node = resolve_node_from_line(line)
#         # to-do: here is the real bottleneck,
#         # say: line "7-8,9,10"; I have to:
#             # 1) evaluate if 7 is already an existing node,
#             # 2) evaluate if 8, 9, and 10 are edges of node 7,
#             # 3) evaluate whether 7 is already an edge of nodes 8, 9 and 10;
#         # this implementation also sucks because I cannot easily check whether
#         # a node root exists from a number without implementing a custom method, right?
#     return LSGraph(nodes_list=graph)
#
if __name__ == "__main__":
    print("Hello from the Airfield!")
