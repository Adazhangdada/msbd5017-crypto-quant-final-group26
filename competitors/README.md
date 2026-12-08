# Hands-on competitor studies

These records document completed research tasks, rather than a feature brochure or return ranking.

| Tool | Study focus | Report |
|---|---|---|
| Freqtrade 2026.10 | Native CLI backtesting, signal tracing, run records, lookahead and EMA warmup checks | [Study and logs](freqtrade/README.md) |
| vectorbt community edition 1.2.2 | Shared multi-asset cash, parameter batches, accounts and exposure, costs and charts | [Study and exported results](vectorbt/README.md) |
| QuantConnect / LEAN | Local build of the official open-source engine, native Crypto accounts, fills/statistics/Object Store; cloud IDE untested | [Study, fees and timing conventions](quantconnect/README.md) |

The studies use the same original market data, but starting points, precision, allocation and end-of-period handling were not aligned rule by rule. Returns and execution speeds therefore are not ranked. The QuantConnect study covers local LEAN, rather than its cloud product.

Implications for this project: analysis and recordkeeping already have mature implementations. Prioritise connecting calculation fixes, independent replay, diagnostic explanations and delivery verification to a real Argo run; generic indicators and simple packaging are not unique innovations.
