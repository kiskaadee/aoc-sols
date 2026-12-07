import sys
from pathlib import Path


def find_most_common(sample: list[int], n: int = 3) -> list[int]:
    """Returns a list with the `n` most common elements from `sample`"""

    inventory: dict[int, int] = {}

    for item_id in sample:
        inventory[item_id] = inventory.get(item_id, 0) + 1

    sorted_items: dict[int, int] = dict(
        sorted(inventory.items(), key=lambda item: item[1], reverse=True)
    )

    return list(sorted_items)[:n]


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
        print(list_product(find_most_common(numbers, 3)), file=sys.stdout)
