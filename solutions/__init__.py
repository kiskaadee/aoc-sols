from pathlib import Path


def set_input(filename: str, year: int = 2026) -> Path:
    return Path(f"inputs/{year}") / filename
