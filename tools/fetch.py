import argparse
import sys
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class FetchConfig:
    day: int
    year: int = 2026
    fetch_input: bool = False
    force: bool = False


def parse_args(argv: list[str] | None = None) -> FetchConfig:
    parser = argparse.ArgumentParser(
        prog="fetch",
        description="Fetch Advent of Code input and scaffold files.",
    )
    parser.add_argument(
        "day",
        type=int,
        help="Day number (1-12)",
    )
    parser.add_argument(
        "--year",
        type=int,
        default=2026,
        help="Event year (default: %(default)s)",
    )
    parser.add_argument(
        "--input",
        action="store_true",
        help="Also download and save the puzzle input file.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing input/solution files",
    )

    ns = parser.parse_args(argv)

    if not 1 <= ns.day <= 12:
        parser.error("day must be between 1 and 12")

    return FetchConfig(
        day=ns.day,
        year=ns.year,
        fetch_input=ns.input,
        force=ns.force,
    )


def main(argv: list[str] | None = None) -> int:
    config = parse_args(argv)
    print(config)
    return 0


if __name__ == "__main__":
    sys.exit(main())
