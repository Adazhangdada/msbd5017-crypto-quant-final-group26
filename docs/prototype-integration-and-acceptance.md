# Prototype integration and acceptance preparation

## Integration entry point for teammates

Run from the repository root:

```bash
python final_project/review_workflow.py prepare
```

On Windows use the project environment's Python; on macOS use Python 3.10+ with requirements.txt installed. The CLI locates the repository relative to itself, independent of working directory. stdout contains one JSON object. Exit 0 means local preparation completed, 1 a failed check, and 2 an input/environment error. Process startup alone is insufficient.

Example result:

```json
{"schema":"group27.review-preparation.v1","status":"ready","review_id":"review-...","report_path":".../build/review/review-.../report.json"}
```

The prototype reads report_path. Each run creates a separate UUID directory without overwriting old records. Logs are stored there and excluded from Git by default. Reports contain no secrets; execution does not send transactions, connect to testnet, run packaged code or rebuild the Go engine.

For a quick view of saved data, `--skip-replay` is available, but the interface must show calculation NOT RUN rather than PASS. status=ready only means analysis is available to the UI, rather than full certification.

## Report fields

The frontend can use the [example report](examples/README.md) for layout, but real displays must read current outputs rather than treating examples as live state. Run rebuild/check commands sequentially to avoid concurrent changes to the same inputs/results.

| Field | Page purpose |
|---|---|
| schema, review_id, created_at | Format version, current check ID and time |
| environment | Actual tool Git commit/dirty state, Python and OS; Argo build explicitly unchecked |
| source_check.status/files | Approved-file agreement, changes or missing inputs |
| calculation_check | Independent replay pass/fail/not_run/blocked |
| diagnostics | Diagnostic recalculation status |
| cases[].summary | Original case return, drawdown, trade count and NAV |
| cases[].market_analysis | Original regime, exposure and fee analysis |
| cases[].return_diagnostics | Annual comparison, concentration and profit/loss reconciliation |
| cases[].package_check | Package fingerprints, summary reconciliation and saved receipt agreement |
| cases[].package_check.online_check | Always not_run for this command; never display a fresh on-chain PASS |
| cases[].native_argo_run_id | Currently null: historical import, rather than a fabricated native Argo ID |

Reject unsupported schema versions. Additional fields may be ignored; missing required fields, unknown states or nonzero process exit must produce clear warnings rather than reuse an earlier PASS.

See `config/review-report.schema.json`. `source_bindings` also compares declared price, ledger, indicator/engine configuration and strategy-source fingerprints. `trusted_chain_configuration` compares saved receipts with approved network, genesis, contract, publisher and package hashes. This is static configuration matching, not online publisher/transaction confirmation.

## Display three check types separately

1. **Calculation**: independent Python agrees with saved ledgers; only three fixed rule sets are supported.
2. **Files**: current files match a trusted-version inventory, obtained from trusted Git. User edits must not automatically regenerate an approved inventory.
3. **Chain**: local checks compare saved proof and file hashes only. Actual read-only queries reuse `bun run chainlab:verify`, distinguishing unavailable/wrong networks and receipt mismatch, without a private key. Never call anchor or unlock accounts just to verify.

Configurations, prices, ledgers, code, packages and proof are listed in `config/review-sources.json`. This is a fixed-case baseline, not a general authorisation system. Research owners must confirm inputs and create a new version for new experiments; old inventories do not validate unknown experiments.

## Local rehearsal

November 30 local results: 16 boundary tests passed, 58 fixed files matched, 730 fills replayed consistently, report matched the JSON schema, and two consecutive case generations matched. See [check results](evidence/2026-11-30-preparation.json).

At that checkpoint, local contracts had not passed again: normal compilation stalled on a Hardhat compiler-cache lock; an isolated-cache attempt was stopped without a result. Pre-build TypeScript checking also failed; generate types through compilation before attributing errors to code. Retain full logs rather than substituting historical passes from another environment.

Parameter checks on the same historical prices gave MA54/60/66/75 returns approximately +144.0%/+114.3%/+98.2%/+60.5%. All four are positive but differ substantially; this is sensitivity analysis. Fees, data and reference execution stay unchanged while warmup varies by period; it is not out-of-sample validation.

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s final_project -p test_review_workflow.py -v
python final_project/review_workflow.py prepare
python final_project/parameter_sensitivity.py
```

Redrawing screenshots additionally requires `requirements-demo.txt`. Open `final_project/diagnostics/index.html` for three-case diagnostics; this is not yet connected to native Argo pages.

Contracts have separate checks: after locked installation run `bun run build`, `bun run typecheck`, `bun run test` in order. Tests use simulated chains, rather than testnet transactions. Existing fixtures/scripts suffice; contracts need not be rewritten.

## Acceptance order after prototype delivery

| Scenario | Expected behaviour |
|---|---|
| Normal three cases | Sources/packages match, 730 fills replay, diagnostics display; online verification remains NOT RUN |
| Modified code/configuration/data copy | source changed; stop untrusted scripts rather than retain calculation PASS |
| Changed trade quantity | File/package failure; no reuse of old results as current |
| Deleted input | missing or explicit error, rather than a tamper finding or continued replay |
| Modified proof | Mismatch with trusted inventory/package; arbitrary self-declared contracts are not trusted publishers |
| Skipped replay | not_run, distinct from both fail and pass |
| Repeat run | New UUID directory; no overwrite |
| Network unavailable | Local checks can complete; online unavailability displayed separately |
| Unknown strategy or partial exit | Report unsupported rather than applying three-case logic |

Modify copies or temporary fixtures, never registered originals.

## Interpreting broader tests

The added GitHub Actions workflow runs Python boundary tests, three-case preparation and parameter checks on pushes/PRs and saves reports. Workflow existence does not establish a successful GitHub run; inspect actual run records. It neither builds Go nor uses wallets, and does not replace contract tests.

Automated boundaries cover changed/missing files, path escape and overwrites. MA54/60/66/75 sensitivity uses independent Python, first requiring MA60 baseline agreement. It is neither a new Go backtest nor out-of-sample evidence, and does not cover every platform path.

MACD, partial fills and complex orders need explicit rules/new ledgers before support can be claimed. Native integration should save real native IDs and actual WASM/engine versions, replacing historical-import labels.

## Hands-on competitors: Freqtrade and vectorbt

| Same task | Argo and our extension | Freqtrade | vectorbt community edition |
|---|---|---|---|
| Trace trade rationale and account changes | Prototype operation/step recording pending teammate acceptance | MA60 entry/exit indicators and fills exported; accounts not aligned trade by trade | Orders/logs/daily cash/NAV/exposure exported; account reconstructed consistently from native fills |
| Compare parameter versions | Same pending status | MA60/MA20/native EMA20 together with run_id and notes | MA54/60/66/75 batch comparison; shared cash within groups |
| Inspect concentration and annual differences | Same pending status | Native annual realised profit/loss; concentration calculated separately from exported trades | Standard statistics/exposure/cost sensitivity executed; concentration/annual topic untested |
| External delivery-version verification | Same pending status | ZIP contains source/config; full provenance/chain verification unassessed | Object save/reload passed; full provenance/chain verification unassessed |

Commands, limits and outputs are in [competitor studies](../competitors/README.md). A later [QuantConnect/LEAN local-engine study](../competitors/quantconnect/README.md) covers native Crypto accounts, fills, statistics and Object Store, without cloud UI testing. This is not a fair timing benchmark: our page was not yet integrated, and Python replay of saved ledgers cannot be compared with another tool's full backtest.

Record versions, steps, time, outputs and limits for each task. Untested does not mean unsupported; avoid unjustified feature exclusions or overall-superiority claims.
