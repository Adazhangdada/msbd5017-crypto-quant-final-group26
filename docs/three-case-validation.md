# Review of the three cases

Date: 2026-11-19.

## Checks performed

Three original trade ledgers were saved from `results_utilfix/20261118_234959/Search`, stably sorted by time while retaining original order within each timestamp. Cash starts at 10000, changes trade by trade for notionals and fees, and is reconciled against ledger balances. Holdings accumulate fill quantities; daily NAV is cash plus closing position value.

Reconstruction also checks that every fill is processed, cash never becomes negative, no overselling occurs, fill prices match that day's open and fees equal 0.1% of notional. Analysis separately checks that daily NAV change equals price profit/loss minus fees.

| Strategy | Fills | Maximum per-fill cash error | Return | Maximum drawdown |
|---|---:|---:|---:|---:|
| MA60 | 168 | 1.46e-11 USDT | +114.28% | −31.48% |
| EMA20 | 390 | 1.64e-11 USDT | +89.27% | −28.00% |
| Williams14 | 172 | 1.82e-11 USDT | +54.09% | −40.30% |

Each package has 1765 NAV entries. Rebuilt MA60 trade/NAV Merkle roots match original v1. New v2 adds parameters and source hashes, so a changed whole-package hash is expected. Full figures are in `final_project/cases/three_cases.md`.

## Corrections

- The original generator hard-coded the author's local paths; scripts now locate repository prices, fills and configurations relative to themselves and rebuild all three cases consistently.
- Packages add indicator parameters, the 45%-available-cash sizing rule, quantity decimals and hashes of original ledgers, source snapshots, engine configuration and build script.
- Engine commit IDs previously appeared as established facts; they are now labelled historical-record declarations pending rerun verification.
- Fee columns previously appeared as positive contributions; they now explicitly show deductions and net contributions.
- Unsupported causal descriptions such as costs of chasing rallies/selling declines were removed. Tables describe observed holdings and price profit/loss by regime.
- Benchmark return/drawdown, cumulative return difference, relative wealth growth and mean daily excess by regime were added with distinct definitions.

## What remains unestablished

Independent Python indicator/signal/fill replay was added. Dates, assets, sides, quantities, prices and fees match in all cases, with cash/NAV errors below 2e-11. Run `python final_project/independent_replay.py`; results are in `final_project/cases/independent_validation.json`.

EMA has a specific rule: fewer than 60 bars falls back to the 20-bar simple average; at least 60 bars uses the first 20-bar simple average within the latest 60 bars, then recursion. The first reference implementation used all available history below 60 bars, producing 392 rather than 390 fills. After inspecting the data source's insufficient-full-window error rule, implementing the engine fallback produced trade-by-trade agreement. Reports should disclose this initialisation.

Saved strategy/configuration snapshots have not yet established ledger build provenance through recompiling and running Argo. Independent replay shows that stated rules can reproduce results, rather than predictive ability. None of the three cases is independent out-of-sample validation. The three current v2 packages completed chainlab registration and full-package checks; real receipts/evidence are in [testnet results](chainlab-results.md). Argo build provenance remains a separate open check.

## Reproduce

Run `python final_project/build_cases.py` from the root. Inputs are under `final_project/input/`, results under `final_project/cases/`; no external author working directory is required.
