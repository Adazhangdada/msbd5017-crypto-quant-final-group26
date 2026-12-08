# Historical validation summaries

These are retained historical observations extracted from the pre-cleanup handover documents at commit `9523b7e403f22925cb885d1e0dbc56f91ad534db`. They are not new executions, independent validation of the cleanup, or replacements for original logs. Original document bytes remain in `backup-before-cleanup`.

## Earlier workbench and delivery validation

Full local history includes three-case Argo reruns/730-fill checks, Windows Go tests, single-run import/analysis/delivery, actual Record #13 registration and read-only review, tamper/missing-input experiments, bilingual checks and history management.

Observed demonstrations: original ZIP + Proof with no manual digest passed 168-fill/1765-day and chain checks; absent Proof showed unregistered; changing only fills failed file checks and blocked replay; updating fills and manifest together made files internally consistent but failed replay and original-Proof binding; mismatched Proof failed. Failed prerequisites did not query RPC and must not be described as RPC-query failures.

## Record 0 handover validation

- Installing locked Bun dependencies, compilation and TypeScript checking passed in a separate cleanup directory.
- All 107 Python tests passed. The first run inherited incomplete temporary Git configuration; removing GIT_CONFIG environment variables only in the test process allowed a complete passing rerun. No Git configuration files or business rules changed.
- Actual contract/TypeScript passes: 20 (8 Solidity + 12 Mocha), with 1 explicit skip because the private original ZIP was absent. Hardhat's total 21 includes the skip. Simulated-chain tests are not Chainlab transactions.
- Website: 15 existing low-level checks, 13 current delivery-rule groups and 23 real Chrome checks passed. A real read-only new-network query returned MATCH; injected faults and mock RPC were distinguished. Three scenarios, downloads, six pages and mobile layouts were checked.
- Actual cleanup-directory receiver audit audit-8bc3afbbaa33422e8dcb6588e66c7617 used only authorised ZIP contents and new Proof, reimported/replayed independently and passed files, metadata, diagnostics, replay and chain: 168 fills/1765 daily NAV, freshness=current, errors=[], source still unknown/unverified. No sender Run/Analysis store or packaged programs were used.
- The full ZIP was only used for authorised local testing and is excluded from this branch. Original #13/new #0 Proofs, both trusted configurations, original ZIP and Manifest match earlier protected hashes. Old three-case packages and #12 frozen sources passed byte-for-byte website-export checks.
- No real on-chain transaction or further public deployment occurred in this round. RPC success records only the observation time and does not guarantee future endpoint persistence.

No second-machine installation was accepted. Python used an existing local numerical environment; Node dependencies were installed independently in the cleanup directory. Local isolation is not cross-machine acceptance.
