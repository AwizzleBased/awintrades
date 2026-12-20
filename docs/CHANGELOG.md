# Changelog

Technical changes, newest first. One entry per change: date, what changed, the files, and the commit when there is one.

---

## 2026-12-20 · Closing line removed from Home
- `index.html`: removed the closing's line drawing, cobalt dot and its two labels (`hm-close-mark`).
- `assets/arch/home.css`: removed their styles; the closing quote now has no top margin, so the section opens after exactly one 128px pause. Header comment updated (cobalt no longer used for a closing dot).
- `tests/test_pages.py`: `test_home_follows_the_newest_entry` no longer looks for the closing link; it now checks that when the newest entry has no chart, the hero keeps the newest chart and labels it "From the journal".
- `docs/arch-theme.md`, `docs/CURRENT_STATE.md`, `docs/DECISIONS.md` (D-017), `docs/NEXT_STEPS.md` updated.

## 2026-12-20 · Design brief confirmed
- `docs/CURRENT_STATE.md`, `docs/DECISIONS.md` (D-003): noted that Awin confirmed `DESIGN_BRIEF.md`. No site changes.

## 2026-12-20 · Shared project memory in `/docs`
- Added `docs/README.md`, `DESIGN_BRIEF.md`, `CURRENT_STATE.md`, `DECISIONS.md`, `NEXT_STEPS.md` and `CHANGELOG.md`.
- Removed `docs/PROJECT_BRIEF.md`; its content moved into the files above.
- No changes to the site's pages, styles, scripts, data or tests.

## 2026-12-20 · Project brief (commit 1fb9ac9)
- Added `docs/PROJECT_BRIEF.md` (since replaced, see above).

## 2026-12-20 · Real chart in the hero, no invented markers, one spacing scale (commit e004c81)
- `index.html`: the hero shows the newest entry's chart (Liquid picks the newest post with an `assets/journal/` image, skipping the trade study's entry), with a caption carrying the date, title link and grade. The title block moved under the intro. Setup drawings lost their `hm-sig` arrows, entry lines and leg labels.
- `assets/arch/home.css`: spacing tokens `--hm-cap`, `--hm-s2`, `--hm-s3`, `--hm-sec`, `--hm-pause` replace `--hm-gap` and one-off margins. Each section opens with a rule. The chart crop trims TradingView's frame with negative margins. Candle-figure and signal styles removed.
- `learn/index.html`: Fig. 1 is drawn by Liquid from `_data/market_cycle.yml`; H1, H2, the setup box, lead line and dimension line removed; caption "Conceptual diagram, not a real trading session".
- `_data/market_cycle.yml`: new; 27 candles (o, h, l, c), range band, average, four phases.
- `assets/arch/learn.css`: signal-mark styles removed; label sizes adjusted.
- `tests/test_pages.py`: tests for the hero chart (and its fallback when the newest entry changes), drawings without markers, and the Learn diagram matching its data with no signals.
- `docs/arch-theme.md`: Home and Learn notes updated.

## 2026-12-20 · Small candle study in the hero (commit e96fcaf)
- Replaced the hero's line drawing with a small SVG candle figure. Rejected by Awin and removed in e004c81.

## 2026-12-20 · Home "Quiet Discovery" redesign (commit c12b0aa)
- `index.html` rewritten: hero with title block, Meet Awin, the Dec 14 trade study with marks, the archive with a month summary, the setup grid, the closing and Discord invitation.
- `assets/arch/home.css` rewritten, with the Quiet Discovery palette scoped to `.is-home`.
- `_data/home.yml`: new; quotes, trade study crop and marks, closing line.
- `tests/test_pages.py`, `tests/test_links.py`: homepage tests, including a check that every quote matches its entry word for word.
- `docs/arch-theme.md`: Home section added.

## Before Dec 20
- #8: softer palette, A logo, real Discord posts, flip-card setups.
- #7: Market Architecture theme for Home, Learn, How I Trade, Community and About.
- #5: wide 1400px column on big screens.
- #4: whole site in the light "Open desk" style.
- #3: journal chart pinned beside the write-up on wide screens.
