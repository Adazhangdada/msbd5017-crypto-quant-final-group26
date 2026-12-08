# Freqtrade study: performing the same research tasks

November 30, 2026; Windows 11 / Python 3.13.9 / Freqtrade 2026.10. Dependencies, commands, timings, logs and results are in [evidence/summary.json](evidence/summary.json). Only the CLI was tested; the web interface, live trading and paper trading were not tested.

## Findings

Freqtrade already offers substantial backtesting, multi-strategy comparison, trade-signal analysis, run records and checks. These generic capabilities are not unique innovations of our project.

Our work remains specific: integrate verified calculation fixes into Argo, explain case results using consistent conventions, add diagnostics such as profit concentration, and connect inputs, calculation checks and delivery-version verification. These improve the Argo workflow without establishing overall superiority over Freqtrade.

## Tasks performed

The study uses the project's existing BTC/ETH daily bars, 1765 per asset. Original price SHA-256: `cbea5398f8947a3b4718029e44819828c7ac30e5919ae8373ebb2524cee1c610`. Data was converted to native feather format without fetching replacement prices. Backtest dates: 2022-03-02 to 2026-10-31; initial capital 10000 USDT, 0.1% fee per side, spot trading, at most two simultaneous asset positions. Strategies generate signals from completed daily bars and use native execution logic.

| Task | Action and observed output | Result |
|---|---|---|
| Strategy comparison | Run MA60, MA20 and native EMA20 together; export comparison table | Completed |
| Annual statistics | `--breakdown year` reports annual realised profit/loss, counts, wins/losses and profit factor | Completed; not daily mark-to-market annual returns |
| Trade inspection | Export MA60 signals separately, then use `backtesting-analysis` for entry/exit indicators | 83 round trips; [native CSV](evidence/ma60-indicators.csv) |
| Historical results | `backtesting-show` reloads results without rerunning | Completed |
| Run records | Outputs include run_id, notes, strategy source and sanitised configuration | ZIP contents and metadata inspected |
| Lookahead check | MA60 sample of 10 trades | No bias detected in the sample; not exhaustive proof |
| Warmup check | Native EMA20 with 20/60/120/240 historical bars | Last-bar indicator differences approximately 0.420%/0.010%/-0.000%/0.000% |

The EMA reference is the final indicator computed by that command using the full supplied history; displayed values are rounded. Values near zero do not prove identical paths or unchanged trades. EMA here uses native TA-Lib and **does not reproduce Argo's finite-window fallback rule**.

### Inspecting one trade

MA60 BTC example: 2022-03-02 close 43892.98, MA60 approximately 40913.12; native records show a buy on 2022-03-03 at 43892.99 and a sell on 2022-03-05 at 39148.65. The analysis CSV links this trade to moving averages and prices on its entry/exit signal bars.

Indicator and signal tracing for individual trades already has mature implementations. Our CLI is an auxiliary entry point within the Argo workflow.

## Returns confirm output generation only

| Native case | Round trips | Cumulative return | Closed-trade drawdown | Native-wallet drawdown |
|---|---:|---:|---:|---:|
| MA60 | 83 | +117.05% | −21.20% | −29.20% |
| MA20 | 189 | +30.23% | −22.93% | −26.73% |
| EMA20 | 194 | +68.98% | −18.32% | −25.29% |

The two drawdown columns come from different native report fields. The first cannot be directly compared with our daily-close mark-to-market reconstruction. Native-wallet sampling times also need to be established before treating similarly named metrics as equivalent.

These figures cannot rank performance against Argo's +114.28% or other results. Start dates, warmup, quantity determination times, exchange precision, simultaneous-order handling and forced closing were not aligned rule by rule; 83 round trips are not 83 orders. Our Argo case has 168 fills forming 84 complete round trips.

The report's `Market change` of approximately +26.64% also cannot replace our fee-adjusted portfolio buy-and-hold benchmark with the same starting point.

### An additional diagnostic

We computed MA60's five most profitable round trips from the native trade JSON; they represent approximately 105.36% of total net profit. This is **our calculation from exported trades**, rather than a native button observed in this run. Dependence on a small number of trades is worth examining in other tools as well.

A diagnostic absent from the commands used here may still exist in Freqtrade plugins, notebooks or community tools.

## Issues encountered

1. **Installation and network**: local pip installs repeatedly stalled; uv eventually installed successfully in an isolated environment. Binance's main domain returned 451; the official market-data-only domain supplied public trading rules. No trading key was used. Rules were fetched currently, rather than reconstructed historically.
2. **Command arguments**: analysis and display commands do not accept every backtest strategy argument. Their help must be checked separately.
3. **CSV filename collisions**: multi-strategy analysis wrote `group_0.csv` and `indicators.csv` sequentially, overwriting earlier output. We backtested and analysed MA60 separately and checked the CSV's 83 rows and first MA60 value. Competitor source was unchanged.
4. **Appending to an existing lookahead CSV failed**: pandas 3.1.1 produced a string/float column-type conflict on repeated output. The [failure log](evidence/lookahead-existing-csv-failure.log) is retained. Using a new filename passed; other versions were not established to have this issue.
5. **Exit 0 alone was insufficient**: initial configuration-validation and argument errors still returned 0 from the module entry point. The runner also checks error logs and actual outputs. Earlier failures were not counted as passes.

## Reproduce

Run from the repository root. The isolated environment below avoids conflicts between Freqtrade's pandas version and this project's dependency range.

```powershell
python competitors/freqtrade/prepare.py
python -m venv build/freqtrade-env
uv pip install --python build/freqtrade-env/Scripts/python.exe freqtrade==2026.10
& build/freqtrade-env/Scripts/python.exe competitors/freqtrade/run_study.py
python competitors/freqtrade/collect_evidence.py
```

The first conversion command needs pandas/pyarrow from this project's requirements. See the [Windows environment snapshot](evidence/requirements-windows.txt); direct Linux/macOS compatibility is not guaranteed. Local network workarounds were confined to installation/backtest subprocesses; system proxy settings were unchanged.

Each run uses a new lookahead output filename. After failure, `--retry-failed` retries only failed tasks and retains prior failure states. Large raw outputs remain under `build/freqtrade-study/`; the repository stores readable logs, CSVs and summaries. CSVs and logs are native outputs; `summary.json` and its concentration metric are our compilation.

## Implications for our project

- **Reuse established capabilities**: trade details, annual statistics, basic indicators, records and exports are already available.
- **Prioritise local fixes and independent verification**: evidence for signals, fills, fees, cash and precision should follow a real Argo run.
- **Ask concrete analytical questions**: which trades or years drive profit, how much allocation explains, and how fees matter. State each metric's convention precisely.
- **Link delivery verification to the same experiment**: align input versions, actual builds, results and receipts. Display blockchain matching separately from computational correctness.
- **Distinguish other tools' tested scope**: the later [QuantConnect/LEAN local study](../quantconnect/README.md) does not cover its cloud IDE.

Official references: [backtesting and export](https://www.freqtrade.io/en/stable/backtesting/), [signal analysis](https://www.freqtrade.io/en/stable/advanced-backtesting/), [lookahead analysis](https://www.freqtrade.io/en/stable/lookahead-analysis/), [recursive analysis](https://www.freqtrade.io/en/stable/recursive-analysis/), [Binance public market-data domain](https://github.com/binance/binance-spot-api-docs/blob/master/faqs/market_data_only.md). Findings concern the tested version; documentation pages can change.
