from pathlib import Path
from types import SimpleNamespace

import pytest
from tools import fetch

PART1_HTML = """
<article class="day-desc">
  <h2>--- Day 1: Dusty Shed ---</h2>
  <p>Part one body.</p>
</article>
"""

PART1_AND_2_HTML = """
<article class="day-desc">
  <h2>--- Day 1: Dusty Shed ---</h2>
  <p>Part one body.</p>
</article>
<article class="day-desc">
  <h2>--- Part Two ---</h2>
  <p>Part two body.</p>
</article>
"""


def _setup_env(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    html: str,
) -> Path:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("AOC_SESSION", "test-token")
    monkeypatch.setattr(
        fetch,
        "fetch_content",
        lambda url, token: SimpleNamespace(text=html),  # type: ignore[arg-type]
    )
    raw_dir = tmp_path / "raw" / "2026"
    raw_dir.mkdir(parents=True)
    desc_path = raw_dir / "day01.md"
    desc_path.write_text("existing part 1 content", encoding="utf-8")
    return desc_path


def test_update_refreshes_existing_description_and_normalizes_heading(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    desc_path = _setup_env(tmp_path, monkeypatch, PART1_AND_2_HTML)
    inputs_dir = tmp_path / "inputs" / "2026"
    inputs_dir.mkdir(parents=True)
    input_path = inputs_dir / "day01.txt"
    input_path.write_text("123\n", encoding="utf-8")

    exit_code = fetch.main(["1", "--update"])

    assert exit_code == 0
    content = desc_path.read_text(encoding="utf-8")
    assert "# Dusty Shed (Day 1, 2026)" in content
    assert "Part one body." in content
    assert "## Part Two" in content
    assert "--- Part Two ---" not in content
    assert "Part two body." in content
    assert input_path.read_text(encoding="utf-8") == "123\n"


def test_update_preserves_existing_file_when_part2_not_unlocked(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    desc_path = _setup_env(tmp_path, monkeypatch, PART1_HTML)

    exit_code = fetch.main(["1", "--update"])

    assert exit_code == 1
    assert "Part Two is not available yet" in capsys.readouterr().err
    assert desc_path.read_text(encoding="utf-8") == "existing part 1 content"


def test_existing_file_without_force_or_part2_fails(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    desc_path = _setup_env(tmp_path, monkeypatch, PART1_AND_2_HTML)

    exit_code = fetch.main(["1"])

    assert exit_code == 1
    assert "already exists" in capsys.readouterr().err
    assert desc_path.read_text(encoding="utf-8") == "existing part 1 content"
