# Source register: Zen Trading Tech research

Phase 0 of the Awin Market Structure Engine. Research only; nothing here is published on the website (`docs/` is excluded from the Jekyll build, but this repository is public on GitHub).

- **Compiled:** 2026-12-20, by Claude Code.
- **Method:** each page was fetched live (HTTP 200) and read by an automated reader. Figures below are transcribed from the page *text*; figures that appear only in chart images were not captured. Every count/percentage pair in the benchmark tables was re-checked arithmetically (sums and ratios agree to the stated rounding).
- **Not yet done:** a human spot-check of the key benchmark figures against the live pages. Do this before Phase 1E uses them.
- **Author of all sources:** Tim Fairweather (zentradingtech.com). Quotes are kept short; definitions are paraphrased unless in quotation marks.

Status values: `unverified` · `source verified` (we read it in the original) · `replicated` (our code, our data, matched definitions, within agreed tolerance) · `independently validated` (holds on data or periods the source did not use). Source verification is not replication.

---

## 1. Sources

| # | Title (as on site) | Published | URL | Value to this project |
|---|---|---|---|---|
| S1 | Where Does the Day Go After the First Swing? The Swing Day Type Tree | 2026-11-25 (with a same-day update) | https://zentradingtech.com/2026/11/25/where-does-the-day-go-after-the-first-swing-the-swing-day-type-tree/ | **Primary.** Start types, post-S1 outcome tree, counts. |
| S2 | Half the Moves on the Open Are the Wrong Way? | 2026-11-22 | https://zentradingtech.com/2026/11/22/half-the-moves-on-the-open-are-the-wrong-way/ | "Undone" definition, opening-swing reversal levels, S1 size gradient. High. |
| S3 | First Swing is Down: Is the Bull Trend Day Gone? | 2026-11-20 | https://zentradingtech.com/2026/11/20/first-swing-is-down-is-the-bull-trend-day-gone/ | First-swing direction counts, confirmation timing, session hours. High. |
| S4 | Legs, Swings and Day Type | 2026-10-05 | https://zentradingtech.com/2026/10/05/legs-swings-and-day-type/ | Legs/swings per day, scalp = 10% ADR, "leg ends when the other side can scalp". Medium. |
| S5 | Not Another Post on Leg Counting! | 2026-09-06 | https://zentradingtech.com/2026/09/06/not-another-post-on-leg-counting/ | The leg-walk algorithm and threshold sensitivity. High for Phase 1B. |
| S6 | What is a Trend Day? | 2026-09-29 | https://zentradingtech.com/2026/09/29/what-is-a-trend-day/ | Day-type labels (hand-made). Context only; not replicable. |
| S7 | ES Swing Trading and the 18-Bar Range | 2026-01-31 | https://zentradingtech.com/2026/01/31/es-swing-trading-and-the-18-bar-range/ | Low: no sample period or counts in the text. |
| S8 | Everything Can Get a Second Leg. Even a Second Leg! (the brief's title is shortened) | 2026-02-28 | https://zentradingtech.com/2026/02/28/everything-can-get-a-second-leg-even-a-second-leg/ | Qualitative only; no statistics. |
| S9 | First Swing Longer Than 2 Hours, v1.1 (study page) | 2026-11-20 | https://zen-tim.github.io/trading_research/ES-DAX-First-Swing-Longer-Than-2-Hours/ | Most precise written definitions (confirmed/ended bar, causal "leg walk"). High. |

No code, data files, day-type label files or licence were found on the author's study pages (S9 and its index). The trend-day post promises a GitHub list; no URL was given.

## 2. Definitions as published

| Term | Published definition | Source | Unresolved for replication |
|---|---|---|---|
| ADR | Average of the last 8 daily ranges, "known before the open" (up to yesterday). All sizes are % of ADR. | S1, S2, S3, S9 | RTH or full-session daily range (S7 uses the RTH daily chart, which suggests RTH). Treatment of early-close and holiday sessions. |
| Scalp | 10% of ADR | S4 | n/a |
| Leg | Bar-by-bar walk from the open, tracking the extreme; a reversal of **more than** 0.15 × ADR closes the leg and starts a new one. Elsewhere described as "a move of at least 15% ADR". | S5, S9 | `>` vs `>=`; highs/lows vs closes (presumably highs/lows); what happens when one bar both extends the extreme and reverses 15%; whether a sub-15% first move from the open counts as a leg. |
| Swing | At least 40% ADR, built from legs; ended by a 40% ADR pullback from its high or low. | S1, S4, S9 | Whether the 40% is measured on raw price or on leg pivots (usually the same; can differ on gap or wide bars). |
| Swing confirmed | The bar on which price first reaches 40% ADR from the swing's start. | S3, S9 | n/a |
| Swing ended | The first bar on which price is 40% ADR back from the swing's high or low. | S9 | n/a |
| S1 | The first swing of the session; no time limit. | S1, S2 | **Origin.** S1 measures from the open ("S1 starts at the open"); S3 lets the first swing start at a later low or high. The S1 update re-ran the tree from the first high or low: 28.3% of days changed box; no outcome moved more than 1.0 pp. |
| Start types | S1 (from the open) · L1S1 (a first leg one way, then S1 the other way) · L1L2S1 (L1, then a leg past the open, then S1 L1's way) · NSD (no swing all day). | S1 | Exact mapping of sequences that fit none of these (for example L1, L2 not past the open, L3…). |
| Undone | Price trades 1 tick past S1's start, any time before the close. | S2 | n/a |
| Post-S1 outcomes | TT, T, ORB, TR, ORV, ORRVD, ORRV²D, NSD, defined by where price goes relative to S1's start, end and one S1 size beyond each, **measured to the furthest point before the close**. | S1, S2 | These are end-of-day labels. They describe finished days and cannot be used as live features. |
| Opening swing | S1 starts by bar 12 and finishes by bar 24 (10:30 Chicago). | S2 | n/a |
| Day type | The author's hand labels: Small Pullback Trend, Channel, Broad Channel, Trading Range. Trend day = SPBT or CH. | S6 | **Not reproducible.** No labels are published. |

Data conventions: ES, day session 08:30–15:15 Chicago (81 five-minute bars; includes the 15:00–15:15 period after the cash close), Dec 2015 onward, data from TradingView (S5, author's comment). FDAX: Xetra 09:00–17:30 Berlin. Not stated anywhere: continuous-contract or roll method, back-adjustment, bar timestamp convention (open or close time), holiday and early-close handling.

## 3. Mechanical benchmarks (replicable without hand labels)

ES, 5-minute, RTH. Shares are of all days unless the denominator says otherwise.

**B1. Start types (S1; Dec 2015 – 9 Nov 2026; 2,751 days)**

| S1 | L1S1 | L1L2S1 | NSD |
|---|---|---|---|
| 1,101 (40.0%) | 1,117 (40.6%) | 442 (16.1%) | 91 (3.3%) |

Origin sensitivity (update, to 24 Nov 2026, 2,762 days): S1 share 40.0% → 44.1%, L1S1 40.7% → 38.4% when measured from the first high or low.

**B2. Post-S1 outcomes (S1; 2,751 days)**

| TT | T | ORB | TR | ORV | ORRVD | ORRV²D | NSD |
|---|---|---|---|---|---|---|---|
| 692 (25.2%) | 88 (3.2%) | 310 (11.3%) | 474 (17.2%) | 577 (21.0%) | 258 (9.4%) | 261 (9.5%) | 91 (3.3%) |

Checks: undone = ORV + ORRVD + ORRV²D = 1,096; not undone = TT + T + ORB + TR = 1,564. Both agree with S2.

**B3. Undone rate (S2)**: 1,096 of 2,660 days with a swing (41.2%). S1 up: 520 of 1,349 (38.5%). S1 down: 576 of 1,311 (43.9%). Of the undone days: sideways 52.6%, measured move 23.5%, back past S1's end 23.8%.

**B4. Opening swings (S2; to 4 Nov 2026, 2,748 days)**: 1,330 opening swings. Back to start 917 (68.9%); one S1 size beyond 271 (20.4%); two sizes beyond 73 (5.5%). The partition L0 413 + L1 646 + L2 198 + L3 73 + finishes after bar 24 1,106 + starts after bar 12 221 + NSD 91 sums to 2,748.
By S1 size: 40–50% ADR: 463 days, 90.9% back · 50–70%: 477, 70.6% · 70–80%: 104, 59.6% · 80%+: 286, 33.9%.
Note: in S2's up/down split, the measured-move % is conditional on back-to-start (138 of 426), not on all 586 days. Denominators change between tables.

**B5. First-swing timing (S3; Dec 2015 – Oct 2026, 2,725 labelled days)**: 1,332 up, 1,303 down, 90 none. Half confirmed by bar 9 (09:10 Chicago); 61% in the first hour; mode bar 7 (9%).

**B6. Leg and swing counts**: median 15 legs a day at 0.15 × ADR (S5, ES since Aug 2021, 1,279 days; 0.20 gives a mean of 9.5, 0.33 gives 3.8). Mean 15.6 legs and 3 swings a day (S4, Dec 2015 – 2 Oct 2026, 2,725 days).

Replication tolerance has not been agreed. Proposed in `phase0_audit.md` §7.

## 4. Label-dependent statistics (source verified; not replicable)

Everything stated as a trend-day share depends on the author's hand labels: 23.6% of days are trend days; trend share by box (S1TT 68%, S1ORV 1%); 86% of bull trend days had an up first swing; 9.7% of undone days were trend days; the gap × first-swing table in S3. We can describe these, but we cannot reproduce or test them unless the author publishes the labels or we define an objective day-type rule (out of scope).

## 5. Limitations stated by the author, and our additions

Stated: the day types are hand labels ("it has my bias on it"); the tree is read at the close, and live the box is known only once price breaks a level of S1; partly circular (a one-swing day is close to the trend-day definition); small boxes; ES only for the opening-range sections; the bar-24 cutoff is "a choice"; split-half checks reported as holding, with no numbers given.

Our additions:
1. **Look-ahead in features.** S1's final size, the outcome box and the day type exist only after the fact. Live, S1's size is its *developing* size until a 40% pullback ends it. The B4 size gradient uses final size, so it cannot be applied to a developing swing as it stands.
2. **Definitional flexibility.** Origin, `>`/`>=`, intrabar order and the ADR basis are unspecified. The origin alone moves 28% of days between boxes.
3. **One instrument, one sample, many cuts.** The tree has 22 boxes plus many derived tables over the same 11 years, with no correction for multiple comparisons. Each new cut that "agrees" is not independent evidence.
4. **No out-of-sample period.** The whole history is used for description. Our holdout is contaminated too, because the trader's beliefs were formed on the same years (see the audit, §5).
5. **Data provenance.** A TradingView continuous contract (roll and adjustment unknown). Absolute levels across rolls may differ from per-contract data.
6. **Transcription.** Figures that live only in images (S4, S5, S7) were not captured.

## 6. Claim register

| ID | Claim | Type | Status | Evidence | Dataset | Discrepancies |
|---|---|---|---|---|---|---|
| C-01 | ADR = mean of the prior 8 daily ranges | Published definition | source verified | S1, S2, S3, S9 | n/a | RTH vs full session not stated |
| C-02 | Leg threshold 15% ADR; swing 40% ADR | Published definition | source verified | S1, S5, S9 | n/a | `>` vs `>=`; intrabar order |
| C-03 | Start-type distribution (B1) | Published finding | source verified | S1 | author, ES RTH, to 2026-11-09 | Origin-dependent (40.0% vs 44.1%) |
| C-04 | Post-S1 outcome distribution (B2) | Published finding | source verified | S1 | same | n/a |
| C-05 | 41.2% of swing days undo S1; down S1 more often (43.9% vs 38.5%) | Published finding | source verified | S2 | same | n/a |
| C-06 | Larger opening swings are undone less often (90.9% → 33.9%) | Published finding | source verified | S2 | to 2026-11-04 | Uses final, not developing, size |
| C-07 | The origin convention moves no outcome by more than 1.0 pp | Published finding | source verified | S1 update | to 2026-11-24 | n/a |
| C-08 | About 15 legs and 3 swings a day | Published finding | source verified | S4, S5 | two different samples | Median (S5) vs mean (S4) |
| C-09 | Half of first swings confirm by bar 9 | Published finding | source verified | S3 | to Oct 2026 | n/a |
| C-10 | Trend-day shares by start and box | Published finding (hand labels) | source verified, **not replicable** | S1, S3, S6 | author's labels | n/a |
| C-11 | "Half the moves on the open are the wrong way" | Folk saying (Brooks) | Partly addressed by S2: 41.2% for 40%-ADR swings; 68.9% of opening swings get back to their start | S2 | n/a | Depends entirely on the definition of "move" |
| C-12 | 79% chance of the day's high or low by 15-min bar 6 | Published finding | source verified, **no sample stated** | S7 | not stated | Cannot be benchmarked |
| H1–H9 | Hypotheses in the project brief §6 | Original Awin hypotheses | unverified, not started | n/a | n/a | n/a |

## 7. Other relevant research by the same author (not in scope)

Noted for later; none of this expands the current scope.

- *Does a Big Gap Mean a Trading Range Day?* (2026-10-12), https://zentradingtech.com/2026/10/12/does-a-big-gap-mean-a-trading-range-day/: gap context for H5.
- *Research Kit #6: The High or Low of the Day Comes Early* (2026-10-16), https://zentradingtech.com/2026/10/16/my-trading-edge-research-kit-6-the-high-or-low-of-the-day-comes-early-1st-90-min-free-claude/: time-of-day context for H9.
- *Research Kit #4: Last Week's Close* (2026-09-17) and the *Yesterday Close Touch* study: magnet behaviour for H3.
- *Researching CME Settlement vs RTH Close* (2025-10-16), https://zentradingtech.com/2025/10/16/researching-cme-settlement-vs-rth-close-e-mini-sp-500-futures-and-its-effect-on-swing-targets/: which "prior close" to use as a level.
- Study pages at https://zen-tim.github.io/trading_research/: *Breakout Speed* (measured-move reach), *ES/DAX New Session Highs Rhythm*, *Bar 1 Size and Swing Day Type*, *Trend Day EMA20 Touch Timing*, *Intraday Volatility Profile*. These could inform H3, H8 and H9 once the engine exists.
