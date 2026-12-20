# Next steps

What to do next, in order. Update this after every change: tick or remove what is done, add what came up.

- **Last updated:** 2026-12-20, by Claude Code

---

## Waiting on Awin

- [ ] **Dec 14 trade study marks (D-015).** Confirm the three marks sit on the right bars. If not, give the corrections; the positions are in `_data/home.yml` under `study.marks`.
- [ ] **Monthly reflection.** Optional: one line in Awin's own words per month for `_data/home.yml` → `reflections`. Leave it empty if not wanted.
- [ ] **Headline accents (D-019).** Optional: keep the cobalt words in the Learn, Community and About headlines, or make them ink like Home's.
- [ ] **Merge.** The Dec 20 work is on branch `claude/compassionate-gauss-l8qu18` and not live. Awin decides when to open a pull request and merge.

## Done recently

- [x] **Palette rollout** (D-019). Learn, How I Trade, Community and About on the Quiet colours; cobalt trimmed to the brief's uses.
- [x] **Align the Journal** (D-018). Month page and entries on the shared shell and Quiet Discovery colours; layouts, links and link previews kept. Awin may want to look at it before merging.

## Next work (approved scope)

Nothing approved is waiting. Pick from the list below once Awin approves.

## Needs Awin's approval before starting

2. [ ] **How I Trade drawings.** Its drawn setups carry four signal marks and buy/sell labels. Under D-008 these should go, but the page has not been touched. Proposal: remove the marks and labels and keep the pattern shapes, as on Home (D-012).
3. [ ] **Cross-page transitions.** Page-to-page View Transitions. No longer blocked: every page now shares the shell and palette.

## Housekeeping

- [ ] Update the root `README.md` (it mentions `_layouts/site.html`, which no longer exists).
- [ ] Optional: since every page is quiet, fold the `.ar-quiet` values into `:root` in `assets/arch.css` and drop the `quiet:` flag. Purely tidying; no visible change.
- [ ] Remove `assets/site.css`: no page uses it since the Journal moved over. Ask before deleting.
