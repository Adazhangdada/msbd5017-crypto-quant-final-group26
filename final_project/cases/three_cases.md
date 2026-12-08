# Three candidate strategies and the buy-and-hold benchmark

These accounts were backtested separately, rather than pooled into a multi-strategy portfolio. Strategies were selected after historical exploration; results are descriptive comparisons, rather than independent out-of-sample validation.

## Full-period performance

The custom benchmark allocates half the initial capital to BTC and half to ETH, buys at the first-day open after fees and does not rebalance. It is not an officially published market index.

| Strategy | Cumulative return | Maximum drawdown | Return difference (percentage points) | Relative wealth growth | Fills |
|---|---:|---:|---:|---:|---:|
| Buy-and-hold benchmark | +14.50% | -68.87% | 0.00 | 0.00% | 2 |
| MA60 simple moving average | +114.28% | -31.48% | +99.78 | +87.15% | 168 |
| EMA20 exponential moving average | +89.27% | -28.00% | +74.77 | +65.30% | 390 |
| Williams %R 14 | +54.09% | -40.30% | +39.59 | +34.58% | 172 |

Return difference subtracts benchmark cumulative return from strategy cumulative return; relative wealth growth divides strategy ending wealth by benchmark ending wealth and subtracts one. Neither is annualised return or market-risk-adjusted alpha.

## By market regime

Regimes use the BTC trailing 30-day return known on the previous day; falling means days following a recent decline, rather than an entire bear market. Regime days can be non-contiguous. 1 bp = 0.01%.

### Rising

| Strategy | Days | Days with positions | Mean opening exposure | Mean daily net return bp | Benchmark bp | Mean daily excess bp |
|---|---:|---:|---:|---:|---:|---:|
| MA60 simple moving average | 445 | 444 | 74.23% | +17.92 | +22.98 | -5.07 |
| EMA20 exponential moving average | 445 | 429 | 71.70% | +15.66 | +22.98 | -7.32 |
| Williams %R 14 | 445 | 70 | 9.38% | +3.18 | +22.98 | -19.80 |

| Strategy | Price contribution per unit exposure bp | Fee deduction per unit exposure bp | Net return per unit exposure bp |
|---|---:|---:|---:|
| MA60 simple moving average | +24.31 | -0.17 | +24.13 |
| EMA20 exponential moving average | +22.56 | -0.72 | +21.84 |
| Williams %R 14 | +36.86 | -2.94 | +33.92 |

### Falling

| Strategy | Days | Days with positions | Mean opening exposure | Mean daily net return bp | Benchmark bp | Mean daily excess bp |
|---|---:|---:|---:|---:|---:|---:|
| MA60 simple moving average | 329 | 11 | 1.52% | -0.10 | +6.18 | -6.28 |
| EMA20 exponential moving average | 329 | 27 | 5.43% | -6.22 | +6.18 | -12.40 |
| Williams %R 14 | 329 | 303 | 61.26% | +7.08 | +6.18 | +0.90 |

| Strategy | Price contribution per unit exposure bp | Fee deduction per unit exposure bp | Net return per unit exposure bp |
|---|---:|---:|---:|
| MA60 simple moving average | +8.14 | -14.68 | -6.54 |
| EMA20 exponential moving average | -103.65 | -10.90 | -114.55 |
| Williams %R 14 | +12.14 | -0.58 | +11.55 |

### Sideways

| Strategy | Days | Days with positions | Mean opening exposure | Mean daily net return bp | Benchmark bp | Mean daily excess bp |
|---|---:|---:|---:|---:|---:|---:|
| MA60 simple moving average | 960 | 551 | 34.64% | +1.47 | -1.52 | +2.99 |
| EMA20 exponential moving average | 960 | 516 | 35.03% | +3.48 | -1.52 | +5.00 |
| Williams %R 14 | 960 | 601 | 40.27% | +3.21 | -1.52 | +4.73 |

| Strategy | Price contribution per unit exposure bp | Fee deduction per unit exposure bp | Net return per unit exposure bp |
|---|---:|---:|---:|
| MA60 simple moving average | +5.69 | -1.44 | +4.25 |
| EMA20 exponential moving average | +13.05 | -3.12 | +9.93 |
| Williams %R 14 | +9.04 | -1.08 | +7.96 |

## Interpretation

MA60 mostly held cash in the falling regime; EMA20 retained some exposure with a negative price contribution; Williams14 held more exposure with a positive price contribution. These are ledger observations; this table alone cannot establish predictive signals or attribute profit and loss conclusively to a particular trading behaviour.

Fees are deductions. Per-unit-exposure metrics divide sums of returns or fees by summed effective daily opening exposure; small exposure amplifies ratios, and a day can incur fees even after selling all holdings. Read raw daily returns and invested-day counts alongside these ratios.

Ledger and daily profit/loss checks are complete for all three cases. `independent_replay.py` also computes indicators, signals and trades independently from prices; trade-by-trade alignment is in `independent_validation.json`. Computational consistency does not establish independent out-of-sample validity or replace review of the Argo build and full tests.

Each case's `audit_package.json` stores trades and NAV; `case_summary.json` stores package hashes and reconciliation errors. The three confirmed v2 packages were registered on chainlab and passed original/tamper checks; receipts are under proofs/chainlab/, with details in the [testnet results](../../docs/chainlab-results.md). v2 fingerprints differ from historical MA60 v1; any rebuilt or modified files require fresh checks, rather than assuming new outputs are registered.
