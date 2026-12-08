# QuantConnect / LEAN study: event-driven backtesting and accounts

On November 30, 2026, we compiled and ran QuantConnect's official open-source LEAN engine using a C# algorithm and local historical prices. **This tests the underlying engine, rather than the QuantConnect cloud IDE**; no cloud login, paid service or live trading was used. Source is pinned to [`c1c7ef32`](https://github.com/QuantConnect/Lean/tree/c1c7ef32ed2cbcf65c7b81ad73d7f70bce97a3fb), using .NET SDK 10.0.401.

## Completed tasks

| Task | Observed result |
|---|---|
| Build official engine and example | Completed; engine logic unchanged, only our algorithm file added |
| Read local BTC/ETH daily bars | Converted to native crypto ZIP format; genuine Crypto subscriptions rather than equities/custom assets |
| Run MA60 and MA20 | Both native backtests Completed, 162/370 fills and 0 rejected orders |
| Inspect fills and accounts | Reconstructed cash, asset quantities and daily value from native fills; maximum NAV difference below 3e-11 |
| Results and chart data | Native statistics, fill events, rolling statistics and NAV/drawdown/exposure/benchmark chart data |
| Parameters and run IDs | Period passed through native parameters; runner supplies unique algorithm-id and separate outputs |
| Object Store | Native interface saves and reloads experiment records; both cases match |
| Automated diagnostics | Engine produced suggestions, but some require extra SPY data; significance conclusions are not accepted in this study |

Account checks reconcile accounts given native fills; they do not implement an independent LEAN signal simulator. This differs from independent signal replay in the three Argo cases.

## Data and conventions

The original project prices have SHA-256 `cbea5398f8947a3b4718029e44819828c7ac30e5919ae8373ebb2524cee1c610`. Each asset has 1765 daily bars, without price scaling. Native LEAN Binance Crypto subscriptions and built-in cash-account, fill, fee and quantity-precision models are used.

BTC and ETH share 10000 USDT per experiment, processing BTC first. Each buy uses 45% of currently available USDT, rounded down to the native quantity increment. Warmup is 75 daily bars, annualisation explicitly 365 days and risk-free rate explicitly 0. No final forced liquidation occurs; residual assets below the minimum tradable increment remain in account value.

Our algorithm additionally defines a 50/50 BTC/ETH buy-and-hold benchmark: equal initial purchases at the first tradable point, with net received quantities after the model's 0.1% asset-denominated entry fees. It is our configured benchmark, rather than an external crypto index.

Only trade bars were supplied, without order books, bid/ask quotes or historical trading-rule changes. Realistic slippage, liquidity and capacity are therefore not established; built-in capacity and alpha figures were not independently validated.

## Results: execution confirmation, not platform ranking

| Case | Cumulative return | Fills | Native reported Drawdown | Our post-order NAV drawdown | Native cumulative fees |
|---|---:|---:|---:|---:|---:|
| MA60 | +134.75% | 162 | 29.1% | -29.18% | 818.49 USDT equivalent |
| MA20 | +46.89% | 370 | 26.8% | -26.84% | 1520.74 USDT equivalent |

Daily records are labelled by **UTC data availability time**, from 2022-03-17 to 2026-11-01, totalling 1691 snapshots. The last corresponds to the October 31 bar ending, rather than November 1 price data.

Start/end times, fill prices, precision and fee-quantity treatment were not aligned rule by rule with Argo or Freqtrade. Returns cannot rank platforms; a similar MA60 total return does not establish trade-by-trade alignment.

## Three useful findings

### 1. Bar dates differ from data receipt times

The first signal record contains:

- Bar start: 2022-03-16 00:00 UTC.
- Bar end and algorithm data receipt: 2022-03-17 00:00 UTC.
- Close: 41114.00; MA60 approximately 39988.39.
- Native ImmediateFillModel fills at 41114.00 at that point.

This uses a completed bar and simulates immediate execution at the latest known price. Its timing differs from using an entire day's close information but filling at that day's earlier high/low midpoint. Receiving a signal does not guarantee trading at the last observed price in reality; this assumes zero slippage and latency.

Neither all same-bar fills nor all alternatives to next-open fills are inherently wrong. Check bar intervals, signal availability, order times and price sources first.

### 2. Requested buy quantity differs from net received quantity

First BTC purchase:

| Field | Native record |
|---|---:|
| Requested buy | 0.10945 BTC |
| Fee | 0.00010945 BTC |
| Net fill quantity in callback | 0.10934055 BTC |
| Fill price | 41114.00 USDT |

This version's Binance model charges buy fees in the received asset and adjusts fill quantities accordingly; sell fees are in USDT. Subtracting that BTC fee again double-counts it; treating it directly as USDT also misstates the account.

We replayed cash and asset quantities under this convention and checked native callback snapshots and daily NAV; both cases passed. Delivering native records alongside fee currencies and quantity conventions enables external review.

### 3. Native curves and post-order snapshots use different sampling

The default native NAV curve samples before order fees at the same timestamp; our algorithm records after orders. At the first point, the native curve is 10000 and ours 9995.5000727; the difference equals the first buy's fee in USDT.

Adding each point's fees back leaves a maximum residual below 0.00005 USDT, consistent with four-decimal native curves. Native precise drawdown is approximately 29.1476%, rounded in statistics to 29.1%; post-order drawdown is approximately 29.1795%. The table retains both conventions; small differences do not establish platform errors.

## Automated diagnostics require input checks

This version produces capital-use and daily-return-significance suggestions. Mature platforms already explain and diagnose results, rather than merely displaying statistics.

However, its result analyser separately requests SPY history. The algorithm's BTC/ETH benchmark does not replace SPY in that diagnostic. SPY was absent locally, and logs report missing files. This path returns p=0.5 on an empty sample and still generates a non-significance suggestion.

**We record the observation without accepting this p-value or using it to judge the strategy.** This does not establish missing SPY data in the cloud or invalidate all QuantConnect diagnostics.

Inspection points: [results analyser](https://github.com/QuantConnect/Lean/blob/c1c7ef32ed2cbcf65c7b81ad73d7f70bce97a3fb/Engine/Results/Analysis/ResultsAnalyzer.cs), [significance analysis](https://github.com/QuantConnect/Lean/blob/c1c7ef32ed2cbcf65c7b81ad73d7f70bce97a3fb/Engine/Results/Analysis/Analyses/StatisticalSignificanceOfDailyReturnsAnalysis.cs). Outputs are in [evidence/summary.json](evidence/summary.json), explicitly labelled `not_validated_missing_SPY`.

Low capital use is not automatically a problem. Deliberate flat periods do not justify automatically raising exposure. Diagnostics should state assumptions, coverage and conventions, and report indeterminate results when data is missing.

## Implications for our project

- Mature platforms already provide parameters, standard statistics, exposure, records and object storage; these are not our unique innovations.
- Users need to know the inputs, signal availability, execution rules, fee/account treatment and additional analytical data dependencies.
- The Argo workflow can connect these conditions to independent replay, file versions and delivery verification.
- Blockchain hash matching establishes delivery-version consistency only; it does not replace computational and analytical checks.

## Reproduce

Requires this project's Python dependencies, Git and .NET 10 SDK. Run from the repository root:

```powershell
git clone --depth 1 https://github.com/QuantConnect/Lean.git build/quantconnect-src
git -C build/quantconnect-src fetch --depth 1 origin c1c7ef32ed2cbcf65c7b81ad73d7f70bce97a3fb
git -C build/quantconnect-src checkout --detach c1c7ef32ed2cbcf65c7b81ad73d7f70bce97a3fb
python competitors/quantconnect/prepare.py
python competitors/quantconnect/build_lean.py
python competitors/quantconnect/run_study.py
python competitors/quantconnect/collect_evidence.py
```

Skip clone if the source directory already exists; preserve your changes. The script only adds our standalone algorithm file and does not modify engine logic. Dependencies and caches remain under build; compilation requires NuGet network access, while backtests use local files only. The runner creates a new directory without overwriting old backtests.

Source compilation passed with dependency-security and deprecated-API warnings; these were not fixed or security-audited. The full LEAN unit suite, Docker, LEAN CLI, cloud collaboration, Python algorithms and live trading were not tested.

These local source-build steps do not establish cloud IDE usability. The [build log](evidence/build.log) retains warnings and exit status with local paths redacted.

## Evidence files

- [Study summary and check statuses](evidence/summary.json)
- [MA60 native statistics summary, machine fields and local paths removed](evidence/ma60-native-summary-redacted.json)
- [MA60 native fill callbacks](evidence/ma60-fills.csv), [post-order daily account snapshots](evidence/ma60-daily.csv)
- [MA20 native statistics summary](evidence/ma20-native-summary-redacted.json)
- [MA60 log](evidence/ma60-console.log), [MA20 log](evidence/ma20-console.log)

CSVs are recorded by our algorithm callbacks; statistics summaries and console logs come from the native engine. Machine fields and local paths are redacted, so these are not original byte-for-byte files. Full original JSON, charts and configuration remain in local build output.

Official references: [source and build instructions](https://github.com/QuantConnect/Lean), [time modelling](https://www.quantconnect.com/docs/v2/writing-algorithms/key-concepts/time-modeling/periods), [Crypto data format](https://www.quantconnect.com/docs/v2/lean-engine/data-format/crypto). LEAN is Apache 2.0 licensed; official source and binaries are not copied into this repository.
