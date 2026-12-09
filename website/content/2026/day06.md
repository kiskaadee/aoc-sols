---
day: 6
title: "Undirected Adjacency Lists and Diagonal Grid Traversal"
date: "2026-12-09"
stars: 1
status: "in-progress"
topics:
  - "graphs"
  - "adjacency-list"
  - "grid-geometry"
  - "python-sets"
---

## Summary

Day 6 ([Advent of Code 2026, Day 6](https://adventofcode.com/2026/day/6)) describes a square grid of lights wired only to their orthogonal neighbors, given as an unsorted list of undirected connection lines (`node-neighbor1,neighbor2,...`). Part 1 asks for the ID of the light located at the exact center of the square grid. (Part 2 is still in progress.)

Instead of reconstructing the full 2D matrix, the solution models the connections as an undirected adjacency list and walks diagonally inward from any corner node to the center.

![Elves in high-vis vests trying to untangle a giant knot of airfield lights while reading the instruction manual](/advcode/images/day06-tangled-lights.webp)

*Advent of Code is created by Eric Wastl.*

## Intuition

My first instinct was that I had to jump straight from the text manual to a full 2D matrix—and maybe print the visual grid—before I could pick out the center node. On a 3×3 grid, that felt simple because the center is the only node with four neighbors. Once I saw my real input had over a thousand lines, I knew manual tracking wouldn't scale and thought I might need some kind of divide-and-conquer strategy.

Then I realized I couldn't jump directly from raw text to a 2D matrix anyway: I needed an intermediate graph representation first. My initial attempt used two `@dataclass` models—`LSNode(node_id: int, edges: list[int])` and `LSGraph(nodes_list: list[LSNode])`. Right away, I hit a bottleneck: for every line like `7-8,9,10`, I had to scan `nodes_list` to check whether `7` already existed, whether `8`, `9`, and `10` were already in `7`'s edges, and whether `7` was already registered on `8`, `9`, and `10`. Keeping a list of dataclasses meant writing custom lookup and deduplication logic by hand.

Switching to Python's `dict[int, set[int]]` (an undirected adjacency list) eliminated that entire bottleneck: dictionary keys give $O(1)$ node lookup, and `set` union (`|`) deduplicates symmetric edges automatically.

Once the graph was built, a geometric property jumped out: **each node's degree tells you where it sits on the grid**:
- Degree `2` → corner
- Degree `3` → border edge
- Degree `4` → interior

Better yet, I didn't need to reconstruct the full matrix at all for Part 1. Starting at any degree-`2` corner, its two neighbors sit one step along the top/side borders. The **unique** unvisited node connected to *both* of those neighbors is one diagonal step inward! Repeating that diagonal hop `(isqrt(N) - 1) // 2` times lands directly on the center light.

## Algorithm

1. Parse each line (`node-n1,n2,...`) into `(node_id, edges)` and insert symmetric edges into `graph: dict[int, set[int]]`.
2. Compute the number of diagonal steps from a corner to the center of a $\sqrt{N} \times \sqrt{N}$ grid: `steps = (isqrt(len(graph)) - 1) // 2`.
3. Pick any corner node (`len(edges) == 2`) and initialize `visited = {current}`.
4. For each step:
   - Take the two unvisited neighbors `a, b = graph[current] - visited`.
   - Mark `a` and `b` visited.
   - Move `current` to their shared neighbor `(graph[a] & graph[b]) - {current}`.
5. Return `current` as the center ID.

```mermaid
flowchart LR
    A["Manual lines"] --> B["resolve_graph -> dict[int, set[int]]"]
    B --> C["Find any corner (degree == 2)"]
    C --> D["Unvisited neighbors a, b"]
    D --> E["Shared neighbor (graph[a] & graph[b]) - {current}"]
    E -- "repeat (sqrt(N)-1)//2 times" --> D
    E --> F["Center node ID"]
```

- **Time complexity:** $O(V + E)$ to build the adjacency list and locate a corner, plus $O(\sqrt{V})$ for the diagonal walk. Because each grid node has degree at most $4$, $E \le 2V$, so overall runtime is linear in the number of lights, $O(V)$.
- **Space complexity:** $O(V)$ to store the adjacency list and `visited` set.

## Testing

Correctness is pinned down in `tests/test_day6.py` using a small synthetic 3×3 graph (no personal puzzle inputs):

- **`test_resolve_graph`:** Verifies that parsing an unsorted connection list produces a symmetric `dict[int, set[int]]` adjacency list with bidirectional edges.
- **`test_find_center`:** Verifies that diagonal traversal from a corner recovers the expected center node (`6`).

## Solution

Implemented in `solutions/days/day06/obscure_airfield.py`:

```python
import sys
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


if __name__ == "__main__":
    print("Hello from the Airfield!")
    input_path = set_input(filename="day06.txt")

    with open(input_path, "r") as file:
        # Part 1: What is the ID of the light exactly in the middle of the grid?
        # print(file.read())
        ls_graph = resolve_graph(manual=file.read())
        middle_light_id = find_center(ls_graph)
        print(f"Middle light ID: {middle_light_id}", file=sys.stdout)
```

## Takeaways

- **Choose the data structure that removes boilerplate:** Dropping custom `LSNode` / `LSGraph` dataclasses in favor of `dict[int, set[int]]` turned linear scans and manual deduplication into built-in dictionary lookups and set unions.
- **Solve only what's asked (for Part 1):** Reconstructing the entire 2D grid looked necessary at first, but node degrees + set intersection `(graph[a] & graph[b])` walked straight to the center in $O(\sqrt{V})$ steps. *(Part 2 may still require full grid reconstruction—we'll see!)*
- **Small Python pitfall caught:** Passing `str(file)` instead of `file.read()` to `resolve_graph` produced a confusing `ValueError` because `split("-")` split on the `-` inside `encoding='UTF-8'` in `<_io.TextIOWrapper ...>`.
