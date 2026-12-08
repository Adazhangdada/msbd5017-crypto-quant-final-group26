# Argo capability inventory and exploration guide

Review date: 2026-11-20. For teammates new to the project.

See the [capability inventory](project-capabilities.md) for common classifications/status; this guide gives more detailed native-feature descriptions and exploration routes.

This separates official capabilities, locally modified behaviour and our research helpers. Source availability does not mean every capability was exercised or validated; local modifications do not imply upstream acceptance.

## Main findings

Argo already includes market data, strategy plugins, backtesting, result analysis and live-trading interfaces. We did not build these foundations from scratch.

Our work uses three fixed cases to identify/fix specific calculations, develops independent trade/account checks, and adds consistent analysis and delivery verification for these cases. Our CLI does not prove equivalent official GUI features are absent.

The official macOS application already exposes fills, orders, marks, logs, nearby prices, statistics and historical results. Its framework already has indicator/end-to-end tests and CI. This guide supersedes earlier descriptions implying these were our first additions.

## 1. Projects inspected

| Project | Official version inspected | Role |
|---|---|---|
| argo-trading | `5000407e138e3d38bfa98f3318e02dd4fdbcaa17` | Go core, strategy runtime, indicators, backtesting, live trading and SDK |
| argo-trading-macOS | `5a69473c26627b526dcf53c14c753e10cb7f2a77` | macOS GUI, project management, results and MCP service |

The official core and our saved fixed version are distinct. Reports should identify affected versions, minimal reproductions, changes and tests rather than generalising to all current Argo versions.

Source entry points:

- [Core repository](https://github.com/rxtech-lab/argo-trading/tree/5000407e138e3d38bfa98f3318e02dd4fdbcaa17)
- [macOS repository](https://github.com/rxtech-lab/argo-trading-macOS/tree/5a69473c26627b526dcf53c14c753e10cb7f2a77)

## 2. Existing official capabilities

The table inventories public modules by workflow; it does not claim every button was tested.

| Stage | Capability confirmed in official source/documentation | Usage caveat |
|---|---|---|
| Project management | macOS `.rxtrading` projects link prices, WASM strategies, results, schema and selected data | Linked directories do not imply one file bundles every external dependency; check delivery completeness |
| Historical data | Parquet, DuckDB queries, dataset lists/download services, tables and price charts | Researchers still confirm sources, timezones and missing values |
| Strategy development | Official Go/WASM interfaces and scaffolding; initialisation, per-bar processing, parameter schema and descriptions | Not native Python strategies or arbitrary-expression integration |
| Custom computation | Strategies read historical ranges, run SQL and compute indicators | Not restricted to built-in factors |
| Built-in indicators | Default backtest engine registers MA, EMA, MACD, RSI, Williams %R, PSY, ATR, Bollinger Bands and Waddah Attar: 9 categories | Range Filter source/docs exist but this initialisation path does not register it; 6 categories in a study script do not define the platform's full scope |
| State | GetCache/SetCache strategy caching | Recursive indicators can carry state; current finite-window EMA is a particular alternative implementation |
| Orders | PlaceOrder, batches, market/limit orders, cancellation, status/open orders | Order support does not guarantee every fill assumption meets our research needs |
| Accounts | Cash, positions, buying/selling ability, account information and trade records | Interface presence and numerical correctness need separate checks |
| Backtest configuration | Initial capital, broker, dates, precision, cache, FIFO/average cost, risk-free rate and Sharpe annualisation | The inspected official version lacks our next_bar_execution option |
| Fees | Fee-model abstraction, Binance/IB models; Binance defaults to 0.1% and has a custom-rate constructor | Constructor existence does not establish arbitrary fee input in the GUI; fees are not slippage |
| Research marks | Mark records signals, skipped orders, events and reasons, saved after backtests | Native chart annotations already exist; the platform is not limited to return curves |
| Result details | Trades, Orders, Marks, Logs, row details and nearby OHLC bars | Per-trade inspection exists, but arbitrary strategies need not record every intermediate indicator |
| Statistics | Return, realised/unrealised profit, buy-and-hold, trades, wins/losses, fees, drawdown, holding periods, some quantiles and monthly charts | Equivalence to our shared-account conventions still requires checking |
| Saved results | Historical results, configuration, strategy IDs and versions | We add specific fingerprints/comparison formats, not the first experiment history |
| AI tool interfaces | Native macOS MCP: import/list strategies, read/write schema, select data, run backtests, query status/history | MCP integration is not our first proposal; no real connection was exercised here |
| Live trading | Source/docs include Binance/Polygon streams, paper/live providers, history prefetch and session persistence; macOS has Live/wallet modules | Exchange connections and real orders were not tested; production readiness is not validated |
| Engineering checks | Indicator/engine tests, WASM e2e, Go/Swift tests and CI | Official CI already builds WASM fixtures and runs go test |

Key evidence:

- [Strategy API and marks](https://github.com/rxtech-lab/argo-trading/blob/5000407e138e3d38bfa98f3318e02dd4fdbcaa17/docs/implementing-strategies.md)
- [Default indicator registration](https://github.com/rxtech-lab/argo-trading/blob/5000407e138e3d38bfa98f3318e02dd4fdbcaa17/internal/backtest/engine/engine_v1/backtest_v1.go)
- [Backtest configuration](https://github.com/rxtech-lab/argo-trading/blob/5000407e138e3d38bfa98f3318e02dd4fdbcaa17/internal/backtest/engine/engine_v1/config.go)
- [Result details and views](https://github.com/rxtech-lab/argo-trading-macOS/blob/5a69473c26627b526dcf53c14c753e10cb7f2a77/ArgoTradingSwift/Views/Backtest/Result/BacktestResultDetailView.swift)
- [macOS architecture/project format](https://github.com/rxtech-lab/argo-trading-macOS/blob/5a69473c26627b526dcf53c14c753e10cb7f2a77/docs/architecture/overview.md)
- [macOS services](https://github.com/rxtech-lab/argo-trading-macOS/blob/5a69473c26627b526dcf53c14c753e10cb7f2a77/docs/architecture/services.md)
- [MCP tools](https://github.com/rxtech-lab/argo-trading-macOS/blob/5a69473c26627b526dcf53c14c753e10cb7f2a77/docs/api/mcp-tools.md)
- [Live-trading interfaces](https://github.com/rxtech-lab/argo-trading/blob/5000407e138e3d38bfa98f3318e02dd4fdbcaa17/docs/live-trading/index.md)
- [Official CI](https://github.com/rxtech-lab/argo-trading/blob/5000407e138e3d38bfa98f3318e02dd4fdbcaa17/.github/workflows/ci.yml)

## 3. Formula choices versus platform responsibilities

| Decision | Controlled by | Example |
|---|---|---|
| Indicator formula and signals | Strategy author | Compute EMA from prices or call a built-in indicator; buy when close exceeds moving average |
| Quantity and order time | Strategy author within event interfaces | Use 45% of available cash; avoid repeated entries while invested |
| Capital, dates, precision and statistics | Backtest configuration | Initial 10000, two decimals, 365-day annualisation |
| Fill timing and price | Engine and broker/provider implementation | Official version uses current-bar (High+Low)/2 for market fills; fixed version optionally uses next-bar Open |
| Post-fill balances, fees and account fields | Engine implementation | Purchases cannot exceed cash; Equity follows the account definition |

Users can modify this open-source framework or integrate alternative implementations. Ordinary strategy parameters cannot arbitrarily override matching internals, and delaying order submission does not automatically turn the original fill model into next-open execution. Developers must implement/document models clearly; users select models consistent with research assumptions.

## 4. EMA initialisation and warmup

EMA recursion is `E[t] = alpha * P[t] + (1-alpha) * E[t-1]`; EMA20 commonly uses `alpha = 2/21`.

Initialisation chooses the first E without a predecessor, for example the first price or first 20-bar mean. Both can be defined consistently, but different starts can change early values.

Warmup supplies earlier history to form usable state; researchers also decide whether trading is allowed during warmup. EMA20's 20 is a smoothing period, not an instruction to average exactly 20 prices every time.

The inspected official RawValue requests only period bars. Its helper uses all period bars for SMA initialisation, leaving none for recursion. On that call path EMA degenerates into SMA: a locatable implementation issue rather than merely alternative reasonable initialisation conventions.

Our local change requests 3 × period bars first, falling back to period. It fixes persistent degeneration with long history but retains a convention: EMA20 falls back to SMA20 below 60 bars, then initialises/recurses over a rolling 60-bar window. This is not continuous full-history state, and does not resolve every possible EMA semantic issue.

Further work could separate insufficient history from other data errors, specify non-trading warmup, choose/test continuous or fixed-window recursion and document cross-library effects. The current fallback catches every retrieval error and could be narrowed.

[Official EMA implementation](https://github.com/rxtech-lab/argo-trading/blob/5000407e138e3d38bfa98f3318e02dd4fdbcaa17/internal/indicator/ema.go)

## 5. Bug fixes versus extensions

| Work | Classification and boundary |
|---|---|
| EMA equals SMA even with long history | Source-supported defect; local history-window fix retains a warmup convention requiring disclosure |
| Balance not synchronised after fills | Account-consistency fix; check cash, BuyingPower and ledgers |
| Buy validation excludes fees | Defect for unlevered cash accounts; reject when principal fits but fees do not |
| Equity and multi-asset valuation | Follow cash plus each asset's position value; do not value every asset using the current asset's price |
| Quantity precision | Specific floating-point boundary fix; test no overselling or inappropriate upward rounding, rather than arbitrary epsilon |
| next-bar open | Execution-model extension correcting noncausal execution for our close signals, without invalidating every same-bar model |
| Limit-order test isolation | Test fix, not novel limit-order trading; next-bar option delays only market orders |
| Date CLI | Fixed-case helper; official orders/fills/marks/nearby-price inspection already exists |
| Consistent benchmark, regimes, exposure and fee decomposition | Project-specific analysis rather than first platform benchmark/statistics |
| run_id, fingerprints and comparisons | Specific record/comparison format; native history/configuration/version views already exist |
| Independent Python replay | Cross-implementation consistency for three cases, not general Python-strategy integration |
| Audit packages and blockchain registration | The original 2026-11-20 inventory did not inspect chain receipts; later three-case chainlab verification completed and PR #1 merged. See [testnet evidence](chainlab-results.md); not every Argo capability was exercised |

Source supports specific behaviour findings. Upstream submissions still need pinned-version minimal reproductions and regression tests. Existing official tests do not rule out bugs; our passing tests do not establish complete platform correctness.

## 6. Three different verification goals

1. **Independent replay checks computation.** Read only prices/rules, compute indicators/signals/orders/fees/cash, then compare with Argo ledgers. This detects disagreements, but both implementations can share limited assumptions.
2. **Strategy analysis explains performance.** Use consistent NAV, benchmarks, exposure, fees and regimes to interpret returns/risk. Matching fills does not establish future profitability.
3. **File/chain verification checks delivery versions.** Compare hashes with registration to identify the delivered version. Matching hashes do not establish correct backtests or authentic data.

The recorded rerun used `python final_project/independent_replay.py`:

| Case | Fills | Maximum quantity/price/fee difference | Maximum cash difference | Maximum daily NAV difference |
|---|---:|---:|---:|---:|
| MA60 | 168 | 0 | 1.46e-11 | 1.10e-11 |
| EMA20 | 390 | 0 | 1.64e-11 | 7.28e-12 |
| Williams14 | 172 | 0 | 1.82e-11 | 7.28e-12 |

Dates, assets and side order also matched, with 0 rejected orders. This establishes fixed-case consistency under current rules rather than full platform correctness. A WSL Go-test attempt failed with `Wsl/E_ACCESSDENIED`, so the full Go suite was not rerun then; earlier passing logs remain historical evidence.

## 7. Why processing order affects shared cash

When quantities use 45% of cash available at submission, earlier fills can change later sizing. Ignoring fees: invest 4500 from 10000, leaving 5500; the next allocation is 45% of that, or 2475. Reversing asset order reverses the larger allocation.

This is not a description of every current trading day. Independent replay processes BTC then ETH, executing each asset's previous-day order before generating its current signal. Quantity uses cash and close at signal generation; submitting an order does not immediately debit cash. Two signals may therefore see equal or different cash depending on intervening fills, and execution rechecks affordability.

This event ordering must be disclosed. A staged portfolio engine could execute all opening fills -> update accounts -> collect all closing signals -> allocate jointly. That changes results and requires a new version rather than cosmetic cleanup.

## 8. Exploration: native capabilities first, then extensions

### Native macOS application route

This machine runs Windows and cannot run native SwiftUI macOS software. The following route is inferred from official UI source rather than actual clicks. Full exploration needs a Mac, data and compiled WASM strategies.

1. Create/open `.rxtrading`; confirm data, strategy and result directories and schema.
2. Select Parquet in the data area; inspect tables/charts and verify time, assets and frequency.
3. Import an official sample WASM; inspect its name, description and parameter schema; configure strategy/engine in the project schema.
4. Select data/schema and backtest; observe status, result directories and history.
5. Open results -> General Info/Charts; inspect return, benchmark, fees, drawdown and monthly charts with field definitions.
6. Under Trades, inspect fills, orders and Marks; open row details/nearby prices and find actual Reason/mark fields.
7. Inspect Logs for insufficient history, skipped execution or errors; distinguish no signal, rejected orders and missing history.
8. Inspect saved Backtest Config/Strategy Config, change a parameter and check both historical results remain.
9. For external Agents, explore official MCP data/strategy listing, schema read/write, backtesting and result reading.
10. Finally inspect Live, providers and wallets. This project prioritises historical backtests; the guide sends no real orders and documentation does not establish tested connectivity.

Record what the interface already supports and what still requires manual assembly. For example, can nearby prices directly link a date's independent indicators, warmup, signal rationale, next-day fills and shared cash? Develop only gaps established by observation.

### Project route available on Windows

Run from the repository root with configured Python:

```powershell
python final_project/inspect_case.py --case ma60 --day 2022-03-02
python final_project/inspect_case.py --case ema20 --day 2022-03-02
python final_project/inspect_case.py --case williams14 --day 2022-03-02
python final_project/independent_replay.py
```

The first three commands inspect one day's indicators, signals, fills and account. The last independently simulates and reconciles all three cases. These are project tools, not evidence of exploring the Argo GUI.

## 9. Implications for project positioning

Supported contribution: build on Argo, reproduce specific issues in three cases, provide local fixes/tests and establish independent replay, consistent analysis and delivery verification.

Unsupported claims: inventing backtesting, first signal inspection/history/CI, or establishing overall superiority to mature platforms.

Next prioritise native-feature exploration and pinned upstream reproductions before adding interfaces. Useful acceptance questions are whether calculation differences are located faster, reviewers can recompute deliveries from prices/rules, and particular steps reduce manual checks. Answer with tasks and evidence rather than feature counts.
