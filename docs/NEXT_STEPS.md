# Next steps

What to do next, in order. Update this after every change: tick or remove what is done, add what came up.

- **Last updated:** 2026-12-20, by Claude Code

---

## Waiting on Awin

- [ ] **Closing line on Home.** A wavy line across the page with a cobalt "latest entry" dot. Not a trade marker, but close to the long line chart Awin rejected in the hero (D-009). Keep or remove?
- [ ] **Dec 14 trade study marks (D-015).** Confirm the three marks sit on the right bars. If not, give the corrections; the positions are in `_data/home.yml` under `study.marks`.
- [ ] **Monthly reflection.** Optional: one line in Awin's own words per month for `_data/home.yml` → `reflections`. Leave it empty if not wanted.
- [ ] **Merge.** The Dec 20 work is on branch `claude/compassionate-gauss-l8qu18` and not live. Awin decides when to open a pull request and merge.

## Next work (approved scope)

1. [ ] **Align the Journal** (D-004). Move `/journal/` and every entry page onto the shared header (A mark), title-block footer, Archivo and IBM Plex Mono, and the Quiet Discovery colours. Keep the calendar and entry layouts, the week strip, the pager, the pinned chart on wide screens, link previews and all existing links. Drop the orange accent. Cobalt only for grades, the current day and today. On hold until the homepage open questions above are settled.

## Needs Awin's approval before starting

2. [ ] **How I Trade drawings.** Its drawn setups carry four signal marks and buy/sell labels. Under D-008 these should go, but the page has not been touched. Proposal: remove the marks and labels and keep the pattern shapes, as on Home (D-012).
3. [ ] **Palette rollout.** Move Learn, How I Trade, Community and About onto the Quiet Discovery colours.
4. [ ] **Cross-page transitions.** Page-to-page View Transitions; waits on steps 1 and 3.

## Housekeeping

- [ ] Update the root `README.md` (it mentions `_layouts/site.html`, which no longer exists).
- [ ] Check whether `assets/site.css` is still used; remove it if not.
