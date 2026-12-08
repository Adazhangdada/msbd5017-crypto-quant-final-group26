# Issues found while using Argo and their fixes

See the [capability inventory](project-capabilities.md) for classification and current status. These findings concern a specified version/execution path: five calculation/account issue categories plus a close-signal execution-model extension, rather than six generic bugs.

This explains why platform implementation was inspected and how changes affect backtests. Existing fixes passed tests locally on the author's machine; reruns must pin the intended source version. Issues are grouped by behaviour rather than counting debugging rounds as separate contributions.

| Issue | Effect | Implemented change | Review focus |
|---|---|---|---|
| Same-bar signal and fill | A close-only signal can execute using prices from that bar | Configurable next-bar market execution at the next Open | No signal-bar fill, next-open pricing and no fill after the final bar; limit orders retain different semantics |
| Available balance not synchronised promptly | Later buys can use stale cash or create negative cash | Update balance and buying power after fills | Sequential opening orders use updated cash; no overdraft |
| Buy validation omits fees | Notional fits but total with fees exceeds cash | Include fees in budget and recheck at execution | Reject insufficient cash including fees and after price gaps |
| Inconsistent Equity valuation | Holding-account return/risk statistics can be wrong | Cash plus each asset's marked position value, synchronised | Two-asset shared accounts and daily NAV reconciliation |
| EMA history too short | Only 20 bars, leaving no recursion after initialisation; EMA20 becomes SMA | Longer historical window with short-history fallback | EMA differs from SMA and warmup boundaries match independent implementation |
| Floating-point quantity/truncation | Intended 0.09 sale truncates to 0.08, or large tolerance oversells | Fix rounding/precision boundaries and add regressions | 0.08999... residue, 8/12 decimal precision and no rounding up genuinely sub-increment amounts |

These six areas interact, so return differences across debugging rounds cannot be added. Current case ledgers use fixes; see case results/review for returns, drawdowns and cash errors.

## Explain EMA20 warmup to users

The implementation requests the latest 60 bars. If unavailable, the data source errors and EMA requests 20. With no remaining bars for recursion, that is a 20-bar simple average. Once 60 bars exist, the first 20-bar average initialises recursion over the remaining 40.

This fixes permanent degeneration to SMA, but finite-window initialisation and fallback remain specific choices, differing from an EMA continuously updated over all history. Document window length, initialisation and whether trading is allowed with insufficient history, and fix conventions with boundary tests. Future initialisation changes require a new algorithm version, backtest and audit package.

The first independent Python version used all available history below 60 bars and produced 392 fills. Following the source fallback yielded 390, matching Argo. Identical indicator names do not ensure identical calculations.

## Suggested upstream issues

Separate issues/PRs should provide trigger examples, expected/observed results, fixes and tests. Prioritise execution timing, account-field definitions and EMA initialisation. Official CI already builds WASM fixtures and runs full tests; our role is to connect targeted regressions and verify actual fixed versions/logs, rather than establish CI for the first time.

Independent replay here shows that prices and stated rules can reproduce saved trades, not correctness of every platform feature. No issue/PR has been submitted to the teaching assistant's repository; any future submission should follow joint evidence preparation.
