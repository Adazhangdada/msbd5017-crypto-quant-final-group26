# Historical Williams14 Review Package

[Williams14-Record1.review-package.zip](Williams14-Record1.review-package.zip) is the original
accepted complete Review Package, published with the project owner's authorisation. It is about 31 MB
compressed and 94 MB expanded. No original file, manifest or Proof was rewritten.

## Contents and recorded identity

The outer ZIP contains exactly `Research-Delivery.zip` and `Blockchain-Proof.json`.
The inner delivery has 16 manifest-covered files: run/analysis records,
configuration, original market and trade artifacts, diagnostic/replay reports,
strategy source, WASM and the historical engine binary.

- Case: Williams14; 172 recorded fills and 1,765 daily portfolio NAV points.
- Historical recovery registration: Record #1, block 48, chain ID 31337.
- Trusted profile: `recovery-20261203`.
- Expected publisher: `0x715790F90491A4F8b843C52AC182E1D6bEa43a88`;
  confirm the publisher/network independently, rather than trusting received Proof alone.
- Full ZIP SHA-256 and manifest digest are in [package.json](package.json).

## Review through the local workbench

Install Python/Node dependencies and compile contracts using the root README.
Start with `ARGO_CHAINLAB_PROFILE=recovery-20261203`, open the local Reviewer
Workspace and choose this complete ZIP. The workbench identifies the inner delivery
and Proof. Confirm the expected publisher, then choose file-only checking or Start
Independent Review. No private key, signing wallet or gas is needed for review.

For an offline files-only CLI check from the repository root:

```powershell
.\.venv\Scripts\python.exe -B -X utf8 reviewer_skill/audit_tool.py check --package examples/review-packages/Williams14-Record1.review-package.zip --scope files --network none --profile recovery-20261203
```

Expect exit code 0, `execution_status=completed`, `data.status=pass`, and zero
network requests/transactions. This checks actual files and record bindings; it
does not replay signals or query the chain. Unpacking creates a new isolated
receipt under ignored `build/`, leaving the public original unchanged.

Full independent review recomputes with the trusted local project tools; it does
not execute the supplied engine, WASM or strategy. Chain verification additionally
needs the configured RPC and historical contract/record to remain available.
Optional market checks make separate read-only requests. An unavailable/reset
network is not evidence of file tampering, and historical PASS is not a fresh query.

## Publication and limits

The original records retain historical Windows paths and execution metadata.
They are descriptive provenance, not portable paths to follow or instructions to
execute. Byte preservation is required to match the registered manifest. Scanning
found no key/credential matches, but this is not a binary security audit; do not run
the supplied binaries merely to inspect the package.

This example enables complete Williams14 delivery review. Other private run stores
and full historical AI audit-report inputs are not automatically included. The AI
benchmark archive still distinguishes original offline scoring from its separately
labelled public-input replication. File/chain agreement does not authenticate the
original build, prove strategy validity or establish future profitability.
