import argparse
import os
import sys
from dataclasses import dataclass

import requests
from dotenv import load_dotenv


@dataclass(frozen=True, slots=True)
class FetchConfig:
    day: int
    year: int = 2026
    fetch_input: bool = False
    force: bool = False


def parse_args(argv: list[str] | None = None) -> FetchConfig:
    parser = argparse.ArgumentParser(
        prog="fetch",
        description="Fetch Advent of Code puzzle descriptions.",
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
        help="Overwrite existing fetched files",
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


def get_session_token() -> str:
    """Load and validate the Advent of Code session token."""
    load_dotenv()
    session_token = os.getenv("AOC_SESSION", "").strip()

    if not session_token:
        raise OSError("Required environment variable `AOC_SESSION` missing or empty.")
    return session_token


def fetch_content(url: str, token: str) -> requests.Response:
    headers = {
        "User-Agent": "https://github.com/kiskaadee/aoc-sols; by kiskaadee (fcortesbio@gmail.com)",
        "Cookie": f"session={token}",
    }

    return requests.get(url, headers=headers, timeout=10)


def main(argv: list[str] | None = None) -> int:
    """Entry point"""

    config = parse_args(argv)

    try:
        session_token = get_session_token()
    except OSError as e:
        print(
            f"""Error initializing environment: {e}
Ensure you have a .env file in your project root containing:
    `AOC_SESSION=your_session_cookie_here`
"""
        )
        return 1

    print(f"Session token loaded (len={len(session_token)})")

    base_url = "https://adventofcode.com"
    puzzle_url: str = f"{base_url}/{config.year}/day/{config.day}"
    desc_path: str = f"raw/{config.year}/day{config.day:02d}.md"

    puzzle_response = fetch_content(puzzle_url, session_token)
    print(f"""Puzzle:
    STATUS: {puzzle_response.status_code}
    LEN: {len(puzzle_response.text)}
    PATH: {desc_path}
        """)

    if config.fetch_input:
        input_url = f"{base_url}/{config.year}/day/{config.day}/input"
        input_path = f"inputs/{config.year}/day{config.day:02d}.txt"
        input_response = fetch_content(input_url, session_token)
        print(f"""Inputs:
    URL: {input_url}
    STATUS: {input_response.status_code}
    LEN: {len(input_response.text)}
    PATH: {input_path}
        """)

    return 0


if __name__ == "__main__":
    sys.exit(main())
