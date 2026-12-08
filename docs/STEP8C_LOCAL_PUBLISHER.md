# Step 8C: researcher-local wallets and independent reviewer trust

The minimal implementation reuses Hardhat CLI, Keystore, existing contracts and receiver review. No web wallet or login system was added; the page never reads private keys/passwords. Default network files and historical Proofs are unchanged.

## Researcher

Each researcher configures `PRIVATE_KEY` in their own local Hardhat Keystore:

```powershell
bunx hardhat keystore set PRIVATE_KEY
```

Enter the key and Keystore password only at local interactive prompts, never in commands, pages, project files or Git. Researchers must do this themselves and must not replace a shared developer Keystore. Existing `hardhat.config.ts` uses `configVariable("PRIVATE_KEY")`; no contract or personal-configuration commit is needed.

Set the **corresponding public address** in the workbench PowerShell terminal, then start:

```powershell
$env:ARGO_CHAINLAB_PROFILE = 'recovery-20261203'
$env:ARGO_PUBLISHER_ADDRESS = '<your 0x-prefixed 40-hex-digit public address>'
.\build\diagnostics-venv\Scripts\python.exe -u final_project/review_server.py
```

Use Python with dependencies installed, or README's `.venv`. `ARGO_PUBLISHER_ADDRESS` is public and must never contain a private key. Unset values use the original trusted configuration's default account. It does not change network, genesis, contract or historical Proof paths.

Check the expected account in Prepare Anchoring Command. Generated commands include the absolute project path and workbench Python interpreter, handling Windows spaces, Chinese characters and apostrophes. They can run from another directory, restoring the original directory/environment and clearing temporary digest approval afterwards. Signing still requires explicit terminal execution.

The actual signer must match the expected public address or execution stops before a transaction. Existing Proof/pending journals are not overwritten. Duplicate digests are rejected per publisher; different publishers may register separately. Each delivery still has one external Proof within a project copy; do not switch accounts to rewrite existing Proofs. Use new delivery versions for new research.

## Reviewer

The workbench provides Expected Trusted Publisher (Public Address). Enter an address confirmed through an independent trusted channel **before** selecting the complete ZIP. Blank uses the original default; it is not populated from Proof and does not inherit researcher `ARGO_PUBLISHER_ADDRESS`.

Select ZIP or legacy directory + Proof, then start independent review. Checks retain trusted network identity, manifest, chain record, successful receipt, event, transaction sender/target/calldata and expected publisher, plus existing replay. A wrong address rejects review; editing it clears the current display and requires a new review. New records save the independently supplied address without altering old records.

Read-only CLI review also supports `run_receiver.py audit --directory ... --proof ... --expected-publisher <public-address>`. Direct TS verification uses `RUN_EXPECTED_PUBLISHER`, separate from signing configuration. Audit subprocesses receive only the expected public address, not `PRIVATE_KEY` or registration approval.

## Actual fees

Successful registrations record `gas_used`, `effective_gas_price_wei`, `fee_wei` and `fee_native` in the terminal and new Proof. Actual cost is successful-receipt `gasUsed × gasPrice`, paid by the signer rather than a fixed quote or estimate.

The reviewer rereads the successful receipt to calculate/display fees, ignoring self-reported Proof fees. Older Proofs without fee fields remain valid without rewriting. Saved Proof fees on the page are labelled receipt information not checked live. Chainlab amounts are native test currency; read-only review sends no transaction and incurs no registration gas fee.

## Tests and protection

- All 126 Python tests passed, as did Hardhat compilation, typechecking and 26 simulated-chain tests.
- Two simulated signers registered independently. Wrong signers/trusted publishers, forged publishers, substituted transactions and duplicates were rejected. Gas fees matched receipts and wallet debits; altered Proof fee fields did not change review calculations.
- Existing complete-ZIP and directory-plus-Proof tests remain. Windows commands were exercised with fake `bunx` in temporary paths containing spaces, Chinese characters and apostrophes, without actual signing.
- The original complete Williams14 package and historical Record #1 Proof passed actual read-only review: 172 fills and 1,765 daily NAV values. Historical receipt fees were read without modifying Proof.
- Manual acceptance confirmed: default address gives three PASS results; wrong publisher FAIL; clearing restores three PASS; gas fee displays correctly. A second real researcher wallet has not been manually accepted; no new transaction was sent.
- New test/audit/protection logs are ignored under `build/step8c/`. Historical materials, Manifest, ZIP, Proof and audits remain unchanged. No real transactions, backtest reruns, contract changes, deployment or push occurred.

For manual acceptance, restart with default configuration, confirm the old Williams14 ZIP still passes and fees display, then confirm a different expected address is untrusted. Real registration with a new wallet requires the researcher to configure it and explicitly execute later; it is not performed here.
