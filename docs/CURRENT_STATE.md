# Current state

What is true about the site right now. Update this after every change.

- **Last updated:** 2026-12-20, by Claude Code
- **Main branch:** all Dec 20 work merged in pull request #9 (squash commit d715fee), https://github.com/AwizzleBased/awintrades/pull/9.
- **Live site:** shows it. The GitHub Pages build for d715fee succeeded, and every page serves the new design.
- **Design brief:** `DESIGN_BRIEF.md` confirmed by Awin as a faithful record of his direction (2026-12-20).

---

## Pages

| Page | Address | Main file | Look | State |
|---|---|---|---|---|
| Home | `/` | `index.html` | Quiet Discovery | Redesigned; open questions in `NEXT_STEPS.md` |
| Journal, month calendar | `/journal/` | `journal/index.html` | Quiet Discovery | Aligned with the shared design (D-018); same calendar and list |
| Journal, one entry | `/journal/YYYY/MM/DD/title/` | `_layouts/post.html` | Quiet Discovery | Aligned (D-018); same layout, week strip, pager and pinned chart |
| Learn | `/learn/` | `learn/index.html` | Quiet Discovery | Fig. 1 is a conceptual diagram with no signals; palette moved over (D-019) |
| How I Trade | `/how-i-trade/` | `how-i-trade/index.html` | Quiet Discovery | Palette moved over (D-019); drawings show the pattern only, no signal or trade marks (D-020) |
| Community | `/community/` | `community/index.html` | Quiet Discovery | Palette moved over (D-019); content unchanged |
| About | `/about/` | `about/index.html` | Quiet Discovery | Palette moved over (D-019); content unchanged |

Every page now uses the shared shell (`_layouts/arch.html`: header with the A mark, title-block footer, Archivo and IBM Plex Mono). Every page also uses the Quiet Discovery colours (the `.ar-quiet` class, switched on with `quiet: true` in each page's front matter). The older, muted palette (cobalt `#3A4C9E`, paper `#F1F0EC`) is still in `assets/arch.css` but no page uses it. How cobalt is used on each page: `arch-theme.md`, last section. Awin confirmed the cobalt headline accents on Learn, Community and About (D-019).

## Homepage, top to bottom

1. **Hero.** Headline, intro and title block on the left. On the right, the newest journal entry's own chart (now Dec 18), cropped to the plot, with its date, title (link) and process grade directly under it. It follows new posts automatically, skips entries without a chart, and never repeats the trade study's chart.
2. **§ 02 Meet Awin.** Awin's two paragraphs, "Read my story →", and one quote from the Dec 9 entry.
3. **§ 03 A difficult day, studied.** The Dec 14 chart with three numbered marks and a pen loop, a note per mark quoting the entry, the insight, the takeaway and a link.
4. **§ 04 The archive** (dark). Grade graph of all sessions, a card for the selected one, and the latest month's summary.
5. **§ 05 The four setups.** H2, FL2, L2, FH2 in a grid. Drawings show the pattern's shape only.
6. **Closing.** After one 128px pause: Awin's closing quote, then (96px below) the Discord invitation with the daily routine, and links to Journal, Learn, How I Trade and About. The wavy line that used to open this section was removed (D-017).

Spacing follows the scale in `DESIGN_BRIEF.md` section 8. Measured on desktop: every section gap 96px, parts inside sections 48px, captions 12px, one 128px pause before the closing. Page height 6,185px at 1440 wide.

### Homepage refinements after the creative review (D-022)

- The two real charts (hero and trade study) print onto the paper: TradingView's grey canvas is lifted to white and multiplied into the page, so the chart reads as ink on the journal's paper. Tones only; nothing is added or removed. The hero frame sits 14px off the chart.
- § 02 Meet Awin is one spread: Awin's two paragraphs on the left, the Dec 9 journal line beside them on the right.
- The closing links (Journal, Learn, How I Trade, About) are a ruled contents list instead of four columns.

## Learn, Fig. 1

A market-cycle diagram drawn from `_data/market_cycle.yml`: 27 candles (open, high, low, close), a trading-range band, a 20-bar average and four phase labels (Spike, Channel, Trading range, Breakout). Caption: "Conceptual diagram, not a real trading session". No entry, signal, H1 or H2.

## Journal

- **Month page:** large month title, square ‹ › buttons, the summary line, a ruled Monday-to-Friday calendar (days with no entry are hatched, today has a cobalt bar), then "Every entry in" the month as a ruled list with dates and grades.
- **Entry page:** week strip (the current day in cobalt), title row with the day number, title, date line and the cobalt process grade, the chart with "Open the full chart", the entry text, "Takeaway for tomorrow", and the pager (previous day, the month, next day). From 1100px wide the chart stays pinned on the left while the text scrolls. The footer sheet names the day ("Journal · Dec 17, 2026").
- Charts on entry pages show the whole TradingView image, as before; only the homepage hero crops it.
- Link previews (chart image, takeaway) and every old address work as before.

## How I Trade drawings

The four step-by-step drawings (H2, FL2, L2, FH2) show candles, the trend line, the pullback zone, "Leg 1 / Leg 2", "Weak, two legs" and the trend labels. The signal-bar boxes, H1/H2 and L1/L2 labels, entry and stop lines, the other side's entry levels, and the BUY/SELL stamps on the grid are gone (D-020). The written sequence beside each drawing ("1 Trend … 5 Stop"), the headings ("High 2 · H2 · buy"), the "Why I take it" text, the legend and Awin's chart screenshots are unchanged. In High 2 and Low 2, step 3 now highlights the text only; the drawing adds nothing at that step.

## Motion between pages

Clicking from one page to another cross-fades the page (D-021). Works in current Chrome, Edge and Safari; other browsers load the page as before. Off when reduced motion is on.

## Data files

- `_data/home.yml`: the homepage's choices (Meet Awin quote, trade study with crop and marks, the closing quote, empty `reflections`). Every quote is copied word for word from its entry; a test checks this.
- `_data/market_cycle.yml`: the Learn diagram's numbers.

## Journal content

27 entries, Nov 10 to Dec 18, 2026 (20 traded, 7 sat out). How to post: `POSTING.md`. New entries are posted to Discord automatically.

## Checks (last run 2026-12-20)

- 54 tests pass (`python3 -m pytest -q`), including one that every page carries the Quiet palette and one that the How I Trade drawings carry no signal, entry or stop marks.
- Page transitions checked in Chromium: they run on every page change and are off with reduced motion; no script errors.
- Browser checks pass (`tests/browser_check.mjs`): no sideways scrolling on any page on a phone, journal routing and pinned chart work.
- Accessibility scan (axe): no problems on any page (Home, Journal month and entry, Learn, How I Trade, Community, About), desktop and phone. Keyboard: every link and button on the Journal pages shows the cobalt focus ring.

## Docs in this folder

- `README.md`: how to use this folder.
- `DESIGN_BRIEF.md`, `CURRENT_STATE.md`, `DECISIONS.md`, `NEXT_STEPS.md`, `CHANGELOG.md`: the shared project memory.
- `arch-theme.md`: technical notes on the shared theme and its tokens (Market Architecture, plus a Home section).
- `superpowers/`: older plans and specs from Dec 19 (the "Open desk" journal and site). Historical; they no longer describe the current direction.

## Known issues

- `README.md` at the repository root is out of date: it mentions `_layouts/site.html`, which no longer exists.
- `assets/site.css` is no longer used by any page (the Journal was its last user). Not removed yet.
