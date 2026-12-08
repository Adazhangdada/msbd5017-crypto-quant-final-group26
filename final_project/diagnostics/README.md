# Return attribution diagnostics demo

Open `index.html` to switch between MA60, EMA20 and Williams14 and inspect diagnostics of the saved ledgers. Separate PNGs are available for slides. This runnable external analysis prototype is not yet integrated into the native Argo interface and does not place orders or rerun backtests.

## Reproduce

Run from the repository root:

```powershell
python final_project/return_diagnostics.py
python final_project/render_return_diagnostics.py
```

Inputs are `final_project/cases/<case>/audit_package.json`, `regime_daily.csv` and original prices; outputs are `return_diagnostics.json`, three screenshots and a local viewer. Generate inputs using the original three-case workflow first.

## Displayed diagnostics

- Annual strategy and consistent buy-and-hold benchmark returns: denominator is previous year-end NAV, or initial capital 10000 in the first year. The first trading day of each year is included; 2026 ends on October 31.
- Profit concentration: closed round trips ranked by net profit; top-five shares of net profit and of all profitable round-trip profits.
- Reconciliation: profitable round trips + losing round trips + unrealised profit/loss = ending account profit. Fees are already deducted and must not be deducted again.
- Mean closing exposure, days without closing positions and completed round-trip counts.
- Rebased observation of the existing NAV path from end-2022, illustrating starting-point effects; this is neither a restarted-account backtest nor out-of-sample validation.

Only the three cases with one entry and full exit per asset are supported. Adding positions or partially closing them raises an error until matching rules are implemented. Unrealised profit/loss is included in account reconciliation, but excluded from closed-trade concentration.

## Corrections in this demo

The old `strategy_diagnosis.py` annual calculation omitted each year's first-day return and selected top-N trades by absolute profit/loss. This demo defines conventions separately and checks compounded annual returns against ending NAV. The consistent benchmark starts half in each asset, charges entry fees and never rebalances; full-period return is +14.50%.

MA60's five most profitable round trips total approximately 11792.55 USDT, representing 103.19% of closed net profit and 53.75% of all profitable round-trip profits; the other 79 round trips total approximately -364.48 USDT. This measures concentration, rather than estimating return after removing five trades at about -3%: deleting trades changes subsequent shared cash and quantities.

MA60 outperformed the benchmark in 2022, 2025 and 2026 and underperformed in 2023 and 2024. Annual return differences cannot be added or establish that all cumulative excess came from 2022. Rebasing the existing path at end-2022 gives approximately +192.87% for MA60 and +235.47% for the benchmark; this is not an independent rerun.

## Follow-up guided by instructor feedback

The instructor recognised calculation fixes, independent replay and audit-package tools built on Argo. Their user value is less manual checking; passing originals and failing modified packages supply concrete evidence. Finding a high-return strategy was not the main objective, and a new factor platform was not requested.

Four follow-ups were specified: integration into the Argo workflow, automatic source-file checks, broader tests and hands-on competitor studies. For this demo, these mean:

1. Add a diagnostic entry to the existing results page that reads the current run automatically, avoiding manual file selection.
2. Automatically verify that code, WASM, configuration, prices and ledgers used in analysis match the registered version.
3. Extend beyond the three cases with new rules, boundaries, parameters and periods; distinguish calculation tests from strategy-validity research.
4. Perform the same tasks in other tools, rather than relying solely on website feature tables.

Return attribution helps reviewers explain results. It does not replace these four acceptance goals, and high concentration alone does not establish that a strategy lacks value.
