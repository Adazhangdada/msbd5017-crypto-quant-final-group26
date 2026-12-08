# Seven saved Argo runs

This directory contains the original trade ledger, order ledger and statistics for each of the seven cases. All 21 files match the SHA-256 digests in `docs/evidence/2026-12-03-extended-cases.json`. The three primary ledgers also appear in `input/ledgers/`: that compact layout is used by the original, hash-pinned replay pipeline; this directory retains the native saved-run layout for the seven-case collector.

From the repository root:

```powershell
python final_project/report_extended_cases.py --runs final_project/input/saved_runs --prices final_project/input/btc_eth_daily.parquet --output build/extended-cases.json
```

The collector reconstructs all 1,327 trades into daily shared-account NAV. Full independent signal replay uses the three primary cases.
