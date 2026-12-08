# Step 8A: complete Review Package

Stable pre-development checkpoint: `75504fa`. It contains accepted engineering code and public Proofs only, excluding research-diagnostic changes, run materials and personal configuration.

## Usage

Restart the local workbench from the root; stop the old server with Ctrl+C first, without stopping the chain node:

```powershell
$env:ARGO_CHAINLAB_PROFILE = 'recovery-20261203'
.\build\diagnostics-venv\Scripts\python.exe -u final_project/review_server.py
```

Existing local environment: `build/diagnostics-venv`. New installations should use README's configured `.venv`. Open `http://127.0.0.1:8765/`, Ctrl+F5 and check that the footer service version includes Step 8A.

1. Researcher -> Audit & Delivery -> select the existing Williams14 delivery dated 2026/12/03 23:27:39. No recreation, analysis or registration is needed.
2. Download the complete Review Package ZIP and give that single file to the reviewer.
3. Reviewer -> Choose Complete Review Package ZIP. Select the downloaded `.review-package.zip`; extraction and Record #1 Proof identification are automatic. No manual SHA-256 is required.
4. Start Independent Review, inspect file/blockchain/replay results and download the complete audit JSON.

Complete-package download requires matching local bindings and an existing Proof. Unregistered materials still support original Delivery ZIP and directory review. Original ZIP, separate Proof downloads and directory-plus-Proof entry points remain available.

## Contents and boundaries

The complete package is an outer transport ZIP containing `Research-Delivery.zip` and `Blockchain-Proof.json`, both byte-preserved. Proof is not inserted into the original Delivery ZIP and the frozen manifest is unchanged. The outer package creates no registration version, signature or transaction.

Reception accepts this specific format rather than arbitrary nested archives. A new isolated `build/review-package-receipts/received-<UUID>/` directory is checked entry by entry. Packaged source, WASM and engines are never executed. Original materials and historical audits are not overwritten.

Limits: complete package at most 256 MiB; both layers combined at most 512 entries and 512 MiB expanded data, with time and actual-byte limits. Reject traversal, absolute/Windows-special paths, case/Unicode collisions, file-directory conflicts, links/special files, encryption, unsupported compression and CRC corruption. Failure cleans only the new receiving directory.

Materials must follow the existing Manifest and Proof must bind to the delivery and the tool's trusted network configuration. Automatic identification is local checking, not a completed chain query. Starting review reuses independent receiver replay and read-only chain queries. Existing source/build identity limits remain.

## Validation record (2026-12-04)

- Baseline Python 109 and Hardhat 24 tests passed; 30 later targeted tests passed for safe ZIP handling, workbench boundaries and network configuration.
- Both actual Williams14 complete-package and legacy-directory paths completed review: 172 fills, 1,765 daily NAV values, Record #1 read-only query passed, stable inputs and no errors.
- New-entry audit: `audit-f860e8153b684f94844cd0de7290f451`; legacy-entry audit: `audit-e9446d6bb21545239c1267990fac9f5d`. Both are new records, leaving prior acceptance unchanged.
- Chrome automation verified real downloads, extraction, audit buttons and backend. The OS file chooser was replaced with an authorised test-file token; native selection required manual acceptance using the steps above.
- The user subsequently confirmed manual Step 8A acceptance: complete-package download, direct ZIP selection, automatic Proof identification and independent review.
- Inner original ZIP/Proof bytes match. SHA-256 for all 246 protected historical evidence/research files remained unchanged, including MA60 Record #0 and Williams14 Record #1.
- Local logs, screenshots, new audits and protection hashes are ignored under `build/step8a/`. No deployment, push, transaction or Argo rerun occurred.

Targeted tests: use configured Python to run `python -m unittest discover -s final_project -p test_review_package.py -v`; workbench regressions are in `test_workbench.py`, trusted-profile regressions in `test_chainlab_profile.py`.
