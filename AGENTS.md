## Mode by task
- `delivery`: infrastructure/tooling (`.pre-commit-config.yaml`, `pyproject.toml`, `tools/`, CI) and authoring `website/content/` entries from the author's notes.
- `solutions/` (code exercises): do not solve or write solutions for the author. Suggest switching to `learning` mode and using the `practice` skill; assist only by reviewing, asking questions, or checking tests the author runs.

## Before site deploy / publish
- Confirm repo docs are current: fix broken links, and update `README.md` (status table, layout, workflow notes) to match actual progress.
- Run the content guard (`uv run python tools/check_content.py website/content/2026/*.md` when present) and ensure no puzzle text or personal inputs are in public files.

## Content policy
- Follow `.agents/skills/website/SKILL.md` for any `website/content/` entry.


