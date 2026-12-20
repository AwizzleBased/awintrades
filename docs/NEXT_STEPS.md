# Next steps

What to do next, in order. Update this after every change: tick or remove what is done, add what came up.

- **Last updated:** 2026-12-20, by Claude Code

---

## Waiting on Awin

- [x] **Dec 14 trade study marks (D-015).** Corrected and confirmed by Awin on Dec 20; each mark now touches its exact bar.
- [ ] **Monthly reflection.** Optional: one line in Awin's own words per month for `_data/home.yml` → `reflections`. Leave it empty if not wanted.
- [x] **Merge.** Pull request #9 merged on Dec 20 at Awin's request; the site is live.

## Done recently

- [x] **How I Trade as the Method Atlas** (D-024). On the branch; needs a pull request and merge to go live. Awin may want to supply his own line (and time) for the "Read" step.
- [x] **Hero as a featured plate** (D-023). Bigger chart, less space above, a framed title strip, the grade as the one cobalt accent. On the branch; needs a pull request and merge to go live.
- [x] **How I Trade drawings** (D-020). Pattern only; signal, entry and stop marks and the BUY/SELL stamps removed.
- [x] **Page transitions** (D-021). Slow cross-fade between pages; off with reduced motion.
- [x] **Palette rollout** (D-019). Learn, How I Trade, Community and About on the Quiet colours; cobalt trimmed to the brief's uses.
- [x] **Align the Journal** (D-018). Month page and entries on the shared shell and Quiet Discovery colours; layouts, links and link previews kept. Awin may want to look at it before merging.

## Next work (approved scope)

Nothing approved is waiting. Pick from the list below once Awin approves.

## Needs Awin's approval before starting

Nothing is waiting for approval.

## Ideas from the Dec 20 review (need Awin's approval)

- **Journal charts print onto the paper too,** like Home (D-022), so the entry pages match. CSS only.
- **Three big quotes on Home** (Dec 9 in Meet Awin, Dec 14 in the study, the closing line) use similar styling. Consider making the Dec 9 line smaller, as a margin note, so the closing quote stays the one big statement.
- **Hero intro and Meet Awin say similar things.** Awin could tighten one of them; this is his copy, so it waits for him.
- **Learn is only linked at the very end of Home.** One link from the setup atlas or the trade study ("Read the context first") would connect it, if Awin wants that wording.
- **Oregon and Japan** are in the brief but nowhere on the page. Only Awin can supply that (a photo, a line, a place name); nothing should be invented.

## Housekeeping

- [ ] Update the root `README.md` (it mentions `_layouts/site.html`, which no longer exists).
- [ ] Optional: since every page is quiet, fold the `.ar-quiet` values into `:root` in `assets/arch.css` and drop the `quiet:` flag. Purely tidying; no visible change.
- [ ] Remove `assets/site.css`: no page uses it since the Journal moved over. Ask before deleting.
