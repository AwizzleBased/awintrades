# Awin Trades: project brief

One file that any person or AI assistant (Claude, ChatGPT or another) can read to understand this website and keep working on it. Plain Markdown, no code needed to read it.

- **Last updated:** 2026-12-20
- **Updated by:** Claude Code
- **Live site:** https://awizzlebased.github.io/awintrades/
- **Repository:** github.com/awizzlebased/awintrades (Jekyll on GitHub Pages)
- **Working branch:** `claude/compassionate-gauss-l8qu18` (not merged yet)

---

## How to read and edit this file

1. Read it top to bottom before changing the site.
2. After any change to the site, update this file in the same commit:
   - change the **Last updated** date and **Updated by** line at the top;
   - correct anything in sections 4 to 9 that is no longer true;
   - add one line at the top of the **Change log** (section 10).
3. Keep the headings and their numbers, so both people and assistants can find things.
4. Write facts only. If something is a guess or not yet confirmed, say so ("unconfirmed").
5. Never paste passwords, API keys, webhook links or account balances here.
6. Section 2 is the rules. Change it only when the site owner (Awin) asks.

---

## 1. What the site is

Awin Trades is a public trading journal kept by Awin, a price action trader in California. He trades ES futures on the 5-minute chart, with the trend, and writes down every session: the plan, what happened, and a grade on how well he followed his rules. The site also invites readers to a free Discord community.

It is not a product, a course or a signal service. It is education only, not financial advice.

---

## 2. Rules (from the site owner)

### Never
- Invent trading results, trades, prices or performance figures.
- Rewrite or edit Awin's journal entries without his permission.
- Show an invented entry, signal candle, H1, H2, stop, target or trade marker on a drawing.
- Present a drawing or conceptual illustration as if it were a real session.
- Turn the homepage into a sales funnel, or make it look like a generic trading SaaS or dashboard.
- Replace the identity with a completely different aesthetic.
- Build every section as the same card component.
- Use generated images for technical chart logic.
- Put account balances or P&L on the site.

### Always
- Keep Awin's journal entries exactly as written, and the current page content.
- Keep the black, white and cobalt identity and the editorial typography.
- Grade on process (did I follow my rules?), never on profit.
- Keep the page structure: Home, Journal, Learn, How I Trade, Community, About.
- Keep the site accessible (keyboard, screen readers, contrast) and responsive (phone to wide desktop).
- Label every drawing for what it is, for example "Drawing, not a real session" or "Conceptual diagram, not a real trading session".
- When a real chart appears, use Awin's own screenshot and his own markings. Add nothing to it unless the entry's text supports it, and say so in the caption.

---

## 3. Design direction: "Quiet Discovery"

Light, airy, minimal, cool and organic, quietly interactive. Inspired by travel through Oregon and Japan. Pages should feel authored, like a printed journal or an architect's drawing set, not assembled from widgets.

### Colours (homepage now; the rest of the site follows later)

| Role | Value | Use |
|---|---|---|
| Paper | `#F7F7F5` | Page background |
| Carbon / ink | `#101114` | Text, rules, the one dark section |
| Electric cobalt | `#2945E8` | Sparingly: see below |
| Cobalt on dark | `#9AA8FF` | Cobalt inside the dark section |
| Muted text | `#5E626C` | Labels, captions |
| Hairline | `#DADAD6` | Thin dividers |

Cobalt is used only for: process grades, the trade study's marks on a real chart, the selected session in the archive, the latest-entry dot in the closing, and hover and focus states. Buttons and link underlines are ink, not cobalt.

### Type
- **Archivo** (variable width) for headlines and text.
- **IBM Plex Mono** for labels, dates, captions and section numbers ("§ 02 · Meet Awin").

### Spacing scale (homepage)

| Name | Size | Use |
|---|---|---|
| caption | 12px | A figure and its caption. Captions always sit right under their figure. |
| s2 | 24px | A label and its heading, a heading and its text |
| s3 | 48px | Parts inside one section |
| section | 96px | Between sections. Each section opens with a thin rule and its § number. |
| pause | 128px | Once only, before the closing invitation |

On tablet the section gap is 80px; on phone it is 64px.

### Motion
Little and slow. Drawings may draw on when scrolled into view. Nothing loops or pulses. Everything is shown at once for people who turn on reduced motion.

---

## 4. Pages and their status

| Page | Address | File | Look | Status |
|---|---|---|---|---|
| Home | `/` | `index.html` | Quiet Discovery | Redesigned. Waiting on the open decisions in section 9. |
| Journal (month calendar) | `/journal/` | `journal/index.html` | Older "Open desk" style (orange accent) | Next: move it onto the shared header, footer, fonts and palette, keeping its calendar and entry layouts. Not started. |
| Journal entry pages | `/journal/YYYY/MM/DD/title/` | `_layouts/post.html` | Older "Open desk" style | Same as above. |
| Learn | `/learn/` | `learn/index.html` | Market Architecture (older palette) | Fig. 1 rebuilt as a conceptual market-cycle diagram with no signals. Palette not moved over yet. |
| How I Trade | `/how-i-trade/` | `how-i-trade/index.html` | Market Architecture (older palette) | Unchanged. |
| Community | `/community/` | `community/index.html` | Market Architecture (older palette) | Unchanged. |
| About | `/about/` | `about/index.html` | Market Architecture (older palette) | Unchanged. |

---

## 5. Homepage structure (top to bottom)

1. **Hero.** Headline "A trading journal, kept in public." On the left: the intro sentence and a title block (Kept by Awin, Based in California, Market ES futures, Chart 5-minute, Format Public trading journal, Written N sessions since Nov 10, 2026). On the right: **the newest entry's real chart**, cropped to the plot, with its date, title (a link) and process grade directly below. It updates by itself with each new post and never repeats the trade study's chart.
2. **§ 02 Meet Awin.** Two paragraphs in Awin's own words, "Read my story →", and one quote from the Dec 9 entry.
3. **§ 03 A difficult day, studied.** The Dec 14 entry: its real chart with three numbered marks and a pen loop, a note for each mark quoting the entry, the insight quote, the takeaway and a link to the entry.
4. **§ 04 The archive** (the one dark section). A graph of every session's process grade, a card for the selected session, and a summary of the latest month.
5. **§ 05 The four setups I trade.** H2, FL2, L2 and FH2 in a bull/bear by pullback/failed-counter-trend grid. Each has a simple drawing of the pattern's shape only (no entry arrows or labels) and links to How I Trade.
6. **Closing.** A line with the latest-entry dot and the next session, Awin's closing quote, the Discord invitation with the daily routine, and links to Journal, Learn, How I Trade and About.

---

## 6. Where things live

| What | Where |
|---|---|
| Site settings, Discord and YouTube links | `_config.yml` |
| Shared page frame (header with the A mark, title-block footer) | `_layouts/arch.html` |
| Older journal frame | `_layouts/journal.html` (to be retired when the Journal is aligned) |
| One journal entry's page | `_layouts/post.html`, with `_includes/journal-week.html` and `_includes/journal-pager.html` |
| Shared styles and scripts | `assets/arch.css`, `assets/arch.js` |
| Per-page styles | `assets/arch/home.css`, `learn.css`, `how.css`, `community.css`, `about.css` |
| Journal styles and month routing | `assets/journal.css`, `assets/journal.js` |
| Homepage choices (quotes, trade study, marks, closing line) | `_data/home.yml` |
| Learn Fig. 1 numbers (every candle, phases) | `_data/market_cycle.yml` |
| Journal entries | `_posts/YYYY-MM-DD-title.md` (how to post: `POSTING.md`) |
| Chart screenshots | `assets/journal/` |
| Design system notes (more technical) | `docs/arch-theme.md` |
| Tests | `tests/` |
| Discord auto-post | `.github/workflows/discord-journal.yml`, `.github/scripts/post_to_discord.py` |

Files in `docs/` and `tests/` are not published on the site.

---

## 7. Content model

### A journal entry
Each entry is a Markdown file in `_posts/` with this header, then the write-up:

```
---
title: Breakout above yesterday's high, High 2 at the EMA
market: MES Futures
status: traded        # or: sat out
setup: H2             # optional
grade: A-             # process grade, optional
takeaway: One line for tomorrow.   # optional
---
```

The first line of the body can be the chart screenshot. It becomes the big chart on the entry page, the picture in link previews, and the homepage hero when it is the newest entry with a chart.

### `_data/home.yml`
Holds the homepage choices: which entry the Meet Awin quote comes from, the featured trade study (entry, image size, crop, pen loop and the three marks with their quotes), the closing line, and optional monthly reflections. Every quote must be copied word for word from the entry it names; a test checks this.

### `_data/market_cycle.yml`
Every candle of the Learn diagram written out as open, high, low and close, plus the range band, the average line and the four phase labels (Spike, Channel, Trading range, Breakout). Edit the numbers here; the page draws itself from them. It must stay a conceptual diagram with no entry or signal.

---

## 8. How to check a change

Run these from the repository folder:

```
jekyll build -d _site
python3 -m pytest -q
node tests/browser_check.mjs <address of a local copy of the site>
```

The tests check, among other things:
- every page uses the shared frame and keeps its key words;
- every homepage quote matches its entry word for word;
- the homepage hero shows a real chart from the newest entry and no drawing;
- the setup drawings carry no entry arrows, entry lines or labels;
- the Learn diagram matches its data file and has no signal marks;
- journal calendar, entry pages, week strip and pager behave as before;
- no page scrolls sideways on a phone.

Last full run (2026-12-20): 45 tests passed; browser checks passed; the accessibility scan (axe) found no problems on Home and Learn, on desktop and phone.

---

## 9. Open decisions

- [ ] **Dec 14 trade study marks:** their positions on the chart were placed from the entry's text. Awin should confirm they sit on the right bars.
- [ ] **Closing line on Home:** a wavy line across the page with a cobalt "latest entry" dot. It is not a trade marker, but it resembles the long line chart that was removed from the hero. Keep or remove?
- [ ] **Monthly reflection:** `_data/home.yml` has an empty `reflections` list. Awin can add one in his own words per month, or leave it empty.
- [ ] **Journal alignment:** next task, on hold until the homepage is approved.
- [ ] **Palette rollout:** move Learn, How I Trade, Community and About onto the Quiet Discovery colours.
- [ ] **How I Trade drawings:** the drawn setups there carry signal marks and buy/sell labels (four `hw-mark-sig` marks). Under the rules in section 2 they should probably go, but they have not been changed yet.
- [ ] **README.md is out of date:** it mentions `_layouts/site.html`, which no longer exists.

---

## 10. Change log (newest first)

Add one line per change: date, what changed, and the commit if there is one.

- 2026-12-20: Added this brief (`docs/PROJECT_BRIEF.md`).
- 2026-12-20: Home hero now shows the newest entry's real chart. Setup drawings lost their entry arrows and labels. One spacing scale across the homepage. Learn Fig. 1 rebuilt from `_data/market_cycle.yml` as a conceptual diagram with no signals. (commit e004c81)
- 2026-12-20: Home hero line chart replaced with a small candle study, later rejected and removed. (commit e96fcaf)
- 2026-12-20: Home "Quiet Discovery" redesign: new palette, Meet Awin, the Dec 14 trade study, the archive month summary, the setup grid and the closing. (commit c12b0aa)
- Before Dec 20: Softer palette, A logo, real Discord posts, flip-card setups (#8). Market Architecture theme for Home, Learn, How I Trade, Community and About (#7). Wide column on big screens (#5). Light "Open desk" style (#4). Journal chart pinned beside the write-up (#3).
