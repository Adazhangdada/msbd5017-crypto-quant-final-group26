# Accepted baseline before Step 8

Stable capabilities include trusted network selection, command preparation for arbitrary single deliveries on the new network, separate Proof download and independent receiver review. Legacy configuration and Records 9-13 are retained; recovery MA60 is Record #0 and Williams14 Record #1. Full research ZIPs, prices, fills and local run stores are not public.

## Williams14 manual user acceptance

- Run：`run-21bd4336154a46b396f9bbccbacd2ae7`。
- Analysis：`analysis-6b678585cd8846c1b75e8afee7fd716b`。
- Delivery：`delivery-f6c179681c52453ab723feb226fb24d7`。
- Manifest raw-byte SHA-256: `8fc2597dc928b4898a4433d4f72441bd15eb75a09b2edd9fd009cbb3772c1fd4`.
- The user sent the registration transaction: Record #1, block 48. Transaction and new-network identity are in its Proof under `proofs/run-deliveries/recovery-20261203/`.
- The user extracted downloaded ZIP materials, selected the corresponding Proof without a manually trusted digest and executed receiver review.
- Audit: `audit-bc1457023e3c485cad2c15829e833070`, completed at 2026-12-04 00:29:38 Beijing time.
- Files, metadata, diagnostics, replay, registration and expected-publisher checks passed; 172 fills and 1765 daily portfolio NAV values matched.
- Overall `verified_within_stated_scope`, stable inputs, freshness=current, errors=[]; historical sources remain unauthenticated and build identity unknown. Acceptance covered two roles on one machine, not installation on another machine.

## Usage

From the Windows PowerShell repository root, install per README, set `ARGO_CHAINLAB_PROFILE=recovery-20261203`, start `final_project/review_server.py` with the configured Python environment and open `http://127.0.0.1:8765/`. The old local environment is `build/diagnostics-venv`; new installations normally use `.venv`.

Registration preparation only displays commands; signing requires explicit user execution in the terminal. Reviewers use directories and Proofs; private keys and Keystore passwords never enter the page. `docs/RUN_ANCHORING_FIX.md` records the earlier fix-time state, including not-yet-registered Williams14. This page records subsequent acceptance without rewriting that history.

## Protected inputs and subsequent boundaries

Original byte digests protect configurations, all formal Proofs, frozen manifests/ZIPs, MA60/Williams14 delivery directories, historical audits and unattributed research changes. The local inventory is ignored `build/step8a/protected-before.json`. New reviews create separate records. Tool changes may mark old records stale; create a new audit rather than altering old records.

The checkpoint excludes research-diagnostic changes, personal configuration, full run inputs, development screenshots/logs and demo slides. Public Proof contains public network/account/digest information, not secrets. Saving the checkpoint does not send transactions, redeploy, rerun backtests or push.
