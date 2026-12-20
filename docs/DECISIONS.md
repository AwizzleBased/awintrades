# Decisions

Important creative decisions, newest first. Each says what was decided, why, who decided, and whether it still holds.

**Status** is one of: *active*, *superseded* (replaced by a later decision, named), *pending* (proposed, waiting for Awin).
**Decided by** says whether Awin asked for it, or an assistant proposed it and Awin approved it.

When adding a decision: give it the next number, put it at the top, and if it replaces an older one, mark the older one superseded.

---

### D-026 · Colour back on the rule: Home's carbon band, How I Trade's tags
- **Date:** 2026-12-20 · **Decided by:** Awin ("what happened to our color rule", then "Do both" on the proposal) · **Status:** active
- **Decision:** (1) Home's Discord invitation becomes the page's one carbon band, full width, with "on Discord" in cobalt-on-dark (#9AA8FF) as its one accent and a light button. The band's edge replaces the section's top rule; it sits one section gap (96px) after § 04. (2) How I Trade's "H2 · buy", "L2 · sell" (and FL2, FH2) tags drop green and red: they now take the text colour of their sheet (ink on paper, light on carbon). Cobalt stays on the giant setup code beside them.
- **Why:** D-025 removed the archive, which was Home's only carbon section, so below the hero the page was all paper and had no cobalt below the study. The green and red tags were older styling outside the paper, carbon and cobalt palette.
- **Not changed:** Community's if/then plan figure still marks long and short in green and red (`--ar-long`, `--ar-short`); listed in `NEXT_STEPS.md`.

### D-025 · The homepage is an entrance, not a sitemap
- **Date:** 2026-12-20 · **Decided by:** Awin (the new role, sequence, what to keep and what to cut; the brief's section 7 rewritten at his request); details by Claude, approved as proposed · **Status:** active
- **Decision:** Home keeps the hero, a shorter Meet Awin (first paragraph, the Dec 9 line, "Read my story"), the Dec 14 study (chart, marks and notes, the lesson line, a link; the takeaway block is gone), a new § 04 "The record" ("27 sessions documented · Process graded, not P&L." with one small tick per session, filled traded and hollow sat out, and a Journal link, beside the teaser "Four setups. One repeatable process." with H2 · FL2 · L2 · FH2 linking into How I Trade), and § 05, the Discord invitation (heading, the existing sentence about plan, live notes and recap, the join button). Removed: the dark archive with its grade graph, cards and month summary; the setup quadrant and drawings; the closing quote; the three-step routine list; the "Keep exploring" links.
- **Why:** Home had started to duplicate the Journal, Learn, How I Trade, About and Community pages. The page is now 3,407px tall at 1440 wide (was 6,237px).
- **Update, same day:** Awin removed § 04 "The record" (the session line and tick row). The setups teaser stays as its own § 04 "The method": the line, H2 · FL2 · L2 · FH2 and "How I trade →".
- **Replaces:** D-006 (homepage blueprint). D-017's closing quote is gone too; the closing is now the invitation alone.

### D-024 · How I Trade becomes the Method Atlas
- **Date:** 2026-12-20 · **Decided by:** Awin (brief and structure; plan approved with the proposed fallbacks); layout by Claude · **Status:** active
- **Decision:** The page follows six parts: opening statement, the daily loop (Prepare → Read → Execute → Review → Journal), five numbered rule plates, the 2×2 setup atlas, one real trade, closing and navigation. All existing content is kept word for word. New words are limited to labels (section names, grid references A1–B2, margin notes, ledger labels). "Read" reuses rules R2 and R3 because Awin supplied no line for it. The old lead is split: its first sentence opens the page and its second closes it. The real trade is Dec 17 (H2, grade A, not used elsewhere), shown with no added marks; every ledger line is quoted from the entry.
- **Why:** the page should read as Awin's own manual and research record rather than a course. The plates point to where each rule shows on the site instead of illustrating it, so there is only one new drawing (rule 4) and no market-cycle picture beyond Learn's. The atlas keeps its open-in-place sheets because they already hold every setup without making the page long; the locator gives it an atlas's sense of place.
- **Open:** Awin can replace the "Read" step's line and add a time for it at any point.

### D-023 · The hero chart becomes a featured plate
- **Date:** 2026-12-20 · **Decided by:** Awin's feedback (chart too small, too much space above, wants a deliberate caption or frame, one well-placed cobalt accent); the design below by Claude · **Status:** active
- **Decision:** The hero chart spans 7 of 12 columns and sits in one ink frame with a title strip below it: date, entry title and "My chart from that session" on the left, "Process grade" and the grade large in cobalt in a corner box on the right. The hero starts 48px under the header (was 80px). Only existing words are used.
- **Why:** the plate borrows the title-block language the site already uses (the hero title block, the footer), so the chart reads as a sheet from the journal rather than a pasted screenshot. The grade is the brief's own use of cobalt (process grades), so the accent carries meaning rather than decoration, and it says what the site is about (process) in the first view.
- **Not changed:** the headline, intro and title-block text; the chart crop and print treatment (D-022); Meet Awin's layout, apart from tighter dots in its date row.

### D-022 · Homepage refinements from a strict review
- **Date:** 2026-12-20 · **Decided by:** Awin asked for a strict creative review and the highest-value refinements; the choices below by Claude · **Status:** active
- **Decision:** (1) Real charts on Home print onto the paper (grey canvas lifted and multiplied into the page; tones only). (2) Meet Awin becomes one spread, statement left and his journal line right, instead of three offset fragments. (3) The closing links become a ruled contents list instead of a four-column row.
- **Why:** the grey TradingView boxes read as pasted screenshots and were the heaviest things on a light page; printed, they read as plates in Awin's journal. Meet Awin floated in an indented column with the quote stepped below it, which read as empty rather than spacious. The four equal columns at the end were the one card row left on the page and repeated the header nav.
- **Not done, proposed instead:** see `NEXT_STEPS.md` ("Ideas from the Dec 20 review").

### D-021 · Pages cross-fade into each other
- **Date:** 2026-12-20 · **Decided by:** approved by Awin ("both"); details by Claude · **Status:** active
- **Decision:** Moving between pages uses cross-document View Transitions: a plain, slow cross-fade of the whole page (out 0.24s, in 0.36s). The header is not animated separately, because it is not sticky and would slide in from above when a link low on a page is clicked. Off with reduced motion.
- **Why:** the brief asks for motion that is little and slow (`DESIGN_BRIEF.md` section 9). Now that every page shares the shell and palette, a cross-fade makes the site feel like one publication without drawing attention to itself.

### D-020 · How I Trade drawings show the pattern only
- **Date:** 2026-12-20 · **Decided by:** approved by Awin ("both", on the proposal to remove the marks and buy/sell labels and keep the pattern shapes) · **Status:** active
- **Decision:** Removed from the four step-by-step drawings: signal-bar boxes, H1/L1 boxes, the "H1 · fails", "H2 · signal bar", "FL2 · fails too" style labels, entry and stop lines with their labels, and the other side's entry levels (dashed lines in FL2 and FH2). Removed the BUY/SELL stamps from the four sketches in the setup grid. Kept: candles, trend line, pullback zone, swing line, "Leg 1 / Leg 2", "Weak, two legs", trend labels. Each drawing's description for screen readers now describes the pattern only.
- **Kept on purpose:** the written sequence beside each drawing, the headings ("High 2 · H2 · buy"), "Bull side · buy", the legend defining signal bar and entry bar, and Awin's own chart screenshots. These are Awin's text and real charts, not marks on a drawing.
- **Why:** D-008 and `DESIGN_BRIEF.md` section 5: no invented entry, signal candle, H1, H2, stop or trade marker on a drawing. In High 2 and Low 2, step 3 now changes only the text, not the drawing; revealing a bar at that step would point at the H1 bar again.

### D-019 · Quiet palette on every page
- **Date:** 2026-12-20 · **Decided by:** approved by Awin ("Roll out palette"); the details below proposed by Claude · **Status:** active
- **Decision:** Learn, How I Trade, Community and About move onto the Quiet Discovery colours, so the whole site now shares one palette. Layouts and content are unchanged. Cobalt follows the brief: kept for each page's one focal point (the headline accent), active states, grades, timeline "now" and goal marks, annotations in drawings, hover and focus. Section numbers, plate numbers, labels, link underlines and badges go muted or ink, as on Home. Crop marks are ink. Community's invitation band is a deep cobalt (#1A2687) rather than the electric one.
- **Why:** with the brighter cobalt, the old habit of colouring every number and label blue made the pages loud and broke the "cobalt used sparingly" rule. A full band of #2945E8 (or #1E34BD, also tried) read as a saturated block competing with the headline; the old palette had kept this band "deep, not bright", and #1A2687 carries that over.
- **Headline accents confirmed:** Awin chose to keep the cobalt headline accents on Learn, Community and About ("Keep blue headlines", 2026-12-20). Home's headline stays all ink.

### D-018 · The Journal joins the shared design
- **Date:** 2026-12-20 · **Decided by:** proposed by Claude, approved by Awin ("Align the Journal next", then "continue with the website") · **Status:** active
- **Decision:** The month page and every entry use the shared header, title-block footer, Archivo and IBM Plex Mono, and the Quiet Discovery colours. The layouts stay as they were (week strip, title row, pinned chart, takeaway, pager, calendar, entry list); their look is translated into the drafting style: ink rules instead of boxes, hatching for days without an entry, mono labels. The orange accent is gone; cobalt marks only grades, the current day, today, hover and focus. Entry charts still show the whole image.
- **Why:** the Journal was the last page in the older "Open desk" style, so moving between it and Home felt like two sites. The palette moved into a shared `.ar-quiet` class so the other pages can opt in later without copying it.
- **Replaces:** D-001's look (its page structure and process grading stay).

### D-017 · No line in the homepage closing
- **Date:** 2026-12-20 · **Decided by:** Awin · **Status:** active
- **Decision:** The wavy line with the cobalt "latest entry" dot, and its two labels ("Dec 18 · latest entry", "Next session · plan by 7:15 AM PT"), are removed. The closing opens with Awin's quote.
- **Why:** the line resembled the long line chart rejected in the hero (D-009). Nothing is lost: the newest entry is linked from the hero and the archive, and the 7:15 AM plan time is in the Discord routine below.

### D-016 · The `/docs` folder is the shared project memory
- **Date:** 2026-12-20 · **Decided by:** Awin · **Status:** active
- **Decision:** Every assistant reads `DESIGN_BRIEF.md`, `CURRENT_STATE.md`, `DECISIONS.md` and `NEXT_STEPS.md` before changing the site, and afterwards updates `CURRENT_STATE.md`, `DECISIONS.md`, `CHANGELOG.md` and `NEXT_STEPS.md`. Creative direction never changes silently; a conflict with the brief is explained before anything is built.
- **Why:** Awin works on the site with more than one assistant (Claude, ChatGPT) and needs one shared, current record.
- **Replaces:** the single `PROJECT_BRIEF.md` file, whose content now lives in these files.

### D-015 · Dec 14 trade study marks
- **Date:** 2026-12-20 · **Decided by:** proposed by Claude; positions corrected and then confirmed by Awin ("Marks look right") · **Status:** active
- **Decision:** Three marks on the real Dec 14 chart, each with a quote from the entry. After Awin's corrections each mark touches its exact bar (a mark has a paper background, so it sits against the bar rather than on top of it): 1 beside the opening-low bar, where the "Daily Low" line starts; 2 directly on top of the L2 signal bar under the first "L2" label; 3 directly under the L2 entry bar after the wedge, below the red arrow. Positions in `_data/home.yml` under `study.marks`.
- **Why it matters:** the page presents these as moments on Awin's real chart, so a mark on the wrong bar would misstate what he did.

### D-014 · Learn's market-cycle diagram is conceptual and data-driven
- **Date:** 2026-12-20 · **Decided by:** Awin · **Status:** active
- **Decision:** The market-cycle teaching diagram lives on Learn, not Home. Built as SVG from explicit numbers (`_data/market_cycle.yml`), labelled "Conceptual diagram, not a real trading session", with phase labels only. The old H1, H2 signal bar and "Setup" lead were removed.
- **Why:** a conceptual illustration must never look like a real session, and must carry no trade signal.

### D-013 · One editorial spacing scale on Home
- **Date:** 2026-12-20 · **Decided by:** proposed by Claude, approved by Awin · **Status:** active
- **Decision:** 12 / 24 / 48 / 96px, and 128px once before the closing. Captions attach to their figures. Each section opens with a thin rule and its § number.
- **Why:** the old uniform 160px gaps made sections feel like isolated floating blocks.

### D-012 · Setup drawings show the pattern only
- **Date:** 2026-12-20 · **Decided by:** Awin's rule (no invented markers); arrows and entry lines removal approved in the plan; leg labels (H1, H2, L1, L2, FL1, FL2, FH1, FH2) removed by Claude under the same rule and reported afterwards · **Status:** active
- **Decision:** The four homepage drawings keep their shapes and averages, with no buy/sell arrows, entry lines or leg labels. Caption: "Drawings of each pattern, not real sessions."

### D-011 · The hero shows the newest entry's real chart
- **Date:** 2026-12-20 · **Decided by:** proposed by Claude, approved by Awin (the automatic option rather than a fixed entry) · **Status:** active
- **Decision:** The hero shows Awin's own chart from the newest entry that has one, cropped only to remove TradingView's frame, with date, title and grade attached below. Never the trade study's chart.
- **Why:** a real artifact supports "kept in public" without any trading claim, and it stays current on its own.
- **Replaces:** D-010.

### D-010 · Small candlestick study in the hero
- **Date:** 2026-12-20 · **Decided by:** proposed by Claude after Awin's correction · **Status:** superseded by D-011
- **Decision:** Four small candle groups (breakout, trend, trading range, continuation) with one cobalt signal bar.
- **Why rejected by Awin:** the blue candle and signal did not represent a real trade, and the figure felt like a generic instructional chart rather than part of Awin's identity.

### D-009 · Market-cycle line in the hero
- **Date:** 2026-12-20 · **Decided by:** proposed by Claude in the first homepage plan · **Status:** superseded by D-010, then D-011
- **Decision:** An edge-to-edge line drawing of the market cycle with an H2 dot.
- **Why rejected by Awin:** a long continuous line chart does not fit the identity; it read like a generic data visualisation.

### D-008 · No invented trade markers; label every drawing
- **Date:** 2026-12-20 · **Decided by:** Awin · **Status:** active
- **Decision:** No invented entry, signal candle, H1, H2, stop, target or trade marker anywhere. Never imply a conceptual illustration is a real session.

### D-007 · Homepage quotes are Awin's own words, verbatim
- **Date:** 2026-12-20 · **Decided by:** Awin (preserve authentic entries) · **Status:** active
- **Decision:** Every quote on the homepage is chosen in `_data/home.yml` and copied word for word from the entry it names; a test enforces it.

### D-006 · Homepage blueprint
- **Date:** 2026-12-20 · **Decided by:** Awin · **Status:** superseded by D-025
- **Decision:** Hero, Meet Awin, featured trade study, living archive, setup atlas (H2, FL2, L2, FH2 in four quadrants), closing with a Discord invitation. The hero visual is now governed by D-011.

### D-005 · Cobalt is selective
- **Date:** 2026-12-20 · **Decided by:** Awin · **Status:** active
- **Decision:** Cobalt only for important annotations, active states, process grades, directional marks, key transitions and one focal point. Buttons and link underlines are ink.

### D-004 · New palette on Home first, rest of the site later
- **Date:** 2026-12-20 · **Decided by:** proposed by Claude, approved by Awin · **Status:** active
- **Decision:** The Quiet Discovery colours are scoped to the homepage. The Journal is aligned next; the remaining pages follow in a later step.
- **Update:** the Journal now uses them too (D-018), and since D-019 every page does. This decision is complete.

### D-003 · "Quiet Discovery" direction
- **Date:** 2026-12-20 · **Decided by:** Awin · **Status:** active
- **Confirmed:** Awin confirmed `DESIGN_BRIEF.md` as the record of this direction on 2026-12-20.
- **Decision:** Evolve the site (not a redesign from scratch) toward a light, airy, minimal, cool, organic, quietly interactive look inspired by Oregon and Japan. Paper `#F7F7F5`, carbon `#101114`, electric cobalt `#2945E8`. Full brief: `DESIGN_BRIEF.md`.

### D-002 · "Market Architecture" theme for Home, Learn, How I Trade, Community, About
- **Date:** before Dec 20 (pull requests #7 and #8) · **Decided by:** Awin · **Status:** active on Learn, How I Trade, Community and About; on Home, evolved by D-003
- **Decision:** A drafting-table look: Archivo and IBM Plex Mono, ink rules, a title-block footer, the A mark, a muted cobalt. Notes: `arch-theme.md`.

### D-001 · Journal in the light "Open desk" style
- **Date:** 2026-12-19 · **Decided by:** Awin · **Status:** look superseded by D-018; the page structure (one page per day, month calendar, process grades) is still active
- **Decision:** One light page per trading day plus a month calendar; graded on process. Spec: `superpowers/specs/2026-12-19-journal-open-desk-design.md`.
