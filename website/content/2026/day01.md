---
day: 1
title: "Frequency Counting and Extremal Products"
date: "2026-12-07"
stars: 2
status: "complete"
topics:
  - "frequency-counting"
  - "sorting"
  - "python-primitives"
---

## Summary

Day 1 ([Advent of Code 2026, Day 1](https://adventofcode.com/2026/day/1)), divided into two parts, is an inventory-analysis task over a list of integer item IDs. 

Part 1 asks for the product of the three IDs that appear **most** frequently in the list, while Part 2 flips the objective to the product of the three IDs that appear **least** frequently. Both parts reduce to the same pipeline: tally occurrences per distinct ID, order the distinct IDs by frequency, take the first three, and multiply them together.

*Advent of Code is created by Eric Wastl.*

## Intuition

While solving Part 1, my first instinct was to wrap up the first part of the pipeline into a `find_most_common(sample: list[int], n: int) -> list[int]` function which, given a list of numbers, returns a list of the `n` most frequent item IDs. 
Internally, this function converted the sample list into a hashmap with the frequencies of each ID, sorted them in non-increasing order, and packaged the hashmap's keys into a list, returning a slice of the first three elements from that list. 

Another function, `list_product(list[int]) -> int`, was used to calculate the answer product from the returned list.

When the Part 2 objective was revealed, I didn't want to duplicate the whole logic for getting the less common items; the underlying logic was the same, except the sorting order was non-decreasing. So I decided to refactor the initial implementation to derive two helpers: `count_frequencies(list[int]) -> dict[int, int]` to build the frequencies hashmap, and `sort_by_value(items: dict[int, int], decreasing: bool = True) -> dict[int, int]` to perform the sorting on the hashmap. 

These helpers allowed me not to write separate functions for "most common" and "least common" across two cases sharing the exact same underlying data transformation. The `list_product()` function was kept. 

Separating the problem into three small, single-purpose helpers—counting, sorting by value, and multiplying—keeps the logic readable and avoids duplicating code between the two parts.

I was tempted to turn `sort_by_value` into a decorator function, though I realized keeping it as a standalone function was a simpler design, because we call `sort_by_value` twice on the same `frequencies` dictionary (to sort in decreasing and non-decreasing order). Decorating `count_frequencies` locks into a coupled map->sort chain, forcing us to either call `count_frequencies(numbers)` twice (recounting the entire list) or still call a separate function for Part 2 anyway. 

From a design perspective, the non-decorated function is aligned with the Single Responsibility principle, as every function has one clear job. This makes the counting and data transformation logic easier to read, test, and reuse whenever needed.
 
## Algorithm

1. Parse non-empty lines from the input file into a list of integers.
2. Build a frequency map `dict[int, int]` counting how many times each distinct ID appears.
3. Sort the frequency map's `(id, count)` pairs by `count` (descending for Part 1, ascending for Part 2).
4. Slice the first three IDs and compute their product, starting from the multiplicative identity `1`.

```mermaid
flowchart LR
    A["Integer IDs (n items)"] --> B["count_frequencies -> dict[id, count]"]
    B --> C["sort_by_value(decreasing=True)"]
    B --> D["sort_by_value(decreasing=False)"]
    C --> E["Slice [:3] -> list_product -> Part 1"]
    D --> F["Slice [:3] -> list_product -> Part 2"]
```

- **Time complexity:** $O(n + k \log k)$, where $n$ is the number of IDs in the input and $k$ is the number of distinct IDs ($O(n)$ to count frequencies, $O(k \log k)$ to sort the distinct entries).
- **Space complexity:** $O(n + k)$ to hold the parsed ID list and frequency map.

## Testing

Correctness is pinned down in `tests/test_day1.py` using small synthetic cases and edge-case checks rather than personal puzzle inputs:

- **Empty inputs:** `count_frequencies([]) == {}` and `list_product([]) == 1` (verifying the multiplicative identity).
- **Frequency tallying:** Checking exact counts on a small list with repeated and unique IDs.
- **Sort direction:** Verifying `sort_by_value` orders keys properly for both `decreasing=True` and `decreasing=False`.
- **End-to-end chains:** Verifying the top-3 and bottom-3 selection + product pipeline against expected synthetic results.

## Solution

Implemented in `solutions/days/day01/dusty_shed.py`:

```python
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
```

## Takeaways

For this exercise my efforts were placed into prioritizing clarity and idiomatic Python syntax over premature $O(n)$ optimizations. On Advent of Code inputs of a few hundred or thousand numbers, $O(n + k \log k)$ finishes in only microseconds, and readable code is far easier to debug and maintain moving forward. 

A key takeaway was the reminder of considering invariants during test design. When I wrote the tests for `list_product`, one edge case was operating over an empty list. The product identity is `1`, so I used that value as the initialization variable for accumulating products in `list_product`. However, my test was incorrectly asserting the expression `list_product([])` as returning `0`. 

Initially, I was not sure whether I should modify the test or the function to reconcile this finding. Actually, the function returning `1` was following the standard mathematical and Python convention. `1` is the multiplicative identity, just like `0` is the additive identity. For instance, Python's built-in `math.prod([])` also returns `1` because it preserves `prod(a + b) == prod(a) * prod(b)` when `a` is empty. 

An alternative was to handle the case as a domain convention, by either returning `0` explicitly on empty list inputs, or raising a `ValueError`. But it was hard to justify why this approach would provide any advantage or close a gap given our problem statement, so I decided to adhere to standards. 


If I were challenged to treat this as a production or reusable codebase, I would consider investing effort in the following improvements:


  - **Standard library reuse:** `collections.Counter` replaces `count_frequencies` (with `Counter.most_common(3)` for Part 1), `math.prod` replaces `list_product`, and `heapq.nlargest(3, ...)` / `heapq.nsmallest(3, ...)` avoids a full $O(k \log k)$ sort when $k$ is large ($O(k \log 3)$).
  
  - **Avoid throwaway dicts:** `sort_by_value` currently builds a `dict` only for the caller to convert it with `list(...)[:3]`; returning `list[int]` (or `list[tuple[int, int]]`) directly from `sorted(...)` makes the intent more direct.

  - **Testability & file scope:** Extracting a `solve(numbers)` function from `if __name__ == "__main__":` enables end-to-end `pytest` coverage of both parts, and reading lines via `input_path.read_text().splitlines()` closes the file immediately before processing.
