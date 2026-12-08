# Three candidate strategies: running and interpreting the studies

These strategies are demonstration and acceptance cases for the research tooling: rules, signals, trades, result analysis and version records. The return tables validate analytical output; selecting the highest-return strategy is not the project objective. See the [current capability inventory](../docs/project-capabilities.md).

MA60 is the introductory moving-average case, EMA20 a faster trend comparison, and Williams14 a range-position signal comparison. Each strategy separately backtests BTC/ETH with shared initial cash of 10000 USDT. Cash is not pooled across strategies.

Start with the [three-case results](cases/three_cases.md): full-period return, drawdown, return difference versus the benchmark, and exposure, price and fee contributions by market regime. Scripts generate the tables; numbers are not entered manually.

## Rebuild from commands

Run from the repository root:

```powershell
python -m pip install -r requirements.txt
python final_project/build_cases.py
python final_project/independent_replay.py
```

The script uses the original trade files, preserves fill order within each timestamp, checks cash, fees and fill opening prices trade by trade, then rebuilds daily NAV. It applies the same regime analysis to all three cases and generates the results table. Any failed check stops execution.

The second command independently computes indicators, signals and fills from prices and configuration before reading the original ledger for comparison. Dates, assets, sides, quantities, prices and fees match trade by trade in all three cases; cash and daily NAV errors are below 2e-11. Results are in `cases/independent_validation.json`; failures exit with an error. This does not recompile/run Argo or execute its full Go test suite.

EMA20 follows the current Argo initialisation rule: with fewer than 60 historical bars it falls back to the latest 20-bar simple average; with at least 60 bars it starts from the first 20-bar simple average within the latest 60 bars and recurses. This finite-window EMA can differ from an EMA recursively updated over the entire history. Williams14 computes %R from the latest 14-bar high and low, buying below -80 and selling above -20.

## Directory guide

| File or directory | Purpose |
|---|---|
| `input/btc_eth_daily.parquet` | Shared BTC/ETH daily bars, 2022-01-01 to 2026-10-31 |
| `input/ledgers/` | Three original trade ledgers, indicator/engine configurations and strategy source snapshots |
| `build_cases.py` | Replays ledgers, creates v2 audit packages, then runs analysis and summaries |
| `regime_analysis.py` | Consistent benchmark, regime labels, exposure and price/fee decomposition |
| `independent_replay.py` | Generates signals and trades before reading fills, then compares original ledgers and NAV |
| `cases/{strategy}/` | Per-strategy audit packages, summaries and daily results |
| `cases/summarize_cases.py` | Converts three analysis JSON files into readable tables |
| `input/reference_v2.py` | Original MA60 reference implementation, including local paths, retained for hash traceability |
| `output/` | Analysis for the original MA60 v1 package, retained for comparison; use `cases/` for newer results |

## Benchmark and excess returns

The custom benchmark allocates half the initial capital to BTC and half to ETH, buys at the first-day open with a 0.1% entry fee, then holds. It is not an official index; weights drift with prices. Strategy fills also incur 0.1% on each side.

The results show both strategy cumulative return minus benchmark cumulative return (percentage points), and strategy ending wealth divided by benchmark ending wealth minus one. These have different meanings and neither is risk-adjusted alpha. Regime tables also report the mean daily strategy-minus-benchmark return.

## Reading market regimes and exposure

Each day uses the previous day's known BTC trailing 30-day return: above +10% is rising, below -10% falling, otherwise sideways. The first 31 days are unclassified. Falling thus means days following a recent decline, rather than an entire bear market; the benchmark can rebound on these days.

Effective opening exposure is position value after opening fills divided by previous-day NAV. Per-unit-exposure metrics divide regime sums of daily return or fees by the sum of daily exposure; small denominators amplify ratios. They help interpret allocation and costs, but still mix asset weights and timing rather than isolating signal effects.

## Audit package versions

The v2 packages in `cases/` add indicator/allocation parameters and source hashes; their full-file hashes differ from the MA60 v1 package under root `audit/`. Rebuilt MA60 fills and NAV Merkle roots should still match the original package. All three v2 packages were registered on chainlab and tested with originals and tampered copies; receipts and records are in the [testnet results](../docs/chainlab-results.md).

The engine commit in the new packages is labelled as the version reported by historical records; that commit has not been rerun in this repository. Python replay matches existing ledgers but does not replace verification of engine build provenance and Go tests; PR 2 continues that work.

## Extended research entry points

Original ledgers and statistics snapshots for seven strategies are in `input/saved_runs/`; see its README for commands. The IC, Rank IC and grouped-return script is `qiyuan_signal_ic.py`; results and methods are in the [IC study](diagnostics/signal_ic/README.md). Both studies use the existing frozen prices and write to separate new output directories.
