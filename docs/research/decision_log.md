# Research decision log

The Awin Market Structure Engine's decisions, newest first. Status: *active*, *pending* (waiting for Awin), *superseded*. Website decisions stay in `docs/DECISIONS.md`.

---

### R-005 · Replication tolerance and data splits fixed before any test
- **Date:** 2026-12-20 · **Proposed by:** Claude · **Status:** pending
- **Proposal:** Phase 1E passes if mechanical shares (categories with ≥300 days) are within ±2.0 pp of the published shares and keep the same order. Splits: development 2015-12 → 2021-12, validation 2022–2023, historical holdout 2024 → freeze date, then a forward holdout. See `phase0_audit.md` §5.4 and §7.

### R-004 · Source-faithful defaults for unresolved definitions
- **Date:** 2026-12-20 · **Proposed by:** Claude · **Status:** pending
- **Proposal:** defaults D1–D8 in `phase0_audit.md` §3. All are configurable; each is tagged "source-faithful" or "experimental".

### R-003 · Data: ES 1-minute, per contract, unadjusted, kept out of git
- **Date:** 2026-12-20 · **Proposed by:** Claude · **Status:** pending
- **Proposal:** 1-minute ES with contract IDs from 2015-12, or the best that Awin already has. Raw data is never committed (the repository is public, and data licences usually forbid redistribution). A committed manifest records the dataset version. pyarrow is added for Parquet. Any paid source needs Awin's approval.

### R-002 · Phase 1 is four modules, not nine
- **Date:** 2026-12-20 · **Proposed by:** Claude · **Status:** pending
- **Proposal:** data, sessions, volatility and structure, plus a small CLI. The other modules are added when their phase starts.

### R-001 · Where the research code lives
- **Date:** 2026-12-20 · **Proposed by:** Claude · **Status:** pending
- **Options:** (a) a new **private** repository (recommended: keeps licensed-data risk, Python tooling and research churn away from the public website); (b) a `research/` folder in this repository, excluded from the Jekyll build, with its own pytest root.
- **Interim:** Phase 0 documents live in `docs/research/`, which is already excluded from the site build.

### R-000 · Phase 0 performed; no production code
- **Date:** 2026-12-20 · **Decided by:** Awin (the brief) · **Status:** active
- **Decision:** the audit, source register and plan only. The website, indicators and live trading rules are untouched.
