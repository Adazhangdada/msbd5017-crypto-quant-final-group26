# Checking audit packages

This directory retains the original MA60 v1 package as a historical reference. New v2 packages for three candidate strategies are under `final_project/cases/`, rebuilt from the root using `python final_project/build_cases.py`. They add indicator configuration and source fingerprints, changing full-package hashes. Three confirmed v2 packages were registered on chainlab as records 9, 10 and 11, with receipts under `../proofs/chainlab/`; see [testnet results](../docs/chainlab-results.md). Receipts are not interchangeable between historical v1 and v2 packages.

`audit_package.json` stores the MA60 backtest parameters, data/code fingerprints, 168 fills and 1765 daily account values. `audit_manifest.json` stores its SHA-256 and two Merkle roots. Merkle trees combine record fingerprints hierarchically to check consistency.

Current package SHA-256:

```text
4c676f12fa0afe37342c7dd7d67d8b9724f8042b52db79b8e0a1c4756e07ea19
```

## Local checks

Run from the repository root:

```powershell
python audit/verify_local.py
```

The script compares package and local manifest hashes, then changes one quantity in memory to demonstrate a hash change. Original files remain unchanged. This establishes agreement with the local manifest only; replacing both package and manifest defeats this local comparison without an external reference.

## Remaining work

`build_audit_package.py` is the original generator and still uses the author's absolute local paths; it cannot yet reproduce the package directly on a new machine. PR 2 covers portable generation, input checks, Merkle recomputation and ledger reconciliation. Original reference code is at `../final_project/input/reference_v2.py`; changes alter its hash and require recording relationships between old and new packages.

Hardhat, contracts and network configuration are integrated. `../scripts/anchor-audit.ts` and `verify-audit.ts` are local-chain entry points; chainlab uses `anchor-chainlab.ts` and `verify-chainlab.ts`. To review the three registered v2 packages, select the corresponding `AUDIT_CASE` and run `bun run chainlab:verify`; no account unlock or new transaction is required.

All three v2 packages completed: submit file hash -> retain transaction receipt -> read hash from chain -> original passes -> modified copy fails -> original passes again. No corresponding real on-chain receipt is retained here for historical v1; v2 records cannot substitute for it or establish v1 registration. Operators configure accounts locally and need not share private keys with teammates.

Blockchain provides an external submission record; program correctness still requires testing/reconciliation, and strategy validity still requires research.
