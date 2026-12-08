# Additional Windows cleanup fixes

This package contains five additional file fixes; it does not replace Qiyuan's parent 12-file patch, ZIP or manifest.

## Application order

In a separate complete official checkout, pin `5000407e138e3d38bfa98f3318e02dd4fdbcaa17` and run the following in order, replacing paths with your main project path:

```powershell
git apply --check /path/to/vendor/argo-fixes/argo-fixes.patch
git apply /path/to/vendor/argo-fixes/argo-fixes.patch
git apply --check /path/to/vendor/argo-fixes/windows-cleanup-20261130/windows-cleanup.patch
git apply /path/to/vendor/argo-fixes/windows-cleanup-20261130/windows-cleanup.patch
```

`manifest.json` records the baseline, patch digest and baseline/current byte digests for five files. Patches are generated with Git diff; checkout CRLF/LF can change resulting byte digests. Preserve this distinction when comparing manifests rather than asserting byte identity.

Baseline files were extracted into a separate Git directory, then both patches were checked and applied in sequence. All 17 files matched local Argo after LF normalisation. See `docs/evidence/step0-20261202/patch-validation.json`. This is not a fresh full build or Go test run.

The five files address: leaving temporary working directories before generate-test cleanup; releasing/replacing logger file handles, restoring the console logger and regression tests; closing logs at live Run completion and corresponding tests.

Historical full Go tests passed, but the three-case reruns used an executable predating cleanup fixes. Its binary digest cannot represent a build of the final source. See the evidence directory for details.
