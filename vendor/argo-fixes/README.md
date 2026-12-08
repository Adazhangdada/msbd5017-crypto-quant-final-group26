# Modified Argo: source handover

This is the difference between local Go source and the official baseline, rather than a complete engine or published fix branch.

- Official baseline: `5000407e138e3d38bfa98f3318e02dd4fdbcaa17`.
- `argo-fixes.patch`: changes to 12 files, including new targeted tests.
- `changed-source.zip`: snapshots of the same modified source files.
- `manifest.json`: baseline, file paths and per-file SHA-256.

Source location: `D:/argo_work/argo-trading`. The `23f1418` mentioned in older notes is not a sufficient retrieval reference; local HEAD inspected here remains the official baseline above, with additional working-file changes.

## Obtain the complete project

Clone the official project separately, pin the baseline and apply this patch. Adjust paths for your machine:

```bash
git clone https://github.com/rxtech-lab/argo-trading.git argo-group27
cd argo-group27
git switch -c group27-fixes 5000407e138e3d38bfa98f3318e02dd4fdbcaa17
git apply --check /path/to/argo-fixes.patch
git apply /path/to/argo-fixes.patch
```

Patch applicability passed on isolated baseline files. **This does not establish a successful fresh-machine build or repeat full-test validation.** Prepare generated dependencies, toolchain and WASM fixtures using the official development workflow. Run targeted package tests, followed by full checks:

```bash
go test ./internal/backtest/engine/engine_v1 ./internal/indicator ./internal/utils
make -C e2e/backtest/wasm build
go test ./...
```

Install the required Go toolchain and generated dependencies. If mocks/SDK are absent, follow official setup and make generate instructions first. Record commands, exit codes, platform, source state and logs; a historical commit ID alone is not build evidence.

The patch also includes related MA, WASM API and test-call differences. The 12 files are not 12 independent bugs. Engineering review should confirm retained changes before publishing a retrievable branch and running tests.

## Relationship between the three projects

1. `argo-group27`: Go engine and fixes that actually generate trades.
2. This collaboration repository: strategy snapshots, saved prices/ledgers, Python replay, diagnostics and audit packages.
3. The teammate's Hardhat project: contracts, deployment, blockchain registration and verification.

Running Python scripts here does not rerun the Go engine. The final workflow should connect these three entry points and be reviewed by a teammate in a fresh environment.
