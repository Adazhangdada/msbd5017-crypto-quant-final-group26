# Argo Research & Audit

MSBD5017 · Group 26. An Argo-based cryptocurrency strategy research and review workbench.

## Start here

| Topic | Documentation |
|---|---|
| Project capabilities and reuse of Argo | [Capability inventory](docs/project-capabilities.md) |
| Research methods, three primary cases and four extended strategies | [Research guide](final_project/README.md) |
| IC and signal-group results | [IC research](final_project/diagnostics/signal_ic/README.md) |
| Competitor execution code and evidence | [Competitor studies](competitors/README.md) |
| Testing and preparing review materials | [Testing guide](docs/TESTING.md) |
| Backtest engine fixes | [Argo patch package](vendor/argo-fixes/README.md) |
| Review tools and AI | [Reviewer Skill](reviewer_skill/README.md) |

The public website provides displays and demonstrations; complete delivery review runs in the local workbench. Fixed research data is included in the repository. Users configure their own private delivery packages, wallets and model keys.

## Prerequisites

Windows, Python 3.11, Node.js 24, Bun and Git. Run all commands from the repository root. Initial dependency installation requires internet access.

## Install and compile

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-workbench.txt
bun install --frozen-lockfile
bun run build
```

`bun run build` compiles the existing contracts locally; it does not deploy them or send transactions.

## Research reproduction

After installation, run these commands with the same virtual environment:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-research.txt
.\.venv\Scripts\python.exe final_project/independent_replay.py
.\.venv\Scripts\python.exe final_project/parameter_sensitivity.py
.\.venv\Scripts\python.exe final_project/report_extended_cases.py --runs final_project/input/saved_runs --prices final_project/input/btc_eth_daily.parquet --output build/extended-cases.json
.\.venv\Scripts\python.exe final_project/qiyuan_signal_ic.py --output build/signal-ic-new
```

`build/` contains new output from each run. Existing audit packages, source manifests and formal Proof files retain their original bytes.

## Deploy and start

### Local workbench

```powershell
$env:ARGO_CHAINLAB_PROFILE = 'recovery-20261203'
.\.venv\Scripts\python.exe -u final_project/review_server.py
```

Open <http://127.0.0.1:8765/>. Keep the terminal running; Ctrl+C stops it. The researcher imports and analyses an existing Argo result and creates a delivery. The reviewer selects the complete Review Package ZIP, confirms the expected publisher and starts independent review. Legacy directory plus Proof inputs remain supported.

A complete historical [Williams14 Review Package](examples/review-packages/README.md) is included for receiver review. Private run history and other full deliveries remain excluded. Read-only verification uses existing registration and requires no signing key or contract redeployment. Real chain checks depend on the configured network remaining available.

### Public portal

An authorised builder needs the frozen source materials described in [the portal instructions](web/argo-research-audit/README.md). They are not included in a public clone. After installing dependencies and compiling:

```powershell
.\.venv\Scripts\python.exe -X utf8 web/argo-research-audit/build_site.py --mode public
.\.venv\Scripts\python.exe -m http.server 8879 --bind 127.0.0.1 --directory web/argo-research-audit/dist/public
```

Preview <http://127.0.0.1:8879/research-review.html>. To update the existing Cloudflare static site, upload `build/site-recovery-20261203/argo-research-audit-public.zip`, or deploy the contents of `dist/public` with `index.html` at the root. Preserve the generated CSP and publish only the filtered public export, never `dist/preview` or private materials. This exports saved results without rerunning research or sending transactions.

### AI Reviewer

```powershell
Copy-Item reviewer_skill/resources.example.json reviewer_skill/resources.local.json
# Edit the copied registry to use your own authorised report and delivery paths.
.\.venv\Scripts\python.exe -B -X utf8 reviewer_skill/reviewer_cli.py
```

Copy the example only once. Set `REVIEWER_API_KEY` or `DEEPSEEK_API_KEY` in the environment before starting; keep credentials out of source files. The default model is DeepSeek Flash. Each question starts a new session and uses English by default. API requests may incur charges. See [CLI configuration](reviewer_skill/README.md) or [the distributable Skill](argo-reviewer/README.md) for other Agent hosts.

## What a public clone can reproduce

| Activity | Additional materials or credentials |
|---|---|
| Main Python/Reviewer tests, TypeScript checking and simulated-chain tests | Installed dependencies; private-fixture cases explicitly skip |
| Three-case replay, seven-ledger checks, MA sensitivity and IC research | Included fixed inputs; install `requirements-research.txt` |
| Original AI experiment scoring: 20 tasks / 60 saved sessions | Included public archive; no API key or private fixtures |
| New public AI replication | Included selected-field reports and labelled synthetic E17 fixture; own API key only for paid run |
| Complete historical Williams14 delivery review | Included [Review Package and instructions](examples/review-packages/README.md); dependencies installed; chain checks additionally need reachable RPC |
| Other historical deliveries or exact full-input AI recreation | Separately authorised original materials; the included delivery does not replace original AI report inputs |
| Public portal export/browser tests | Authorised frozen website materials; browser setup where required |

### Recompute the original AI scores offline

```powershell
.\.venv\Scripts\python.exe -B -X utf8 reviewer_skill/benchmark/reproduce.py verify --output build/ai-archive-check
```

Use a new output directory. This rescoring checks the unchanged frozen scorer against
60 saved event streams and reproduces the original aggregates without API calls.
[Public benchmark instructions](reviewer_skill/benchmark/README.md) also explain
`prepare` (local tool checks, no API) and an explicitly opted-in paid `run`.
Public logs redact machine paths. A new replication uses disclosed report derivatives
and a synthetic E17 delivery; it is distinct from the original private full-input run,
and identical new model answers are not guaranteed.

## Run tests

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s final_project -p 'test_*.py' -v
.\.venv\Scripts\python.exe -m unittest discover -s reviewer_skill -p 'test_*.py' -v
bun run typecheck
bun run test
```

The Python suites use isolated fixtures and mocked model calls; contract tests use a local simulated chain. They do not rerun the formal AI experiment or send Chainlab transactions. Tests needing missing private fixtures may skip: report skips separately from passes. Success requires exit code zero and no failed assertions. [Test prerequisites and historical results](docs/TESTING.md) describe fixture requirements.

With the authorised public export built, run the mocked browser-verifier checks:

```powershell
node web/argo-research-audit/test_step7_verify.mjs
```

For optional review-page UI checks, keep the static preview server running in another terminal and install Chrome at the location expected by the script:

```powershell
$env:SITE_PREVIEW_URL = 'http://127.0.0.1:8879'
node web/argo-research-audit/test_reviewer_demo_browser.mjs
```

The UI script checks tabs, saved diagnostic charts and report download through static requests. See the portal instructions before running other historical browser suites, which can query RPC read-only. Full AI experiment reproduction requires separately authorised fixtures; see [reproduction prerequisites](reviewer_skill/REPRODUCIBILITY.md).
