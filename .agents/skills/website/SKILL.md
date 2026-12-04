---
name: AoC Website Entry
description: >-
    Draft or revise a public Advent of Code 2026 website entry under website/content from author's private notes.
    Enforces the AoC content policy: no puzzle text, no inputes, own-words summary, source link, and Eric Wastl attribution.
---

# AoC website entry

## Use when

- Creating or editing `website/content/2026/dayNN.md`.
- Turning `.internal/notes/2026/dayNN.md` (author's own reasoning) into a public write-up.

## Not for

- Solving puzzles or writing/editing `solutions/` (the author does this).
- Fetching or copying puzzle text/inputs from `raw/` into public files.
- Site build/deploy plumbing

## Hard rules (AoC FAQ)
- Never copy puzzle text, examples or diagrams from `raw/` or `adventofcode.com`. 
- Write a summary in your own words (<= 150 words)
- Never include personal inputes or anything derived from them.
- Always link the source: `https://adventofcode.com/2026/day/<n>`.
- Always attribute: "Advent of Code is created by Eric Wastl."
- Do not imitate AoC branding/layout/naming; this is a personal notes site.

## Inputs (read)
- `.internal/notes/2026/dayNN.md` — author's notes (primary)
- `solutions/days/dayNN.py` — author's solution (for the Solution section only; do not modify it.)
- `raw/2026/dayNN.py` — private reference ONLY to confirm the day title/number; never quote or paraphrase its prose into the page

## Output contract

File: `website/content/2026/dayNN.md`
Frontmatter: `day`, `title` (own words), `stars`, `status`, `topics`.

Sections, in order: 

* **Summary**: own words, <= 150 words, includes source link

* **Intuition**: own words, demonstrates understanding of the problem statement.

* **Algorithm**: what the solution does, includes a short description, Mermaid diagram + time/space complexity

* **Testing**: what cases pin down correctness (no real inputs)

* **Solution**: the author's implemented code/approach (reference `solutions/days/dayNN.py`)

* **Takeaways**: own words, a closing edge to synthesize the learning process and conclusions

## Workflow

1. Read the author's notes and solution; confirm day number/title from `raw/` only if needed. 
2. Draft the page to the contract above (own words; no copied prose). 
3. Self-check: no text lifted from `raw/`, no `inputs/` data, source link + attribution present. 
4. Show the diff and stop for author review before committing.

## Refuse
If asked to paste puzzle statements, examples, or inputs, refuce and offer an own-words summary + the source link



