# advcode26

Personal solutions and notes for [Advent of Code 2026](https://adventofcode.com/2026), published at [roadtotech.me/advcode](https://roadtotech.me/advcode/).

> Advent of Code is created by Eric Wastl. Puzzle statements and personal inputs are kept private and excluded from this repository.

## Repository Layout

```text
advcode26/
├── solutions/        # Python (>= 3.14) puzzle solutions (solutions/days/dayNN/)
├── tests/            # pytest unit tests (fetch CLI, smoke, and day tests)
├── tools/            # CLI utilities (tools/fetch.py -> `fetch` entry point)
├── website/          # Astro static site (vp + pnpm) deployed to Cloudflare Workers
│   ├── content/2026/ # Public Markdown write-ups (dayNN.md)
│   ├── src/          # Astro content config and /advcode/ + /advcode/26/[day] pages
│   └── wrangler.jsonc# Workers Static Assets config (roadtotech.me/advcode/*)
├── raw/              # (gitignored) Local puzzle Markdown fetched for reference
└── inputs/           # (gitignored) Personal puzzle inputs
```

## Status (2026)

| Day | Title | Solution | Write-up | Notes |
| --- | --- | --- | --- | --- |
| 01 | — | — | — | Solution in progress on feature branch |

## Workflow

### Python & Puzzle Tooling (`uv`)

```bash
# Fetch puzzle description & input into gitignored raw/ and inputs/
uv run fetch <day>
uv run fetch <day> --update

# Run tests, linting, and strict type checks
uv run pytest
uv run ruff check
uv run pyright
```

### Website (`vp` + Cloudflare Workers)

All frontend commands run inside `website/`:

```bash
cd website

vp run dev      # Local dev server at http://localhost:4321/advcode/
vp check        # Format, lint, and type-check via Vite+
vp run build    # Static build into website/dist/advcode/
vp run deploy   # Build and deploy via Wrangler
```

Pushes to `main` automatically build (`pnpm run build`) and deploy (`pnpm exec wrangler deploy`) the `advcode-site` Worker to `https://roadtotech.me/advcode/`.
