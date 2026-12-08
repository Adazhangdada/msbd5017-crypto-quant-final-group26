# vectorbt study: parameter batches, shared cash and analysis

November 30, 2026; Windows 11 / Python 3.13.9 / vectorbt community edition 1.2.2. No PRO features, exchanges, accounts or online prices were used. Configuration, versions and check results are in [summary.json](evidence/summary.json).

## Findings

vectorbt is a Python research library supporting parameter batches, shared multi-asset cash, fill/fee records, daily NAV, exposure and interactive charts. Compared with Freqtrade, researchers must define more of the data, signal timing and grouping conventions themselves; unreasonable assumptions can also be encoded.

Our contribution is therefore specific Argo fixes, workflow integration and verification evidence. Allocation, cost and parameter analysis already exist in the field.

## Tasks performed

| Task | Native interface and observed result |
|---|---|
| Indicators and parameters | `MA.run` + `Portfolio.from_signals`: MA54/60/66/75, four experiments |
| Shared multi-asset cash | BTC/ETH share 10000 USDT within each group; the four groups are independent |
| Fills and accounts | Export orders, logs, cash and daily NAV; reconstruct cash/holdings from orders, maximum NAV difference approximately 7.28e-12 |
| Standard analysis | Executed `stats`, `gross_exposure`, fee, drawdown and trade statistics |
| Cost sensitivity | Same MA60 with fees of 10/20/40bp per side |
| Processing order | Process BTC first or ETH first with identical signals; positions and returns differ |
| Save and reload | Save/reload Portfolio object; daily NAV matches |
| Interactive chart | Native `plot` exports NAV, cash and exposure HTML to local `build/vectorbt-study/ma60-native.html` |
| Signal timing | Three-bar example contrasts unshifted signals with a one-bar shift |

Cash/NAV checks reconstruct accounts given native fills; they do not independently generate the same fills from prices. This differs from the independent replay of our three fixed Argo cases.

## Aligned conditions

The study uses the project's original BTC/ETH daily bars, SHA-256 `cbea5398f8947a3b4718029e44819828c7ac30e5919ae8373ebb2524cee1c610`.

Indicators warm up on preceding history. All parameter groups start flat on 2022-03-17 and end on 2026-10-31, with 1690 daily observations. Close-based signals are shifted one bar for next-open fills; valuation is at daily close. Each buy uses 45% of available cash under native percentage sizing inclusive of fees. No leverage, slippage, exchange minimum quantity or forced final sale is modelled.

We **separately construct the benchmark using the native engine**: equal BTC/ETH allocation at the same initial open, entry fees included in the budget, held to final close with no unexecuted exit fee. Return is +34.88%. This is not the default statistics table's Benchmark or risk-adjusted alpha.

## Parameter results

| Period | Cumulative return | Daily NAV drawdown | Fills | Mean closing exposure | Days flat at close |
|---|---:|---:|---:|---:|---:|
| MA54 | +147.45% | −27.49% | 156 | 38.07% | 705 |
| MA60 | +134.75% | −29.15% | 162 | 38.68% | 688 |
| MA66 | +97.79% | −30.29% | 160 | 38.93% | 673 |
| MA75 | +70.59% | −36.77% | 150 | 39.57% | 662 |

All four parameters were tested on already inspected history. Selecting the best result would not establish out-of-sample validity. Parameter sensitivity also supports reporting more than the most attractive curve.

Dates, quantity determination times and precision differ from the original Argo cases; +134.75% here versus +114.28% there cannot rank platforms. The 162 fills here correspond to 81 closed round trips; fill counts and round-trip counts are distinct.

### Processing order affects results

MA60 returns +134.75% with BTC first and +123.52% with ETH first, approximately 11.23 percentage points apart. Signals, initial cash and fees are identical.

When both assets buy simultaneously, the first takes 45% of available cash and the second takes 45% of the remainder. This is an allocation rule that the product and user should specify explicitly, rather than leaving it implicit in execution order.

### Cost sensitivity

MA60 with fees of 10/20/40bp per side returns +134.75%/+121.83%/+98.11%. These are resimulated results, rather than fees subtracted directly from the original return.

## Signal timing requires explicit modelling

The three example bars have opens 90, 100, 120 and closes 90, 110, 105. Only at the second-day close is it known that 110 exceeds MA2=100 and produces a buy signal.

- Applying that day's signal to that day's open makes the native engine buy at 100 on day two, a price already in the past when the decision becomes available.
- Shifting the signal one bar makes it buy at 120 on day three, aligning the timing.

This is not a vectorbt bug: the low-level interface delegates modelling responsibility to its caller. Official documentation also recommends shifting close-based signals. Argo's execution rules, signal availability and fill-price source should be specified together; formula checks alone are insufficient.

## Demonstration and outputs

![Comparison plotted from native exported results](evidence/study-overview.png)

We plotted the figure from exported results; **it is not a vectorbt interface screenshot**. The native interactive HTML remains in local build output and is regenerated on rerun, showing NAV, cash and exposure.

- [MA60 native statistics](evidence/ma60-native-stats.csv)
- [Native orders for four groups](evidence/native-orders.csv)
- [MA60 daily NAV, cash and closing exposure](evidence/ma60-daily.csv)
- [Native log sample](evidence/native-log-sample.csv)
- [Run summary](evidence/summary.json)

## Reproduce

Run from the repository root in a separate environment to avoid changing other project tools' dependencies.

```powershell
python -m venv build/vectorbt-env
uv pip install --python build/vectorbt-env/Scripts/python.exe vectorbt==1.2.2 pyarrow
& build/vectorbt-env/Scripts/python.exe competitors/vectorbt/run_study.py
& build/vectorbt-env/Scripts/python.exe competitors/vectorbt/render_results.py
```

See [requirements-windows.txt](evidence/requirements-windows.txt) for the local environment snapshot. Initial execution can require Numba compilation. The recorded same-process warm run of approximately 0.07 seconds excludes imports, analysis and charts and already uses compiled caches; it cannot be compared with full Freqtrade commands or Argo UI operations.

Integration encountered two data-shape issues: indicator outputs contain a parameter level requiring explicit asset-column alignment; some statistics become scalars with a single group. The script handles these caller-side issues; they are not competitor calculation defects.

Saving/reloading objects supports local recovery rather than secure delivery verification. This example reads only its own newly written object. Full functionality, PRO, live trading and automatic lookahead checks were not tested; untested does not mean absent.

Official references: [Portfolio API and shifting close-based signals](https://vectorbt.dev/api/portfolio/base/), [version and community edition](https://pypi.org/project/vectorbt/1.2.2/), [licence](https://vectorbt.dev/terms/license/). The library was installed and called without copying its source into this project; its licence is Apache 2.0 with the Commons Clause.
