from solutions.days.day01 import count_frequencies, list_product, sort_by_value

day1_sample = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76,
]


def test_count_frequencies() -> None:
    sample = [1, 2, 3, 4, 5, 5, 6, 6, 6, 7]
    expected_output = {1: 1, 2: 1, 3: 1, 4: 1, 5: 2, 6: 3, 7: 1}
    assert count_frequencies(sample=sample) == expected_output
    assert count_frequencies(sample=[]) == {}


def test_sort_by_value() -> None:
    items = {1: 3, 2: 5, 3: 1}
    assert sort_by_value(items=items) == {2: 5, 1: 3, 3: 1}
    assert sort_by_value(items=items, decreasing=False) == {3: 1, 1: 3, 2: 5}


def test_find_most_common_3_chain() -> None:
    frequencies = count_frequencies(sample=day1_sample)
    assert sorted(list(sort_by_value(items=frequencies))[:3]) == sorted([76, 57, 43])


def test_find_less_common_4_chain() -> None:
    frequencies = count_frequencies(sample=day1_sample)
    assert sorted(
        list(sort_by_value(items=frequencies, decreasing=False))[:3]
    ) == sorted([45, 78, 55])


def test_list_product() -> None:
    assert list_product([]) == 1
    assert list_product([1, 2, 3]) == 6
    frequencies = count_frequencies(sample=day1_sample)
    three_most_common = list(sort_by_value(items=frequencies))[:3]
    three_less_common = list(sort_by_value(items=frequencies, decreasing=False))[:3]
    assert list_product(three_most_common) == 186276
    assert list_product(three_less_common) == 193050
