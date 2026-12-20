# Research decision log

The Awin Market Structure Engine's decisions, newest first. Status: *active*, *pending* (waiting for Awin), *superseded*. Website decisions stay in `docs/DECISIONS.md`.

---

### R-009 · Swing Day Analyzer is optional reference material
- **Date:** 2026-12-20 · **Decided by:** Awin · **Status:** active
- **Decision:** not a development dependency. Awin will supply it separately if useful.

### R-008 · Market-behaviour research is separate from setup expectancy
- **Date:** 2026-12-20 · **Decided by:** Awin · **Status:** active
- **Decision:** foundational research (swing continuation, pullback behaviour, structural invalidation, magnet accessibility) does not wait for mechanical definitions of Awin's discretionary setups. Strategy-specific expectancy research is a separate track. (This revises point 5 of `phase0_audit.md` §5: exact setup rules are on the critical path only for the expectancy track.)

### R-007 · Sensitivity analysis in the research backlog
- **Date:** 2026-12-20 · **Decided by:** Awin · **Status:** active (backlog; not scheduled)
- **Decision:** test whether structural relationships hold across reasonable variations of the leg threshold, the swing threshold and the ADR lookback. Kept separate from source replication. Never used to optimise for profitability or to pick thresholds because their results look good. The grid of variations is fixed before it is run.

### R-006 · Awin's decisions on the Phase 0 gate
- **Date:** 2026-12-20 · **Decided by:** Awin · **Status:** active
- **Decision:** Phase 0 conditionally approved. R-001 and R-002 approved; R-003 revised; R-004 to be presented as a table (`definitions.md`); R-005 approved with amendments. Phase 1A starts after R-003 and R-004 are resolved, using synthetic data and the simplest reliable implementation. No work beyond Phase 1A without approval.

### R-005 · Replication tolerance and data splits fixed before any test
- **Date:** 2026-12-20 · **Proposed by:** Claude; amended by Awin · **Status:** active (amended)
- **Amendment (Awin):** ±2 pp is a preliminary aggregate benchmark only, never the sole criterion. Replication also needs: manually inspected session classifications, internal consistency tests, causality and non-repainting tests, sensitivity to ambiguous definitions, and documented discrepancies. The development, validation and holdout periods are frozen before empirical research begins. The historical holdout is never described as uncontaminated prospective evidence. A separate forward holdout starts after a documented research freeze date.
- **Original proposal:** Phase 1E passes if mechanical shares (categories with ≥300 days) are within ±2.0 pp of the published shares and keep the same order. Splits: development 2015-12 → 2021-12, validation 2022–2023, historical holdout 2024 → freeze date, then a forward holdout. See `phase0_audit.md` §5.4 and §7.

### R-004 · Source-faithful defaults for unresolved definitions
- **Date:** 2026-12-20 · **Proposed by:** Claude · **Status:** pending, for review as a table in `definitions.md`
- **Proposal:** defaults D1–D8. All are configurable; each is tagged "source-faithful" or "experimental".

### R-003 · Data: ES 1-minute, per contract, unadjusted, kept out of git
- **Date:** 2026-12-20 · **Proposed by:** Claude · **Status:** revised by Awin: no purchase yet. Compare sources (`data_sources.md`); keep ingestion provider-independent; develop on synthetic data, then visually validate on a smaller real-world set before acquiring full history.
- **Proposal:** 1-minute ES with contract IDs from 2015-12, or the best that Awin already has. Raw data is never committed (the repository is public, and data licences usually forbid redistribution). A committed manifest records the dataset version. pyarrow is added for Parquet. Any paid source needs Awin's approval.

### R-002 · Phase 1 is four modules, not nine
- **Date:** 2026-12-20 · **Proposed by:** Claude; approved by Awin · **Status:** active
- **Proposal:** data, sessions, volatility and structure, plus a small CLI. The other modules are added when their phase starts.

### R-001 · Where the research code lives
- **Date:** 2026-12-20 · **Proposed by:** Claude; approved by Awin · **Status:** active: option (a), a separate private repository. No licensed market data, credentials or restricted datasets are ever committed.
- **Options:** (a) a new **private** repository (recommended: keeps licensed-data risk, Python tooling and research churn away from the public website); (b) a `research/` folder in this repository, excluded from the Jekyll build, with its own pytest root.
- **Interim:** Phase 0 documents live in `docs/research/`, which is already excluded from the site build.

### R-000 · Phase 0 performed; no production code
- **Date:** 2026-12-20 · **Decided by:** Awin (the brief) · **Status:** active
- **Decision:** the audit, source register and plan only. The website, indicators and live trading rules are untouched.
