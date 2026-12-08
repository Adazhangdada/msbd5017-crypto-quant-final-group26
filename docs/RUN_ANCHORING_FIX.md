# Single-delivery registration entry fix for the new network

## Problem and fix

Recovery mode previously prepared registration instructions only for deliveries with existing MA60 recovery Proof; generic registration/verification scripts still used legacy network configuration. New Williams14 could be backtested, analysed and packaged, but the page could not supply the correct new-network registration command.

`scripts/run-chain-profile.ts` now allows only a trusted local terminal to select `legacy` or `recovery-20261203`. Generic single-delivery registration and read-only verification share the selection: legacy retains old configuration and recovery reads saved new-network configuration. Its MA60 target provides historical recovery context rather than restricting generic deliveries. Old `chainlab-tools.ts`, recovery-specific scripts and both JSON configurations are unchanged.

After checking frozen files and manifest, the page generates a PowerShell command for the selected Delivery, including network profile, Delivery ID and manifest raw-byte SHA-256. The page neither executes it nor handles passwords. The terminal script still requires exact-digest approval and rejects existing Proofs, pending registrations and duplicate on-chain digests. `finally` clears that approval.

Proof remains outside the frozen ZIP; recovery uses `proofs/run-deliveries/recovery-20261203/`. Download requires managed-delivery/Proof binding checks. The receiver uses generic read-only verification with an explicit trusted profile, without the MA60-specific target restriction, signing secrets or registration approval; its connected account list is empty.

## User workflow

1. Stop the old workbench service, then restart with the existing Python environment after setting `$env:ARGO_CHAINLAB_PROFILE='recovery-20261203'`.
2. Ctrl+F5 and select the existing Run, analysis and Delivery. No rerun, reimport or repackaging is needed.
3. Audit & Delivery -> Prepare Anchoring Command; check the delivery, manifest digest, new contract and publisher account.
4. Only after deciding to register, manually execute the whole command in PowerShell from the root and enter the local Keystore password. On failure, inspect results and pending state before retrying.
5. On success, refresh saved Proof and download the original ZIP and separate delivery Proof.
6. The reviewer independently extracts the ZIP, selects directory and Proof, and may leave the manual digest blank. Retain the trusted new-network profile. Historical source-authentication limits remain.

Step 4 was not executed during this fix. At that checkpoint, new Williams14 had no real Chainlab Proof. Simulated-chain receipts are labelled test-only and cannot substitute for formal Proof.

## Observed validation

- Contract compilation and TypeScript checking passed; contracts and calculation algorithms were unchanged.
- All 109 Python regressions passed. The initial run had 2 environment errors from incomplete inherited `GIT_CONFIG_*`; a full rerun passed after removing them only from that process, without changing user Git configuration.
- All 24 Hardhat tests passed (8 Solidity, 16 Mocha), using only in-memory-chain transactions, including simulated registration and transaction/event/digest checks for the actual frozen Williams14 delivery.
- Chrome with temporary local service 8766 verified correct Williams14 commands/new contract, byte-identical ZIP download, no formal Proof download when absent, no duplicate MA60 commands and byte-identical existing recovery MA60 Proof download. It was separate from the user's 8765 service; the formal entry required restart and user acceptance.
- Isolated Williams14 ZIP review passed files/diagnostics/replay: 172 fills, 1765 daily NAV, freshness=current, errors=[]. Without Proof, chain status was not_registered and overall status partial.
- Isolated original MA60 ZIP with only new-network Record #0 Proof passed actual generic read-only chain verification and files/diagnostics/replay: 168 fills, 1765 daily NAV, publisher matched, freshness=current, errors=[].
- Raw-byte SHA-256 protection covered both trusted configurations, original recovery scripts, existing Proofs, frozen delivery manifest and ZIP.

Evidence remains in local ignored `build/new-run-anchor-fix/`: browser screenshots/results, simulated-chain evidence, two isolated audits, regression logs and protected hashes. No public deployment, push or real transaction occurred.
