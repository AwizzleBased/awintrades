# Historical ES data: source comparison (R-003)

- **Compiled:** 2026-12-20. **Nothing has been bought or signed up for.**
- Prices and limits change. Each figure below says where it came from; "not stated" means the vendor's page did not say.
- **Need:** ES intraday bars from 2015-12 to present, ideally 1-minute, per contract, unadjusted, full session, licensed for private research.

| Source | Coverage | Resolutions | Contracts | Adjustment | Quality / provenance | Export | Licence | Cost |
|---|---|---|---|---|---|---|---|---|
| **Databento** (CME Globex MDP 3.0) | Since 2010 (vendor page) | OHLCV aggregates per second, minute, hour and day; also trades and order book | Every listed expiration (ESH5, ESM5…), including spreads; continuous symbology also offered (roll rules not read) | Raw exchange prices; we build any roll ourselves | Exchange-sourced (CME's own feed); timestamps in UTC nanoseconds | API or portal download (CSV, DBN, Parquet-convertible) | Self-service. The full User Agreement (redistribution, personal use) **has not been read yet**. | From $0.50/GB historical; $125 free credit for new users (vendor page). **Our estimate:** ES 1-minute OHLCV since 2015 for all contracts is on the order of 1 GB or less, likely inside the free credit. Confirm with the portal's cost estimate before any download. |
| **FirstRate Data** (ES) | Continuous from 2008-01-02; contracts from ESZ08; to 2026-12-18 (vendor page) | 1-minute, 5-minute, 30-minute, 1-hour, 1-day | Both, individual and continuous | Unadjusted, absolute-adjusted and ratio-adjusted continuous; continuous = chained front months (roll trigger not stated) | Vendor-compiled; timestamps in US Eastern (bundle docs); session coverage not stated | Downloadable files | Perpetual licence for private use; derivative work (charts, reports) allowed if the raw data is not redistributed; attribution required | ES-only price not shown on the page. Updates $99.95 a year after the first month. **Get a quote first.** |
| **TradingView** (your existing account) | Limited by plan: about 10k–40k intraday bars loaded per chart (support pages and third-party guides disagree). 2015–2026 RTH 5-minute is about 223k bars. | Any chart resolution | Continuous `ES1!` (with an optional back-adjust setting) or single contracts | Plan setting; roll rule not verified | The source the author used | CSV export of loaded bars only (plan-dependent: reportedly Plus and above) | Personal-use terms; exchange data is not redistributable | $0 extra if your plan already includes export. Full history would take many partial exports, and may not reach 2015 at 5-minute resolution. |
| **Interactive Brokers** API | Expired futures only within 2 years of expiry | Down to seconds (under 30-second bars limited to 6 months) | Individual contracts | Raw | Broker feed | TWS API | Account terms | Free with an account and data subscription. **Too short for 2015 replication.** |
| **Sierra Chart** (Denali) | CME tick data back to about 2011 (2022 support reply) | Tick, intraday | Individual contracts | Raw | Good | **Not allowed:** support (2026) says the data cannot be exported or used outside Sierra Chart | Platform only | **Unusable** for this project |
| **Kibot** | Not verified (site unreachable, HTTP 503) | Minute and tick (third-party listing) | Not verified | Not verified | Not verified | Downloads | Not read | $139 a month premium (third-party listing, unverified) |
| **Alpaca SPY** (your backtester) | Whatever the backtester pulled | Likely 1-minute | n/a (ETF) | Dividend/split adjustment: check | IEX or SIP feed: check which | Already local | Alpaca terms | $0, available now. **Proxy only:** different session end (15:00 CT), $0.01 tick, thin overnight session. Never counts as replication. |

## Recommendation (for the decision; not yet acted on)

1. **Phase 1A:** synthetic data only (as approved).
2. **Smaller real-world set, for visual validation (Phase 1D) and loader development:**
   - Alpaca SPY now, at no cost, labelled as proxy.
   - Optionally, about 3 months of ES 1-minute per contract from Databento inside the free credit. That gives the loader real roll, DST and timestamp conventions to test against. Needs your OK to open an account.
3. **Full history (later, your decision):**
   - **Databento** is the primary candidate: exchange-sourced, per contract, cheap at this size, so the roll stays under our control.
   - **FirstRate** is the fallback if its quote is reasonable: simple files, perpetual licence.
   - Before either, read the licence terms in full and record the dataset manifest.
4. **Provider-independent ingestion:**
   - Each provider gets a small adapter that writes the canonical bar table (`phase0_audit.md` §7).
   - Everything after the adapter is provider-blind.
   - The manifest records the provider, file hashes, timestamp convention, session template and roll rule.
