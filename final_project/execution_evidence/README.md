# Close-signal execution path: observed results

This minimal example was previously run in WSL: signal-day Open=100, High=110, Low=90, Close=108; submit a 1-unit market buy when Close>105; next-bar Open=108.1.

- `upstream_result.log`: the original behaviour immediately produced 1 fill on 2024-01-01 at 100.
- `modified_result.log`: with next-bar enabled, the signal day had 0 fills; execution occurred on 2024-01-02 at 108.1.

The test used a Go source overlay. Original mode read the relevant execution, configuration and test files for official commit 5000407 from local Git objects; modified mode used the local fixes. This tests one execution path, rather than rerunning the entire official and modified repositories.

Only the result logs and this note are included. Generated overlays containing absolute machine paths, upstream copies and temporary fixtures are not execution entry points. For engineering checks, use the baseline, patch and test instructions in `vendor/argo-fixes/README.md`.
