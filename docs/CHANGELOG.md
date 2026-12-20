# Changelog

Technical changes, newest first. One entry per change: date, what changed, the files, and the commit when there is one.

---

## 2026-12-20 · Research documents moved out of this repository
- `docs/research/` removed; the research project now lives in a separate private repository. Pointers removed from `docs/README.md` and `NEXT_STEPS.md`; `CURRENT_STATE.md` keeps one line saying it is separate. No site files changed.

## 2026-12-20 · Research: D1–D8 table and data comparison
- New `docs/research/definitions.md` (D1–D8 decision table) and `docs/research/data_sources.md` (ES data comparison). `decision_log.md`: Awin's decisions recorded (R-001, R-002 and R-005 approved; R-003 revised; R-006 to R-009 added). `phase0_audit.md`: validation note points to amended R-005. `CURRENT_STATE.md` and `NEXT_STEPS.md` updated. Docs only.

## 2026-12-20 · Research: Phase 0 audit of the Market Structure Engine
- New `docs/research/`: `source_register.md` (Zen Trading Tech sources, definitions, benchmarks, claim register), `phase0_audit.md` (repository and data audit, spec issues, proposed architecture, Phase 1A acceptance criteria), `decision_log.md` (R-000 to R-005).
- `docs/README.md`, `CURRENT_STATE.md`, `NEXT_STEPS.md`: pointers added. No site files, tests or indicators changed; no code added.

## 2026-12-20 · Pull request #10 opened
- From `claude/compassionate-gauss-l8qu18` into `main`, carrying D-023 to D-026. `docs/CURRENT_STATE.md` and `NEXT_STEPS.md` note it. No site changes.

## 2026-12-20 · Colour back on the rule
- `index.html`: the Discord invitation is wrapped in a full-width `ar-env-carbon` band; "on Discord" in a span; the join button uses `ar-btn--light`.
- `assets/arch/home.css`: `.hm-close` is a band (96px margin above, 96px padding); the invitation's top rule is gone; heading accent in `--ar-cobalt-on-dark`; body text #C9CDD6 on carbon.
- `assets/arch/how.css`: `--hw-long`, `--hw-short`, `.hw-buy` and `.hw-sell` removed, so the tags take their sheet's text colour.
- `docs/CURRENT_STATE.md`, `DECISIONS.md` (D-026), `NEXT_STEPS.md`, `arch-theme.md`, `DESIGN_BRIEF.md` (spacing note for the pause) updated.

## 2026-12-20 · Home: the record removed
- `index.html`: § 04 "The record" (session line, tick row, Journal link) removed at Awin's request; the setups teaser becomes its own § 04 "The method".
- `assets/arch/home.css`: record and tick styles removed; teaser laid out as one row (heading left, codes and link right; stacked on tablet and phone).
- `tests/test_pages.py`: record checks removed; the teaser and section labels checked.
- `docs/DESIGN_BRIEF.md` section 7, `CURRENT_STATE.md`, `DECISIONS.md` (D-025 update), `NEXT_STEPS.md` updated.

## 2026-12-20 · Home as an entrance
- `index.html`: Meet Awin keeps its first paragraph; the study drops its takeaway block; the archive section (graph, cards, month summary), the setup quadrant, the closing quote, the routine list and the "Keep exploring" links are removed; new § 04 "The record" (session count line, tick row, Journal link, setups teaser) and § 05 Discord invitation; the archive script is removed.
- `assets/arch/home.css`: archive, quadrant, closing-quote, routine and index styles removed; record, tick and teaser styles added; the invitation no longer has its own top margin.
- `_data/home.yml`: unused `closing` and `reflections` removed.
- `tests/test_pages.py`: archive, grade-graph and quadrant tests replaced by `test_home_is_an_entrance`; the closing-quote check removed.
- `docs/DESIGN_BRIEF.md` section 7 rewritten at Awin's request; `CURRENT_STATE.md`, `DECISIONS.md` (D-025, D-006 superseded), `NEXT_STEPS.md`, `arch-theme.md` updated.

## 2026-12-20 · How I Trade as the Method Atlas
- `how-i-trade/index.html`: new opening (atlas title, split lead, contents with setup links); five-step loop; rules as numbered plates with margin notes and a conceptual SVG for rule 4; atlas grid references and a locator in each sheet's bar; sheet, figure and plate numbers to A1–B2; new § 04 trade anatomy (from `_data/how.yml` and the Dec 17 post) and closing.
- `_data/how.yml` (new): Dec 17 entry, crop and ledger quotes.
- `assets/arch/how.css`: opening, loop, plates, atlas references, locator, trade and closing styles; section spacing on Home's 96/48/12 scale; loop dots ink instead of cobalt.
- `assets/arch.js`: locator links switch sheets even when their hash is already in the address bar.
- `tests/test_pages.py`: loop steps, plate numbers, the conceptual label on the rule 4 drawing, the locator, and a new test that the trade ledger quotes the entry word for word.
- `docs/CURRENT_STATE.md`, `DECISIONS.md` (D-024), `NEXT_STEPS.md`, `arch-theme.md` updated.

## 2026-12-20 · Hero chart as a featured plate
- `index.html`: hero caption split into a caption line (`.hm-latest-s`) and a grade box (`.hm-latest-g`, "Process grade" plus the grade). Same words; the test's "Latest entry · Fri, Dec 18, 2026" line unchanged.
- `assets/arch/home.css`: hero top padding 80px → `--hm-s3` (48px); intro and title block columns 1–4, chart 6–12; `.hm-latest` gets a 1px ink border and the crop loses its outline; figcaption is a two-column strip with a top rule, the grade box ruled off on the left, grade 48px (36px on phones); title 22px. Title-block rows 13px padding (9px at ≤960px). Phone: no frame, grade as a row under the caption. Meet Awin date row gap 18px → 10px.
- `docs/CURRENT_STATE.md`, `DECISIONS.md` (D-023), `NEXT_STEPS.md`, `arch-theme.md` updated.

## 2026-12-20 · Merged and live
- Pull request #9 squash-merged into `main` (d715fee) at Awin's request. GitHub Pages build succeeded; the live site serves the new design. `docs/CURRENT_STATE.md` and `NEXT_STEPS.md` updated. No site changes.

## 2026-12-20 · Dec 14 marks moved onto the right bars
- `_data/home.yml`: `study.marks` positions corrected from Awin's review. Mark 1 from (792, 404) to (732, 340), beside the opening-low bar; mark 2 from (968, 238) to (881, 222), on top of the L2 signal bar; mark 3 from (1066, 778) to (1031, 726), under the L2 entry bar after the wedge. Labels and quotes unchanged.
- `docs/DECISIONS.md` (D-015 now active), `NEXT_STEPS.md` updated.

## 2026-12-20 · Homepage refinements after the creative review
- `assets/arch/home.css`: hero and trade-study chart images get `filter: brightness(1.226); mix-blend-mode: multiply` on a paper background (grey TradingView canvas becomes the page); hero frame moved 14px off the chart with `outline-offset`; on phones both charts get a top and bottom rule. Meet Awin regrids to text in columns 1–6 and the excerpt in 8–12 beside it (tablet keeps it below). Closing links (`.hm-index`) become ruled rows, name and description side by side; the tablet two-column rules are removed.
- `docs/CURRENT_STATE.md`, `DECISIONS.md` (D-022), `NEXT_STEPS.md` (review ideas), `arch-theme.md` updated.

## 2026-12-20 · Pull request opened
- Opened pull request #9 from `claude/compassionate-gauss-l8qu18` into `main`. `docs/CURRENT_STATE.md` and `docs/NEXT_STEPS.md` note it. No site changes.

## 2026-12-20 · How I Trade drawings cleaned; page transitions
- `how-i-trade/index.html`: removed from the four drawings every `hw-mark` (including `hw-mark-sig`), `hw-entry`, `hw-stop` and `hw-other` element and the H1/H2/L1/L2/FL1/FL2/FH1/FH2, "Entry …" and "Stop …" labels (36 lines). Removed the four `hw-mx-dir` BUY/SELL stamps from the setup grid. Each drawing's `aria-label` now describes the pattern only. Written text, headings, legend, screenshots and the stepper script unchanged.
- `assets/arch/how.css`: removed the now unused `hw-mark`, `hw-mark-sig`, `hw-entry`, `hw-stop`, `hw-other` and `hw-mx-dir` rules.
- `assets/arch.css`: cross-document View Transitions (`@view-transition { navigation: auto; }` inside a no-preference reduced-motion query) and a slow root cross-fade.
- `tests/test_pages.py`: `test_how_keeps_every_setup` now checks the drawings carry no marks or signal labels, the grid has no stamps, and the written sequence is still there.
- `docs/arch-theme.md`, `CURRENT_STATE.md`, `DECISIONS.md` (D-020, D-021), `NEXT_STEPS.md` updated.

## 2026-12-20 · Headline accents confirmed
- `docs/DECISIONS.md` (D-019), `CURRENT_STATE.md`, `NEXT_STEPS.md`, `arch-theme.md`: recorded that Awin keeps the cobalt headline accents on Learn, Community and About. No site changes.

## 2026-12-20 · Quiet palette on every page
- `learn/index.html`, `how-i-trade/index.html`, `community/index.html`, `about/index.html`: added `quiet: true` to the front matter. No content or markup changed.
- `assets/arch.css`: `.ar-quiet` gains `--ar-cobalt-env` #1A2687 and `--ar-cobalt-soft` #E6E9FB; under it, `.ar-no` and `.ar-plate b` are muted or ink, and crop marks are ink. Header comment updated.
- `assets/arch/learn.css`: question numbers muted.
- `assets/arch/how.css`: timeline labels ink; rule numbers, "The sequence" headings and the step counter muted.
- `assets/arch/community.css`: "Fig." links, the plan time label and channel numbers ink.
- `assets/arch/about.css`: link underlines ink (cobalt on hover), title-block head, step numbers and lesson and "honest" labels muted, quote mark ink, revision badge ink.
- `tests/test_layout.py`: new test that all seven page types carry `ar-quiet` and theme-color #F7F7F5.
- `docs/arch-theme.md`, `CURRENT_STATE.md`, `DECISIONS.md` (D-019; D-004 closed), `NEXT_STEPS.md` updated.

## 2026-12-20 · Journal aligned with the shared design
- `assets/arch.css`: the Quiet Discovery palette moved here as the `.ar-quiet` class (tokens, plus the ink Join button and ink link underlines).
- `assets/arch/home.css`: its own palette block removed; it now only sets the `--hm-*` spacing tokens and the carbon-section link colours.
- `_layouts/arch.html`: `quiet: true` adds `ar-quiet` to the body and sets theme-color #F7F7F5; entries get `is-entry`; the footer sheet on an entry reads "Journal · <date>".
- `_includes/meta.html`: entries get the link-preview tags the old journal layout had (chart as image, takeaway as description, `og:type` article, canonical).
- `_config.yml`: post defaults now `layout: post`, `nav: journal`, `quiet: true`.
- `index.html`: `quiet: true`.
- `journal/index.html`, `_layouts/post.html`: now `layout: arch`, content wrapped in `ar-wrap jr-wrap`. No content or markup inside changed.
- `assets/arch/journal.css`: new; the Journal styles rebuilt on the shared tokens, scoped to `.is-journal`.
- Removed `_layouts/journal.html` and `assets/journal.css`.
- `tests/test_layout.py`: the Journal shell test now checks both the month page and an entry (shared header, fonts, styles, quiet palette, footer); new test for the entry's footer sheet.
- `docs/arch-theme.md`, `CURRENT_STATE.md`, `DECISIONS.md` (D-018, D-001 and D-004 updated), `NEXT_STEPS.md` updated.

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
