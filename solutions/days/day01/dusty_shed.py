import sys
from pathlib import Path


def count_frequencies(sample: list[int]) -> dict[int, int]:
    """Returns the frequency of each distinct element in `sample`"""

    frequencies: dict[int, int] = {}

    for item in sample:
        frequencies[item] = frequencies.get(item, 0) + 1
    return frequencies


def sort_by_value(items: dict[int, int], decreasing: bool = True) -> dict[int, int]:
    return dict(sorted(items.items(), key=lambda item: item[1], reverse=decreasing))


def list_product(numbers: list[int]) -> int:
    """Returns the product of the numbers in `numbers`"""
    product = 1
    for num in numbers:
        product *= num

    return product


if __name__ == "__main__":
    input_path: Path = Path("inputs/2026/") / "day01.txt"
    with open(input_path, "r") as file:
        numbers = [int(line.strip()) for line in file if line.strip()]
        frequencies = count_frequencies(numbers)
        # Part 1:
        three_most_common = list(sort_by_value(items=frequencies))[:3]
        most_commons_product = list_product(three_most_common)
        print(most_commons_product, file=sys.stdout)
        # Part 2:
        three_less_common = list(sort_by_value(items=frequencies, decreasing=False))[:3]
        less_commons_product = list_product(three_less_common)
        print(less_commons_product, file=sys.stdout)
