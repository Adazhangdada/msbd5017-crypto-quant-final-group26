# Project capabilities and entry points

Updated: 2026-12-08. This research/review workbench builds on Argo, which performs backtests. This repository provides local patches, diagnostics, independent replay and delivery review. The workbench is a separate web interface connected through imported Argo results.

| Area | Existing implementation | Entry points and materials |
|---|---|---|
| Native Argo capabilities | Engine, indicators, orders, logs, charts, projects and run records | [Native capability guide](argo-capabilities-guide.md) |
| Local engine improvements | EMA window, balance, fee-inclusive validation, Equity and precision fixes; next-open execution option | `vendor/argo-fixes/`, [fix notes](platform-improvements.md) |
| Run import | Import native ledgers, configuration and prices with file fingerprints | `final_project/run_import.py`, workbench Researcher mode |
| Return diagnostics | Consistent benchmark, annual/regime analysis, exposure, flat periods, prices/fees and concentration | `return_diagnostics.py`, `run_analysis.py`, workbench and public Research page |
| Three-case replay | MA60 / EMA20 / Williams14 signals, fills and daily NAV independently from prices/rules | `independent_replay.py`: 730 fills, 5,295 daily NAV points |
| Extended cases | MA20 / MACD / RSI14 / PSY14 plus the three cases: seven ledger reconstructions | `report_extended_cases.py`, `input/saved_runs/`: 1,327 fills |
| Parameter studies | MA54 / 60 / 66 / 75 | `parameter_sensitivity.py` |
| Signal IC | Per-asset time-series IC, Rank IC, annual/grouped returns and bootstrap intervals | New `qiyuan_signal_ic.py`; CLI and saved results, UI integration pending |
| Daily inspection | Date-specific indicators, signals, holdings and next-day fills | `inspect_case.py` |
| Research delivery | Package a single run, analysis and source files | `run_delivery.py`, `research_delivery.py` |
| Receiver review | File integrity, independent replay, publisher and registered-version checks | `run_receiver.py`, `unified_audit.py`, workbench Reviewer mode |
| Market-data verification | Compare supplied prices with Binance's official historical API, storing results separately | `market_data_verification.py` |
| Blockchain registration | Store digests and registration receipts; actual files remain off-chain | `contracts/BacktestRegistry.sol`, `scripts/`, `proofs/` |
| AI review | Reviewer Skill, restricted tool calls, natural-language report queries and evaluation scripts | `reviewer_skill/`, distributable `argo-reviewer/` |
| Competitor studies | Freqtrade, vectorbt and local QuantConnect LEAN code/evidence | [Study directory](../competitors/README.md) |

## Researcher workflow

Import an Argo run -> check configuration/source -> inspect return diagnostics -> independently replay -> create delivery. Fixed three-case and seven-strategy inputs are included.

## Reviewer workflow

Select received Review Package ZIP -> confirm expected publisher -> check files/replay/chain -> optionally compare market data -> save audit report. Full receiver tests use separately authorised packages; publishers keep private keys locally.

## Development and reproduction

- [Installation and execution](../README.md)
- [Research inputs, scripts and results](../final_project/README.md)
- [Testing instructions](TESTING.md)
- [Market-data verification](Independent_Market_Data_Verification.md)
- [AI Reviewer](../reviewer_skill/README.md)

## Why these files are retained

`audit/` is the early MA60 package referenced by existing digests/tests; `cases/` contains three complete cases. Old tools, the original reference implementation and `output/` pinned by `config/review-sources.json` retain their bytes to verify existing receipts. `strategy_diagnosis.py` is a historical approved tool; current return diagnostics use `return_diagnostics.py`. Reviewer tool copies support distribution, with provenance recorded in `argo-reviewer/provenance.json`.
