# Everyday use and formal experiment reproduction

## Everyday use: no developer-private data required

Copy `resources.example.json` to `resources.local.json` and replace example paths with your
own authorised reports/delivery directories, or select your registry with `--resources`.
Relative paths resolve against the launch working directory; inputs must follow existing
report JSON or delivery formats. Examples do not create reports, download data or grant file permissions.

`resources.local.json` is Git-ignored. Do not put personal paths, keys or research text in example files.
Local tools need no model key; the interactive Agent needs the user's own model-service environment variables.

## Public archive: original scoring and new replications

The repository now includes the [public benchmark package](benchmark/README.md).
To recompute all 60 historical scores and original summary metrics without an API key:

```powershell
.\.venv\Scripts\python.exe -B -X utf8 reviewer_skill/benchmark/reproduce.py verify --output build/ai-archive-check
```

The archive contains original questions/references, model answers, scores, usage,
timing and path-redacted event streams, plus unchanged frozen execution/scoring source.
Published hashes and original hashes distinguish derivatives from complete originals.
No private full delivery, original source paths or model credentials are distributed.

`prepare` additionally validates all original initial evidence and active tool outputs
using selected-field report derivatives and a synthetic E17 files-only delivery.
A new task copy explicitly labels E17 synthetic before its new freeze. Original archived
tasks and scores remain unchanged. `run --allow-api` then permits a new, budget-limited
paid experiment with the same questions, answers, Skill, tools and scoring rules.
This is a public-input replication, not byte-identical historical input reproduction;
new model answers, timing and cost can differ. See the package README for exact commands.

## Legacy full-input rerun: authorised original fixtures required

`evaluate.py` retains the frozen formal implementation; it is not a generic arbitrary-dataset evaluator.
A clean clone excludes private `build/` inputs. The legacy evaluator below needs the original full inputs; use the public package above for offline score reproduction or a disclosed public-input replication.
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
