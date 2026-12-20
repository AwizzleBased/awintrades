# Phase 0 audit: Awin Market Structure Engine

- **Date:** 2026-12-20 · **By:** Claude Code · **Governing spec:** `AWIN_MARKET_STRUCTURE_ENGINE_V2.md` (supplied by Awin; not yet in the repository)
- **Scope:** audit only. No production code, no data, no changes to the website or to any indicator.
- **Companion files:** `source_register.md` (sources, definitions, benchmarks, claim register) and `decision_log.md`.

---

## 1. Repository inventory

| Area | What exists | Reusable for research? |
|---|---|---|
| Website | Jekyll site for GitHub Pages: `_posts/` (27 journal entries, 10 Nov – 18 Dec 2026), `_layouts/`, `assets/`, pages, `_data/` | No computation to reuse |
| Site tests | `tests/` with pytest; `conftest.py` builds the site with Jekyll (session-scoped fixtures) | The pattern only. Research tests must **not** live in `tests/`, or every run triggers a Jekyll build. |
| Journal front matter | `market`, `status` (traded/sat out), `setup` (e.g. `H2`, `FH2, L2`), `grade`, `takeaway` | Seed for Phase 3 manual tags. No entry, stop, target, time or R fields. 20 traded sessions is far too few for statistics (see §5.6). |
| How I Trade page | Setup wording: entry above/below the signal bar, trend, pullback to the EMA, two attempts | Starting point for setup definitions. Stop and target rules are not written down. |
| Swing Day Analyzer | **Not found.** Not in this repository or its history, and not in the Notion pages returned for that search. | Need its location from Awin |
| Notion (read only) | "50% Pullback Backtesting, High 2, Low 2": about 26 ES trades, Sep–Nov 2020, with entry, exit, direction, RR, ticks, mistake flag and trade type 1–4; plus linked backtest pages | Useful as a manual-tag format. Too small and too old to test anything. |
| Python | 3.13; pandas 3.0.5, numpy 2.5.3, pytest 9.1.1 installed. Not installed: pyarrow (needed for Parquet), polars, matplotlib | pandas + numpy are enough for Phases 1A–1C |
| Market data | **None** in the repository or the container | Blocker for Phase 1E onward |

The repository is **public**. Licensed market data must never be committed here, and research code is arguably better kept outside a public website repository (decision R-001).

## 2. Data requirements and availability

**Minimum for replication (Phase 1E):** ES 5-minute OHLC (volume desirable), RTH 08:30–15:15 America/Chicago, 2015-12-01 to present, front-month, **unadjusted** prices, with the contract symbol on every bar.

**Recommended instead:** ES **1-minute** OHLCV, full Globex session, per contract, with a roll table. Why:
- 5-minute RTH bars can be built from it exactly, and the session definition stays configurable (RTH or ETH; overnight high and low for the Levels module later).
- When a 5-minute bar both extends a leg and reverses 15% ADR, the 1-minute bars inside it usually show which came first. That shrinks the ambiguity in §4.3 instead of only flagging it.
- Size is about 4M rows for 11 years: small.

**ES or MES:** use ES for structure (history back to 2015; MES only exists from May 2019; same underlying, same 0.25 tick). Use MES contract specs ($1.25 a tick) and Awin's real commissions for trade-level cost modelling in Phase 3.

**Sources (nothing is purchased without approval):**

| Source | Depth | Notes |
|---|---|---|
| Awin's own platform export (TradingView, broker, NinjaTrader or Sierra Chart) | Depends on plan | The author used TradingView exports. A continuous `ES1!` series may be back-adjusted with an unknown roll rule; per-bar contract IDs are usually missing; export limits may force many partial exports. Check the platform's terms on exporting data. |
| CME-sourced vendor, per contract (for example Databento; FirstRate Data, Kibot, Portara) | 2010s onward | Cleanest for rolls and replication. **Paid: needs approval.** Prices not quoted here. |
| Interactive Brokers API | About 2 years for expired futures | Not enough for the 2015 replication |
| yfinance `ES=F` | About 60 days of 5-minute bars | Unsuitable |

Storage: raw files outside git (a gitignored `data/` folder or another path), with a manifest (file hash, vendor, pull date, contract list, session template) committed so that every result names its dataset version.

## 3. Definitions: settled vs needs a decision

Settled by the sources (configurable all the same): ADR = mean of 8 prior completed sessions; leg reversal 15% ADR; swing 40% ADR; swing confirmed on the bar that reaches 40% from its start; swing ended on the first bar 40% back from its extreme; "undone" = 1 tick past S1's start; RTH 08:30–15:15 CT.

Needs a decision (each becomes a config value with a documented default; source-faithful defaults are marked "SF"):

| # | Question | Proposed default |
|---|---|---|
| D1 | ADR basis: RTH or full-session daily range | RTH range (SF, inferred from S7); ETH as an alternative |
| D2 | Partial sessions (early closes) in ADR, and as research days | Include in ADR; flag them; exclude from benchmark tables only if a sensitivity check shows it matters |
| D3 | Reversal comparison `>` or `>=` 0.15 × ADR, in ticks | `>` (SF, S5 says "more than"); threshold rounded to whole ticks |
| D4 | Leg origin: the open, or the first bar's high/low | The open (SF for S1); first high/low as the published alternative (S1 update) |
| D5 | One bar both extends the extreme and reverses past the threshold | Resolve with 1-minute data where available; otherwise flag the bar and run both orders. Never silently pick the favourable one. |
| D6 | Bar timestamp convention | Store bar **open** time and bar **close** time; features become available at close time |
| D7 | Roll rule | Volume crossover, or a fixed number of days before expiry if volume is unavailable; logged in the manifest |
| D8 | Start-type sequences that fit none of S1 / L1S1 / L1L2S1 / NSD | Report them as "other" with a count, rather than forcing them into a box |

## 4. Methodological limitations and sources of bias

1. **Look-ahead.** The published tree, S1's final size and day type are end-of-day facts. Live, S1's size grows until a 40% pullback ends it. Any decision feature must use the developing value at the snapshot bar. The prefix-invariance test in the spec is the right guard.
2. **Pivot vs confirmation time.** A leg's extreme is drawn on its extreme bar but is only known once price has reversed 15% ADR. 0.15 × ADR is a few points of delay in a quiet year like 2017 and roughly 10 points or more in recent years. Every structure record keeps both timestamps.
3. **OHLC ordering.** Wide bars (the open, news) can contain both a new extreme and a full reversal. The frequency must be measured, and results reported under both orders.
4. **Threshold quantisation.** 0.15 × ADR rounded to ticks, plus `>`/`>=`, decides exact-touch cases. These are tested explicitly.
5. **Origin sensitivity.** 28% of days change box with the origin convention, while the aggregate shares barely move. Aggregates can look robust while day-level classification is fragile. Always report the day-level agreement rate, not just the shares.
6. **Multiple comparisons.** Each further cut of the same 11 years adds a test. Pre-register; separate exploratory from confirmatory work.
7. **Hand labels.** Day-type statistics are not reproducible (see `source_register.md` §4).
8. **Regime dependence.** 2015–2026 includes 2018 volatility, the 2020 crash and the 2022 bear market. ADR normalisation helps but does not remove it. Report by year.

## 5. Problems with, and disagreements with, the specification

1. **"Existing Swing Day Analyzer code" is not in this repository.** Where is it? If it exists, Phase 0 should audit it before any design is fixed.
2. **The location in the brief conflicts with this repository.** `docs/` is the website's shared memory and the repository is public. For this audit, the research documents sit in `docs/research/` (unpublished, and the site's docs untouched apart from short pointers). For code, a separate **private** repository is recommended (R-001).
3. **Too much architecture up front.** Nine modules and a 25-field snapshot before a single leg is detected is premature. Proposal: four small modules for Phase 1 (§6). Add Levels, Events, Outcomes and Setups only when a phase needs them.
4. **There is no clean holdout in history.** The author's statistics cover all of 2015–2026, and Awin's beliefs come from trading recent years. A chronological split still helps against overfitting *our* thresholds, but the only uncontaminated test is **forward data after a freeze date**. Proposal: development 2015-12 → 2021-12, validation 2022–2023, historical holdout 2024 → freeze, plus a forward holdout from the freeze date. All of this to be fixed before any test is run.
5. **Phase 3 on actual trades will be underpowered.** A 2R/1R trade has an outcome standard deviation of about 1.4R. With 30 trades the standard error of expectancy is about 0.27R. Resolving a 0.2R difference between "filter" and "no filter" needs a few hundred trades. Incremental-value claims therefore need **mechanical, rule-following setup definitions** evaluated over history. Actual journal trades remain a separate, descriptive check. This puts exact setup definitions (entry, stop, target, management) on the critical path for Phase 3.
6. **H5 is largely published already.** S2 measures failed opening swings in detail. Our first job there is replication, not discovery.
7. **H1 mixes final and developing size.** The size gradient in S2 uses final S1 size, which is not available live. H1 must be framed with the developing size at a fixed observation event (S1 confirmation, for example).
8. **Phase 1E benchmarks.** Only mechanical statistics can be matched (`source_register.md` §3). Trend-day percentages cannot, and should be dropped from the replication gate.
9. **Minor.** The brief's title "Everything Can Get a Second Leg" is truncated, and that post has no statistics. The 18-bar post gives no sample, so it offers nothing to benchmark.

## 6. Proposed minimal architecture

Pending R-001 (where the code lives):

```text
awin_research/            # package
  data.py                 # load → canonical bars; validation report; manifest
  sessions.py             # session template (RTH/ETH, America/Chicago), calendar, bar_index
  volatility.py           # prior-session ADR (causal)
  structure.py            # Phase 1B/1C: leg walk + swing state machine (pure functions, per session)
  cli.py                  # `awin validate`, `awin adr`, later `awin legs`, `awin replicate`
configs/default.toml      # thresholds, session, policies (D1–D8), each tagged SF or experimental
research_tests/           # pytest, synthetic fixtures; separate from the site's tests/
```

- Dependencies: pandas, numpy, pytest; pyarrow for Parquet (free; approval asked with R-003). Nothing else until a phase needs it.
- The leg walk is inherently sequential. A plain Python loop over about 220k bars takes well under a second, so no numba or Polars.
- Determinism: every output records the config hash, the dataset manifest hash and the code version.

## 7. Phase 1A: plan and acceptance criteria

**Build:** `data.py`, `sessions.py`, `volatility.py`, the CLI for `validate` and `adr`, and synthetic fixtures.

**Acceptance gate (all required):**
1. **Canonical bar table** with: UTC timestamp, exchange-local timestamp, bar open time and bar close time, OHLC, volume (nullable), contract, `session_id` (trade date), `bar_index` (1-based).
2. **Validation report** that counts and lists: duplicates, out-of-order bars, OHLC inconsistencies (high < max(open, close), etc.), prices off the 0.25 tick, missing bars against the expected session template, out-of-session bars, early-close and holiday sessions, and DST-transition days. It never silently fixes anything: each fix is a logged policy.
3. **Session tests** on synthetic data: both 2025 DST weeks, an early close (for example the day after Thanksgiving), a holiday, a missing bar, a duplicate bar, and a roll day. RTH vs ETH yields different sessions and never mixes them.
4. **ADR tests:** ADR for session *t* uses only sessions *t−8…t−1*; it is NaN until 8 completed sessions exist; prefix invariance (appending future bars changes no earlier ADR); a hand-computed fixture matches to the tick.
5. `pytest` passes; the CLI reproduces the report from the fixtures with one command; the decision log is updated.
6. **If real data has been supplied:** a data-quality report on it (summary only, no data committed).

**Not in 1A:** legs, swings, levels, charts, events.

**Replication validation (for Phase 1E; R-005 as amended):** aggregate comparison is one of six required checks (see `decision_log.md` R-005). Preliminary aggregate benchmark: for categories with at least 300 days, our share within ±2.0 percentage points of the published share, and the same ordering of categories. Anything outside that is explained (data vendor, roll, session, origin, tie policy) before the gate passes.

## 8. Decisions needed from Awin

See `decision_log.md`, entries marked *pending*.
