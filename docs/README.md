# Project memory: start here

This folder is the shared memory for the Awin Trades website. Any assistant (Claude, ChatGPT or another) and any person working on the site uses it. Everything is plain Markdown. Files in `docs/` are not published on the website.

## Before making changes

1. Read `DESIGN_BRIEF.md`: the creative direction and the rules.
2. Read `CURRENT_STATE.md`: what is true about the site right now.
3. Read `DECISIONS.md`: what has been decided, by whom, and what was rejected.
4. Read `NEXT_STEPS.md`: what to do next and what is waiting on Awin.
5. Inspect the project files that the task touches.

## After making changes

1. Update `CURRENT_STATE.md`.
2. Add important creative decisions to `DECISIONS.md`.
3. Add technical changes to `CHANGELOG.md`.
4. Update `NEXT_STEPS.md`.
5. List every file you changed.
6. Explain what you inspected and what you chose not to change.

## Rules

- Do not silently change the creative direction.
- If a design decision conflicts with `DESIGN_BRIEF.md`, stop and explain the conflict before building it.
- `DESIGN_BRIEF.md` changes only when Awin asks.
- Never put passwords, API keys, webhook links, account balances or P&L in these files.

## Files

| File | What it holds |
|---|---|
| `DESIGN_BRIEF.md` | Creative direction, rules, palette, type, spacing, homepage blueprint |
| `CURRENT_STATE.md` | Every page's current state, the homepage structure, data files, test results, known issues |
| `DECISIONS.md` | Numbered creative decisions with status (active, superseded, pending) |
| `NEXT_STEPS.md` | Ordered to-do list, split into waiting on Awin, approved work, and needs approval |
| `CHANGELOG.md` | Technical changes by date, with files and commits |
| `arch-theme.md` | Technical notes on the shared theme and its CSS tokens |
| `superpowers/` | Older plans and specs from Dec 19 (historical) |
| `research/` | The Market Structure Engine research project (source register, audit, its own decision log). Separate from the website. |

How to post a journal entry is in `POSTING.md` at the repository root.
