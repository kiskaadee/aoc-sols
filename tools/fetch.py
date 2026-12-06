import argparse
import os
import sys
from dataclasses import dataclass
from pathlib import Path

import requests
from dotenv import load_dotenv


@dataclass(frozen=True, slots=True)
class FetchConfig:
    day: int
    year: int = 2026
    fetch_input: bool = False
    force: bool = False


class FetchError(Exception):
    """Domain error for failed Advent of Code HTTP fetches."""


class WriteError(Exception):
    """Domain error for failed filesystem write operations"""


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

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.HTTPError as exc:
        status = (
            exc.response.status_code if exc.response is not None else "unknown error"
        )
        if status in (400, 500) and url.endswith("/input"):
            raise FetchError(
                f"HTTP {status} for {url}: `AOC_SESSION` token may be invalid or expired."
            ) from exc
        if status == 404:
            raise FetchError(
                f"HTTP 404 for {url}: puzzle not found or not unlocked yet."
            ) from exc
        raise FetchError(f"HTTP {status} while fetching {url}.") from exc
    except requests.Timeout as exc:
        raise FetchError(f"Request timed out after 10s for {url}.") from exc
    except requests.RequestException as exc:
        raise FetchError(f"Network error while fetching {url}: {exc}") from exc

    return response


def _validate_target_path(path: Path, force: bool) -> None:
    if path.exists() and not force:
        raise WriteError(
            f"The path {path} already exists in the file system. "
            "Use the `--force` option to overwrite files."
        )


def write_file(path: Path, content: str) -> None:
    # _validate_target_path(path, force)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    except OSError as exc:
        raise WriteError(f"Failed to write {path}: {exc}") from exc


def main(argv: list[str] | None = None) -> int:
    """Entry point"""

    config = parse_args(argv)

    try:
        session_token = get_session_token()
    except OSError as e:
        print(
            f"Error initializing environment: {e} "
            "Ensure you have a .env file in your project root containing `AOC_SESSION`",
            file=sys.stderr,
        )
        return 1

    puzzle_slug = f"{config.year}/day{config.day:02d}"
    desc_path = Path("raw") / f"{puzzle_slug}.md"
    input_path = Path("inputs") / f"{puzzle_slug}.txt" if config.fetch_input else None

    try:
        _validate_target_path(desc_path, force=config.force)
        if input_path is not None:
            _validate_target_path(input_path, force=config.force)
    except WriteError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    base_url = "https://adventofcode.com"
    puzzle_url: str = f"{base_url}/{config.year}/day/{config.day}"
    try:
        puzzle_response = fetch_content(puzzle_url, session_token)
        # todo: convert raw HTML to markdown
        input_response = (
            fetch_content(f"{puzzle_url}/input", session_token)
            if config.fetch_input
            else None
        )
    except FetchError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    # print("puzzle:", len(puzzle_response.text))

    try:
        write_file(desc_path, puzzle_response.text)
        if input_path is not None and input_response is not None:
            # print("input: ", len(input_response.text))
            write_file(input_path, input_response.text)

    except WriteError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
