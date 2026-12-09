# Tests and fixtures for the lean release

This branch contains code and necessary fixtures, excluding complete historical screenshots, run logs and full delivery packages. This document records observed summaries; full logs remain in local build output.

## Standard regression

From the root, after installing Python and JavaScript dependencies per README:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s final_project -p 'test_*.py'
bun run build
bun run typecheck
bun run test
```

Python unit/integration tests generate isolated runs and delivery fixtures. Proof-download/version-binding tests do not need the private Record #13 run store. Mock Proofs test local binding boundaries, not real on-chain success.

`test/fixtures/batch-delivery-manifest.json` is a fixed-byte original #12 manifest fixture containing declared paths/digests but no research files. Simulated-chain tests check the original commitment without changing production algorithms or originals. A simulated-chain acceptance case requiring the private real #13 ZIP explicitly skips if absent; a skip is not a pass.

Existing configuration verifies source hashes strictly by original bytes. Fresh checkouts need CRLF for review_workflow.py, requirements-demo.txt, audit-tools.ts, delivery-tools.ts and verify-delivery.ts to match the original baseline; .gitattributes fixes these 5 files. Their SHA-256 values were verified against existing approvals without changing rules or approving arbitrary versions.

## Included complete Williams14 example

The original [Williams14 Review Package](../examples/review-packages/README.md)
is now included for file-only or full local receiver review. Its bytes, 16-file
manifest and recovery Record #1 Proof are preserved. The example README gives
an offline CLI check and workbench steps. Live chain checks require available RPC;
no signing key or transaction is required. Existing tests looking for old private
paths do not automatically discover this example and may still skip. This new
publication does not change the historical test counts below.

## Actual Record #13 receiver review (separately authorised inputs)

Provide reviewers the original ZIP and corresponding Proof through controlled access, without private keys or the original research directory. After extraction, select directory + Proof in the Reviewer workbench with no manual digest. Expected files/replay/chain results pass, matching 168 fills and 1765 daily NAV values; historical sources remain unauthenticated.

No Proof means registration is not established. Report network unavailability separately from digest mismatch. Use copies for abnormal cases, never formal deliveries. The full local version previously completed this real acceptance; a branch without an actual chain query cannot claim a fresh successful query.

## Website tests

Tests remain under web/argo-research-audit, writing by default to ignored build/qa/website. Full export/browser checks need authorised #12 frozen materials and a local browser; these are not prerequisites for clean-source unit tests, nor do they publish internal preview pages automatically.

Historical workbench browser demos depend on private Run/Analysis stores and screenshot examples, retained locally rather than in the lean candidate. Native file selection and full bilingual flows can be manually accepted in the formal 8765 workbench.

## Observed cleanup-branch results

Executed on 2026-12-03 in a separate cleanup working directory:

- Python: all 104 tests passed.
- Bun frozen-lockfile installation, Hardhat compilation and TypeScript checking passed.
- Contracts/TypeScript: 8 Solidity + 12 Mocha passed; 1 simulated-chain test requiring the private ZIP explicitly skipped. Hardhat total 21 includes the skip; actual passes are 20. No Chainlab transactions occurred.
- Website browser-script syntax passed; full website browser acceptance was not repeated in that round.
- A separately supplied original MA60 ZIP was extracted in the cleanup directory. Only directory and formal Proof were passed, without a manual trusted digest. Independent receiver review passed files, metadata, diagnostics, replay and actual Chainlab read-only verification: 168 fills, 1765 daily NAV, freshness=current, errors=[]. Source identity remained unknown/unverified.
- SHA-256 for all 2744 protected original-workspace files remained unchanged against the existing inventory.
- New/modified candidate files had no detected personal absolute paths or key-format matches; Qiyuan's additions were preserved. Historical master documentation and research source were not rewritten during that cleanup.

Complete test logs and receiver records remain local under build, excluded from Git. Python tests used an existing numerical environment; Node dependencies were installed independently in the cleanup directory. This is not fresh-Windows or cross-machine acceptance. Real chain reads describe observations at execution time rather than guaranteed future RPC availability.
