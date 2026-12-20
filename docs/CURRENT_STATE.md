# Current state

What is true about the site right now. Update this after every change.

- **Last updated:** 2026-12-20, by Claude Code
- **Main branch:** all Dec 20 work merged in pull request #9 (squash commit d715fee), https://github.com/AwizzleBased/awintrades/pull/9.
- **Open:** pull request #10 (https://github.com/AwizzleBased/awintrades/pull/10) carries D-023 to D-026 (hero plate, How I Trade Method Atlas, Home as an entrance, colour). Not live until merged.
- **Live site:** shows the #9 work. The GitHub Pages build for d715fee succeeded, and every page serves the new design.
- **Design brief:** `DESIGN_BRIEF.md` confirmed by Awin as a faithful record of his direction (2026-12-20).

---

## Pages

| Page | Address | Main file | Look | State |
|---|---|---|---|---|
| Home | `/` | `index.html` | Quiet Discovery | Redesigned; open questions in `NEXT_STEPS.md` |
| Journal, month calendar | `/journal/` | `journal/index.html` | Quiet Discovery | Aligned with the shared design (D-018); same calendar and list |
| Journal, one entry | `/journal/YYYY/MM/DD/title/` | `_layouts/post.html` | Quiet Discovery | Aligned (D-018); same layout, week strip, pager and pinned chart |
| Learn | `/learn/` | `learn/index.html` | Quiet Discovery | Fig. 1 is a conceptual diagram with no signals; palette moved over (D-019) |
| How I Trade | `/how-i-trade/` | `how-i-trade/index.html` | Quiet Discovery | Redesigned as the Method Atlas (D-024); drawings show the pattern only (D-020) |
| Community | `/community/` | `community/index.html` | Quiet Discovery | Palette moved over (D-019); content unchanged |
| About | `/about/` | `about/index.html` | Quiet Discovery | Palette moved over (D-019); content unchanged |

Every page now uses the shared shell (`_layouts/arch.html`: header with the A mark, title-block footer, Archivo and IBM Plex Mono). Every page also uses the Quiet Discovery colours (the `.ar-quiet` class, switched on with `quiet: true` in each page's front matter). The older, muted palette (cobalt `#3A4C9E`, paper `#F1F0EC`) is still in `assets/arch.css` but no page uses it. How cobalt is used on each page: `arch-theme.md`, last section. Awin confirmed the cobalt headline accents on Learn, Community and About (D-019).

## Homepage, top to bottom

1. **Hero.** Headline, intro and title block on the left (columns 1–4). On the right (columns 6–12), the newest journal entry's own chart (now Dec 18), cropped to the plot and shown as a framed plate: the chart, then a title strip with the date, title (link) and "My chart from that session", and the process grade large in cobalt in the strip's corner box (D-023). It follows new posts automatically, skips entries without a chart, and never repeats the trade study's chart.
2. **§ 02 Meet Awin.** Awin's first paragraph ("I've spent years studying and practicing price action…"), "Read my story →", and one quote from the Dec 9 entry beside it.
3. **§ 03 A difficult day, studied.** The Dec 14 chart with three numbered marks and a pen loop, a note per mark quoting the entry, the lesson line ("Looking back, the context…") and a link to the entry.
4. **§ 04 The method.** One line, "Four setups. One repeatable process.", with H2 · FL2 · L2 · FH2 linking to their sheets on How I Trade, and "How I trade →". (The session record that sat here was removed at Awin's request.)
5. **§ 05 Discord** (the page's one carbon band, D-026). "Trade alongside me on Discord" with "on Discord" in cobalt-on-dark, the sentence about the plan, live notes and recap, a light join button and "See how a day runs →".

The page is an entrance, not a sitemap (D-025): no archive graph, setup atlas, closing quote or list of every page. Spacing follows `DESIGN_BRIEF.md` section 8: section gaps 96px, parts inside 48px, captions 12px; the carbon band starts 96px after § 04 and its edge marks the change. Page height 3,456px at 1440 wide (was 6,237px).

### Homepage refinements after the creative review (D-022)

- The two real charts (hero and trade study) print onto the paper: TradingView's grey canvas is lifted to white and multiplied into the page, so the chart reads as ink on the journal's paper. Tones only; nothing is added or removed. (The hero's frame is now the plate border, D-023.)
- § 02 Meet Awin is one spread: Awin's two paragraphs on the left, the Dec 9 journal line beside them on the right.
- (The closing links from this round were removed in D-025.)

### Hero as a featured plate (D-023)

- Less space above: the hero starts 48px under the header instead of 80px.
- The chart is wider: 7 of 12 columns instead of 5 (about 703×374px at 1440px wide, was 596×317). Intro and title block take columns 1–4; the title-block rows have a little more room so both columns end on the same line.
- The chart, its caption and the grade sit in one ink frame, like a drawing sheet with its title strip. The grade, at 48px in cobalt, is the one accent in the first view. On phones the frame drops away, the chart runs edge to edge, and the grade becomes a row under the caption.
- The Meet Awin journal line's date row is spaced tighter, so it matches the hero's caption.

## Learn, Fig. 1

A market-cycle diagram drawn from `_data/market_cycle.yml`: 27 candles (open, high, low, close), a trading-range band, a 20-bar average and four phase labels (Spike, Channel, Trading range, Breakout). Caption: "Conceptual diagram, not a real trading session". No entry, signal, H1 or H2.

## Journal

- **Month page:** large month title, square ‹ › buttons, the summary line, a ruled Monday-to-Friday calendar (days with no entry are hatched, today has a cobalt bar), then "Every entry in" the month as a ruled list with dates and grades.
- **Entry page:** week strip (the current day in cobalt), title row with the day number, title, date line and the cobalt process grade, the chart with "Open the full chart", the entry text, "Takeaway for tomorrow", and the pager (previous day, the month, next day). From 1100px wide the chart stays pinned on the left while the text scrolls. The footer sheet names the day ("Journal · Dec 17, 2026").
- Charts on entry pages show the whole TradingView image, as before; only the homepage hero crops it.
- Link previews (chart image, takeaway) and every old address work as before.

## How I Trade: the Method Atlas (D-024)

Top to bottom:
1. **Opening.** "Sheet 03 · The Awin Trades Method Atlas", the headline "How I trade", the first sentence of the old lead ("Five rules and four setups on the 5-minute ES chart."), and contents (§ 01–04, with H2 · FL2 · L2 · FH2 under § 03).
2. **§ 01 My day.** Five steps across ten columns: Prepare (was Plan; same text and time), Read (no time; text from rules R2 and R3), Execute, Review, Journal, and the dashed way back to the plan.
3. **§ 02 The rules.** Five numbered plates: a large numeral, R1–R5 with the same titles and sentences, and a margin note pointing to where the rule shows (the atlas, Learn's Fig. 1, the real trade, "every chart on this page is a 5-minute chart"). Rule 4 has the page's one new drawing: sideways, overlapping bars, labelled "Conceptual drawing, not a real session", no marks.
4. **§ 03 Four setups.** The dark 2×2 atlas, with grid references (rows A bull, B bear; columns 1 pullback, 2 failed counter-trend), so H2 is A1, FL2 A2, L2 B1, FH2 B2. A square opens that setup's full sheet in place, as before; each open sheet has a small 2×2 locator to jump to the other three. Sheets are numbered "§ 03 · A1", "Fig. A1", "Plate A1.1" and so on. Legend and the Al Brooks line unchanged. The buy/sell tags beside each setup name are ink (light on the bear side), not green and red (D-026).
5. **§ 04 One real trade.** Awin's Dec 17 chart (High 2, grade A), cropped to the session and printed onto the paper; nothing is added to it ("the marks are my own"). Beside it: the title, date, setup (linking to A1), the cobalt grade, and a ledger of his own words from the entry (Context, The setup, Against it, Management) plus the entry's takeaway, and a link to the entry. Quotes live in `_data/how.yml`; a test checks them against the entry.
6. **Closing.** After a 128px pause: the second sentence of the old lead ("The same loop every trading day, whether yesterday was green or red.") and a ruled list to Learn, Journal and Community, using their existing descriptions.

Spacing follows Home's scale (96px between sections, 48px inside, 12px to captions, one 128px pause). Page height 5,213px at 1440 wide with the atlas closed.

## How I Trade drawings

The four step-by-step drawings (H2, FL2, L2, FH2) show candles, the trend line, the pullback zone, "Leg 1 / Leg 2", "Weak, two legs" and the trend labels. The signal-bar boxes, H1/H2 and L1/L2 labels, entry and stop lines, the other side's entry levels, and the BUY/SELL stamps on the grid are gone (D-020). The written sequence beside each drawing ("1 Trend … 5 Stop"), the headings ("High 2 · H2 · buy"), the "Why I take it" text, the legend and Awin's chart screenshots are unchanged. In High 2 and Low 2, step 3 now highlights the text only; the drawing adds nothing at that step.

## Motion between pages

Clicking from one page to another cross-fades the page (D-021). Works in current Chrome, Edge and Safari; other browsers load the page as before. Off when reduced motion is on.

## Data files

- `_data/home.yml`: the homepage's choices (Meet Awin quote, trade study with crop and marks). Every quote is copied word for word from its entry; a test checks this.
- `_data/market_cycle.yml`: the Learn diagram's numbers.

## Journal content

27 entries, Nov 10 to Dec 18, 2026 (20 traded, 7 sat out). How to post: `POSTING.md`. New entries are posted to Discord automatically.

## Checks (last run 2026-12-20, after D-023)

- 54 tests pass (`python3 -m pytest -q`), including one that every page carries the Quiet palette and one that the How I Trade drawings carry no signal, entry or stop marks.
- Page transitions checked in Chromium: they run on every page change and are off with reduced motion; no script errors.
- Browser checks pass (`tests/browser_check.mjs`): no sideways scrolling on any page on a phone, journal routing and pinned chart work.
- Accessibility scan (axe): no problems on any page (Home, Journal month and entry, Learn, How I Trade, Community, About), desktop and phone. Keyboard: every link and button on the Journal pages shows the cobalt focus ring.

## Docs in this folder

- `README.md`: how to use this folder.
- `DESIGN_BRIEF.md`, `CURRENT_STATE.md`, `DECISIONS.md`, `NEXT_STEPS.md`, `CHANGELOG.md`: the shared project memory.
- `arch-theme.md`: technical notes on the shared theme and its tokens (Market Architecture, plus a Home section).
- `superpowers/`: older plans and specs from Dec 19 (the "Open desk" journal and site). Historical; they no longer describe the current direction.

## Research (separate from the site)

The Awin Market Structure Engine is in Phase 0 (audit only; no code, no market data in the repository). Documents: `docs/research/` (excluded from the site build). Phase 0 conditionally approved (R-006). Waiting on Awin: the D1–D8 table (`definitions.md`) and the data comparison (`data_sources.md`). The code will live in a separate private repository (R-001).

## Known issues

- `README.md` at the repository root is out of date: it mentions `_layouts/site.html`, which no longer exists.
- `assets/site.css` is no longer used by any page (the Journal was its last user). Not removed yet.
