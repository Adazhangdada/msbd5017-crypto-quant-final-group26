# Everyday use and formal experiment reproduction

## Everyday use: no developer-private data required

Copy `resources.example.json` to `resources.local.json` and replace example paths with your
own authorised reports/delivery directories, or select your registry with `--resources`.
Relative paths resolve against the launch working directory; inputs must follow existing
report JSON or delivery formats. Examples do not create reports, download data or grant file permissions.

`resources.local.json` is Git-ignored. Do not put personal paths, keys or research text in example files.
Local tools need no model key; the interactive Agent needs the user's own model-service environment variables.

## Original 20-task/60-session experiment: authorised fixtures required

`evaluate.py` retains the frozen formal implementation; it is not a generic arbitrary-dataset evaluator.
A clean clone excludes `build/` and **cannot directly reproduce the full original experiment**.
In addition to code and Python dependencies, prepare/run require these original local inputs at their original locations:

| Material | Purpose |
|---|---|
| `build/market-data-extension/directory-audit.json` | Accepted Williams14 historical report |
| `build/reviewer-skill-phase2/audits/audit-aae374d7fcfa421f942b3835cb3c488c/record.json` | Existing offline report and basis for synthetic abnormal-test reports |
| `build/run-deliveries/delivery-f6c179681c52453ab723feb226fb24d7/` | Original research delivery directory for local integrity checks |
| `build/reviewer-skill-phase3-166c197a37d8/protected-before.json` | Original protection manifest read by run; referenced originals/versions also affect protection checks |

These materials and original logs are not authorised for publication by default. Obtain them
through an authorised channel from the project owner and verify versions and frozen hashes first.
Do not fabricate replacements, overwrite originals with new backtests or upload the entire build directory. Without these inputs, inspect authorised results only; do not claim full reproduction.

Formal execution also requires matching workbench dependencies, `REVIEWER_MODEL`, an HTTPS
`REVIEWER_API_BASE_URL` and the user's own environment key (`REVIEWER_API_KEY` or
`DEEPSEEK_API_KEY`), and incurs model API costs. Model aliases, service behaviour and caches can change;
identical temperature does not guarantee identical text. Preserve original code, Skill, tasks, references and scoring snapshots.

With all materials available and explicit intent to pay for a rerun, use a **new** output directory from the repository root:

```powershell
python -B reviewer_skill/evaluate.py prepare --output build/my-new-reviewer-evaluation
python -B reviewer_skill/evaluate.py run --output build/my-new-reviewer-evaluation
python -B reviewer_skill/report_results.py build/my-new-reviewer-evaluation
python -B reviewer_skill/diagnose_citations.py build/my-new-reviewer-evaluation
```

New prepare paths and frozen records belong to a new run, rather than a byte-for-byte copy of the original.
`diagnose_citations.py` is separately labelled post-hoc analysis and must not overwrite primary scoring.
Existing offline CLI-log regression scripts also require the corresponding authorised interactive logs; they are not fixture-free generic CI tests.

English: Normal use requires only your authorised report/package and resource
registry. Exact reproduction of the original benchmark additionally requires the
private Williams14 fixtures and protection baseline listed above, their approved
versions, dependencies, and your own model credentials. Source code alone is not
a complete reproducibility dataset. Do not substitute fabricated fixtures or claim
reproduction when inputs are missing. Use a new output directory and retain both
frozen primary results and separately labelled post-hoc analysis.
