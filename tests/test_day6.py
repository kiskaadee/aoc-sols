from solutions.days.day06 import find_center, resolve_graph

sample_string1 = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""".strip()


def test_resolve_graph() -> None:
    assert resolve_graph(sample_string1) == {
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


def test_find_center() -> None:
    assert find_center(resolve_graph(sample_string1)) == 6
