# Next steps

What to do next, in order. Update this after every change: tick or remove what is done, add what came up.

- **Last updated:** 2026-12-20, by Claude Code

---

## Waiting on Awin

- [x] **Dec 14 trade study marks (D-015).** Corrected and confirmed by Awin on Dec 20; each mark now touches its exact bar.
- [x] **Merge.** Pull request #9 merged on Dec 20 at Awin's request; the site is live.
- [ ] **Merge #10.** https://github.com/AwizzleBased/awintrades/pull/10: hero plate, Method Atlas, Home as an entrance, colour. Waiting for Awin.

## Done recently

- [x] **Colour rule** (D-026). Home ends in one carbon band with a cobalt-on-dark accent; How I Trade's buy/sell tags are ink. On the branch.
- [x] **Home as an entrance** (D-025). Archive, setup atlas, closing quote, routine list and page links removed; a setups teaser added (the progress signal was tried and removed). On the branch; needs a pull request and merge to go live.
- [x] **How I Trade as the Method Atlas** (D-024). On the branch; needs a pull request and merge to go live. Awin may want to supply his own line (and time) for the "Read" step.
- [x] **Hero as a featured plate** (D-023). Bigger chart, less space above, a framed title strip, the grade as the one cobalt accent. On the branch; needs a pull request and merge to go live.
- [x] **How I Trade drawings** (D-020). Pattern only; signal, entry and stop marks and the BUY/SELL stamps removed.
- [x] **Page transitions** (D-021). Slow cross-fade between pages; off with reduced motion.
- [x] **Palette rollout** (D-019). Learn, How I Trade, Community and About on the Quiet colours; cobalt trimmed to the brief's uses.
- [x] **Align the Journal** (D-018). Month page and entries on the shared shell and Quiet Discovery colours; layouts, links and link previews kept. Awin may want to look at it before merging.

## Research: Market Structure Engine (waiting on Awin)

- [x] Phase 0 gate conditionally approved (R-006). R-001, R-002 and R-005 (amended) approved.
- [ ] Review the D1–D8 table (`docs/research/definitions.md`) and the data-source comparison (`docs/research/data_sources.md`). Phase 1A (synthetic data) starts after both are approved, in a new private repository.

## Next work (approved scope)

Nothing approved is waiting. Pick from the list below once Awin approves.

## Needs Awin's approval before starting

Nothing is waiting for approval.

## Ideas from the Dec 20 review (need Awin's approval)

- **Community's if/then figure** marks long and short in green and red, outside the palette. Could become ink and cobalt like How I Trade's tags (D-026).

- **Journal charts print onto the paper too,** like Home (D-022), so the entry pages match. CSS only.
- **Hero intro and Meet Awin say similar things.** Awin could tighten one of them; this is his copy, so it waits for him.
- **Learn is linked from Home only in the header now** (D-025). If Awin wants a doorway, one line in the study ("Read the context first") could link it.
- **Oregon and Japan** are in the brief but nowhere on the page. Only Awin can supply that (a photo, a line, a place name); nothing should be invented.

## Housekeeping

- [ ] Update the root `README.md` (it mentions `_layouts/site.html`, which no longer exists).
- [ ] Optional: since every page is quiet, fold the `.ar-quiet` values into `:root` in `assets/arch.css` and drop the `quiet:` flag. Purely tidying; no visible change.
- [ ] Remove `assets/site.css`: no page uses it since the Journal moved over. Ask before deleting.
