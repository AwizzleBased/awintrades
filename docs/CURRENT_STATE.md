# Current state

What is true about the site right now. Update this after every change.

- **Last updated:** 2026-12-20, by Claude Code
- **Working branch:** `claude/compassionate-gauss-l8qu18` (pushed, not merged into the main branch, no pull request yet)
- **Live site:** still shows the main branch, so none of the Dec 20 work is live yet.
- **Design brief:** `DESIGN_BRIEF.md` confirmed by Awin as a faithful record of his direction (2026-12-20).

---

## Pages

| Page | Address | Main file | Look | State |
|---|---|---|---|---|
| Home | `/` | `index.html` | Quiet Discovery | Redesigned; open questions in `NEXT_STEPS.md` |
| Journal, month calendar | `/journal/` | `journal/index.html` | Older "Open desk" style (orange accent, Bricolage Grotesque) | Not yet aligned with the shared design |
| Journal, one entry | `/journal/YYYY/MM/DD/title/` | `_layouts/post.html` | Older "Open desk" style | Not yet aligned |
| Learn | `/learn/` | `learn/index.html` | Market Architecture (older palette) | Fig. 1 rebuilt as a conceptual diagram with no signals; palette not moved over |
| How I Trade | `/how-i-trade/` | `how-i-trade/index.html` | Market Architecture | Unchanged; its drawn setups carry signal marks (see `NEXT_STEPS.md`) |
| Community | `/community/` | `community/index.html` | Market Architecture | Unchanged |
| About | `/about/` | `about/index.html` | Market Architecture | Unchanged |

Home uses the Quiet Discovery colours, scoped to that page only. The other Market Architecture pages use the older, muted palette (cobalt `#3A4C9E`, paper `#F1F0EC`), described in `arch-theme.md`.

## Homepage, top to bottom

1. **Hero.** Headline, intro and title block on the left. On the right, the newest journal entry's own chart (now Dec 18), cropped to the plot, with its date, title (link) and process grade directly under it. It follows new posts automatically, skips entries without a chart, and never repeats the trade study's chart.
2. **§ 02 Meet Awin.** Awin's two paragraphs, "Read my story →", and one quote from the Dec 9 entry.
3. **§ 03 A difficult day, studied.** The Dec 14 chart with three numbered marks and a pen loop, a note per mark quoting the entry, the insight, the takeaway and a link.
4. **§ 04 The archive** (dark). Grade graph of all sessions, a card for the selected one, and the latest month's summary.
5. **§ 05 The four setups.** H2, FL2, L2, FH2 in a grid. Drawings show the pattern's shape only.
6. **Closing.** After one 128px pause: Awin's closing quote, then (96px below) the Discord invitation with the daily routine, and links to Journal, Learn, How I Trade and About. The wavy line that used to open this section was removed (D-017).

Spacing follows the scale in `DESIGN_BRIEF.md` section 8. Measured on desktop: every section gap 96px, parts inside sections 48px, captions 12px, one 128px pause before the closing. Page height 6,164px at 1440 wide.

## Learn, Fig. 1

A market-cycle diagram drawn from `_data/market_cycle.yml`: 27 candles (open, high, low, close), a trading-range band, a 20-bar average and four phase labels (Spike, Channel, Trading range, Breakout). Caption: "Conceptual diagram, not a real trading session". No entry, signal, H1 or H2.

## Data files

- `_data/home.yml`: the homepage's choices (Meet Awin quote, trade study with crop and marks, the closing quote, empty `reflections`). Every quote is copied word for word from its entry; a test checks this.
- `_data/market_cycle.yml`: the Learn diagram's numbers.

## Journal content

27 entries, Nov 10 to Dec 18, 2026 (20 traded, 7 sat out). How to post: `POSTING.md`. New entries are posted to Discord automatically.

## Checks (last run 2026-12-20)

- 45 tests pass (`python3 -m pytest -q`).
- Browser checks pass (`tests/browser_check.mjs`): no sideways scrolling on any page on a phone, journal routing and pinned chart work.
- Accessibility scan (axe): no problems on Home and Learn, desktop and phone.

## Docs in this folder

- `README.md`: how to use this folder.
- `DESIGN_BRIEF.md`, `CURRENT_STATE.md`, `DECISIONS.md`, `NEXT_STEPS.md`, `CHANGELOG.md`: the shared project memory.
- `arch-theme.md`: technical notes on the shared theme and its tokens (Market Architecture, plus a Home section).
- `superpowers/`: older plans and specs from Dec 19 (the "Open desk" journal and site). Historical; they no longer describe the current direction.

## Known issues

- `README.md` at the repository root is out of date: it mentions `_layouts/site.html`, which no longer exists.
- `assets/site.css` appears unused.
