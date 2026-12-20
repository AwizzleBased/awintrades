# Awin Trades · Market Architecture theme

The theme for every page: Home, Journal, Learn, How I Trade, Community, About. (The Journal moved onto it on Dec 20, 2026.) It grew out of design Concept C, "Market Architecture", on the Awin Trades design canvas, Revision 2.

## What the site should feel like

An independent market research studio, a personal trading publication and a price action laboratory. Restrained, precise, sophisticated. A drafting table, not a trading-signals landing page.

It is a public trading journal by Awin, a price action trader in California who trades ES futures with the trend on the 5-minute chart, and grades every session on process, not profit.

## Palette (tokens in assets/arch.css)

Since Dec 20, 2026 every page uses the Quiet Discovery values from the `.ar-quiet` class (see the Home section below and `DESIGN_BRIEF.md` section 3). The older values in `:root`, listed here, only apply to a page without `quiet: true`.

- Paper `--ar-paper` #F1F0EC (warm off-white, softened so it doesn't glare): the ground. Quiet: #F7F7F5.
- Carbon `--ar-carbon` #1E2025 / ink: text, rules and the dark environments. Quiet: #101114.
- Cobalt `--ar-cobalt` #3A4C9E (muted): the accent. Quiet: #2945E8, used only as the brief allows.
- No pure white. Light surfaces use `--ar-surface`, light text on dark uses `--ar-on-dark`.

### Visual hierarchy: 60 / 30 / 10

Measured as share of page area at 1440px wide:

- **About 60% paper.** The dominant ground. Never under half a page.
- **About 30% ink.** Text, rules, and carbon environments (`.ar-env-carbon`). These are the sections that should feel weighty, such as the grade graph, the Four setups grid, the sources index and the quote.
- **About 10% cobalt, at most.** Only what should draw the eye. Under the Quiet palette that means focal points, active states, grades, hover and focus, and annotation marks; section numbers, labels, buttons and link underlines are muted or ink. A full cobalt environment (`.ar-env-cobalt`) is kept for the "Join the Discord" moment only, at most one per page (Home and Community).
- A paper panel inside a dark section uses `.ar-env-paper` so its labels read correctly.
- Long/short green and red (`--ar-long`, `--ar-short`) only for buy/sell and stops on charts.

## Type

- Archivo, a variable font with a width axis. Display sizes run wide (`wdth` 108 to 125) and heavy (700 to 800). `.ar-giant` runs condensed (`wdth` 62) for oversized numerals.
- IBM Plex Mono for labels, dates, plate numbers, grades in tables and chart annotations.
- Classes: `.ar-d1` `.ar-d2` `.ar-d3` display sizes, `.ar-lead`, `.ar-small`, `.ar-label`, `.ar-no` (cobalt section number), `.ar-mono`.

## Signature graphic language (use these, they are the brand)

- **Plates**: charts and drawings framed like plates in a research publication, with a numbered caption bar ("Plate 18.12 · 5-min MES"). `.ar-plate`, with `figcaption` or `.ar-plate-bar`.
- **Crop marks**: four corner marks around a featured figure (ink under the Quiet palette, cobalt in the older one). Add `.ar-crop`.
- **Section numbering**: "§ 01", "Sheet 03", "Fig. 2". Publication numbering in mono, muted (cobalt in the older palette).
- **Annotated drawings**: hand-built SVG candlestick or line drawings of price action, labelled like an architectural drawing (leader lines, dimension marks, phase labels such as "Bull trend", "Leg 1", "Weak, two legs", "Trend resumes"). No signal bar, H1/H2 or L1/L2 label, entry, stop or buy/sell mark on any drawing (D-008, D-020). Every drawing is labelled "Drawing, not a real session" when it is not a real chart.
- **Dimension lines**: `.ar-dim` with a centred label, to measure things ("27 sessions", "7:15 to 1:00 PT").
- **Graduated ruler**: `.ar-ruler`, a divider used once or twice a page at most.
- **Title block**: the footer is an architectural title block (in the layout).
- **The mark**: the A logo, the same as the site icon (`assets/icon/icon.svg`), in the header.

## Visual rhythm

- Do not repeat the same two-column split, bordered box, horizontal divider or grid background section after section. The previous design leaned on those too much.
- Use asymmetric compositions (for example 7/5, 8/4, or text offset to the right of a giant numeral), an occasional full-width graphic, oversized type, and selective cobalt or carbon environments.
- Every section has its own character while clearly belonging to the same system.
- Generous space. Sections typically 96 to 160px apart on desktop, 64px on phones.

## Motion and interaction

- Purposeful and restrained: charts drawing on, annotations appearing, interactive diagrams, subtle reveals. No bouncing, no parallax gimmicks, no auto-playing carousels.
- `data-reveal` on an element: it slides up a little when scrolled to. `style="--d:2"` staggers it.
- `.ar-draw` on an SVG: every element with `pathLength="1"` inside it draws on when scrolled to; `.ar-ann` children fade in after, staggered by `--d`.
- Everything must work by keyboard (real `<button>`, `<a href>`, visible focus), on phones (touch targets 44px or more, no hover-only information), and with reduced motion (the shared script shows everything at once; any page script must check `matchMedia('(prefers-reduced-motion: reduce)')`).
- Moving between pages cross-fades the whole page (cross-document View Transitions, `@view-transition` at the end of `assets/arch.css`): the old page fades out in 0.24s, the new one fades in over 0.36s. Nothing slides. Off with reduced motion; browsers without support load the page normally.
- No content may depend on JavaScript to be readable. Interactive pieces enhance content that is already in the HTML.

## Content rules

- Keep the existing words and facts on each page. Reorganise and restyle; do not invent.
- No fabricated data, testimonials, member counts, Discord messages, profits or win rates. Grades are process grades and say nothing about profit.
- No marketing clichés, no hype, no emoji, no gradient washes, no left-border cards, no stock lifestyle photos.
- Plain, honest, first-person voice, as Awin writes.

## Files

- `_layouts/arch.html`: head, header, footer (title block), shared script. Pages use `layout: arch` and set `nav:` (home, journal, learn, how, community, about). Journal entries get `layout: post`, `nav: journal` and `quiet: true` from `_config.yml`; `_layouts/post.html` sits inside `arch`. It loads `assets/arch.css` then `assets/arch/<nav>.css`. Optional `sheet:` front matter names the page in the footer title block; on an entry the sheet reads "Journal · Dec 17, 2026". Optional `quiet: true` puts the Quiet Discovery colours on the page.
- `assets/arch.css`: tokens and shared parts. Do not edit per page; page styles go in `assets/arch/<nav>.css`, prefixed by the body class (`.is-home`, `.is-how` ...) or a page-specific class prefix.
- `assets/arch.js`: menu, reveals, drawn charts.

## Home, "Quiet Discovery" (Dec 20, 2026)

- The Quiet Discovery palette is the `.ar-quiet` class in `assets/arch.css` (paper #F7F7F5, carbon #101114, cobalt #2945E8, with #9AA8FF for cobalt on carbon, #1A2687 for Community's blue invitation band, #E6E9FB for a blue wash on paper). A page opts in with `quiet: true`; since Dec 20 every page does.
- Real charts on Home print onto the paper: `filter: brightness(1.226); mix-blend-mode: multiply` lifts TradingView's grey canvas (208) to white and multiplies it into the page. Tones only (D-022).
- No invented trade markers on Home. The hero shows the newest entry's own chart (skipping the featured study's), cropped to the plot by trimming TradingView's fixed frame, and framed as a plate with a title strip (date, title, grade in a corner box) below it. The setup drawings show each pattern's shape only: no entry arrows, entry lines or leg labels.
- Cobalt on Home is kept for: the trade study's marks and pen loop, process grades, "on Discord" in the carbon invitation band (cobalt-on-dark, D-026), and hover and focus. Buttons and link underlines are ink.
- Spacing on Home uses one scale (`--hm-cap` 12, `--hm-s2` 24, `--hm-s3` 48, `--hm-sec` 96, `--hm-pause` 128, no longer used since the invitation became a carbon band). Each paper section opens with a rule and its § number.
- Learn, Fig. 1 is drawn from `_data/market_cycle.yml`: every candle's open, high, low and close, the range band, the average and the four phase labels. It is labelled a conceptual diagram, not a real trading session, and carries no entry or signal.
- `_data/home.yml` names the Meet Awin excerpt, and the featured trade study (entry, crop, marks and quotes). Every quote must be copied from the entry it names; `tests/test_pages.py` checks this.

## Journal (Dec 20, 2026)

- Month page (`journal/index.html`) and every entry (`_layouts/post.html`) use `layout: arch` with `quiet: true`: the shared header with the A mark, the title-block footer, Archivo and IBM Plex Mono.
- Styles: `assets/arch/journal.css`, all scoped to `.is-journal`, built on the shared tokens. The old `assets/journal.css` and `_layouts/journal.html` were removed.
- The layouts are the same as before: week strip, title row with the day number and grade, chart pinned left of the text from 1100px wide, takeaway, three-way pager, month calendar and entry list. The look is translated: ink rules instead of boxes, hatching for days with no entry, mono labels.
- Cobalt on the Journal: process grades, the current day in the week strip, today in the calendar, hover and focus. No orange.
- Link previews for entries (chart as the image, takeaway as the description) now come from `_includes/meta.html`.
- `assets/journal.js`, `_includes/journal-week.html` and `_includes/journal-pager.html` are unchanged.

## Learn, How I Trade, Community, About on the Quiet palette (Dec 20, 2026)

- Each page has `quiet: true`. Layouts and content are unchanged.
- Cobalt kept: the headline accent as each page's one focal point (Learn "Then the setup.", Community "Improve.", About's dash; confirmed by Awin), the giant setup code on each How I Trade card (and, since D-024, the current square in each sheet's atlas locator and the Dec 17 grade; the daily-loop dots are now ink), active states (open question, current step, selected controls, Friday recap), the "now" and goal marks on timelines, annotation leaders and dimension labels in drawings, hover and focus.
- Moved to muted or ink: section numbers (`.ar-no`), plate numbers (`.ar-plate b`), crop marks, question and rule numbers, mono labels, About's links and revision badge, Community's "Fig." links and channel numbers.
- Community's invitation band uses `--ar-cobalt-env` #1A2687: the new cobalt, deepened, so the band stays blue without being loud.
