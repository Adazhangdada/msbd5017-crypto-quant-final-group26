# Reviewer Skill Extension

A restricted Agent extension for quantitative research review. It retains existing audit algorithms and calls tools using authorised resource aliases. It is neither a trading system nor a web-chat product.

## Choose an entry point

| Entry point | Purpose | Start command |
|---|---|---|
| Human review workbench | Browse materials and audit records using the existing interface | `python -u final_project/review_server.py` |
| Independent Reviewer Agent | Ask natural-language questions in English or Chinese; inspect answers and actual tool events in the terminal | `python -B -X utf8 reviewer_skill/reviewer_cli.py` |
| Underlying Harness / CLI | Script integration, machine-readable JSON and Function Calling | See below |

Run these commands from the project root. Open <http://127.0.0.1:8765/> for the workbench using Python with workbench dependencies installed; keep the server terminal running and stop with Ctrl+C. Avoid port conflicts. The existing researcher/reviewer pages remain unchanged and have no added chat window.

## Quick Agent startup

```powershell
# First download; existing users can enter their own checkout
git clone https://github.com/caraheqy-hub/msbd5017-crypto-quant.git
cd msbd5017-crypto-quant
# Initial configuration: copy then edit paths; do not overwrite an existing personal registry
Copy-Item reviewer_skill/resources.example.json reviewer_skill/resources.local.json
# Edit report and delivery paths in resources.local.json with a text editor, then start:
python -B -X utf8 reviewer_skill/reviewer_cli.py
```

The resource example defines structure only and contains no research data. Replace paths with your authorised files and remove unused entries; never add API keys. `resources.local.json` is Git-ignored. The program does not automatically copy the example or load developer experiment registries.

The program reads `REVIEWER_API_KEY` from the process environment, falling back to `DEEPSEEK_API_KEY`. Defaults are Base URL `https://api.deepseek.com` and Model `deepseek-flash`. Keys are not read from files or accepted as command-line values. Existing environment variables need not be entered again.

If this terminal has no key, use hidden input to set a temporary environment variable without putting the actual key in command history:

```powershell
$reviewerSecret = Read-Host 'DeepSeek API Key' -AsSecureString
$env:DEEPSEEK_API_KEY = [System.Net.NetworkCredential]::new('', $reviewerSecret).Password
```

If both keys are set, choose explicitly with `--key-env DEEPSEEK_API_KEY`. Existing environment variables control model configuration:

```powershell
$env:REVIEWER_API_BASE_URL = 'https://api.deepseek.com'
$env:REVIEWER_MODEL = 'deepseek-flash'
python -B -X utf8 reviewer_skill/reviewer_cli.py --key-env DEEPSEEK_API_KEY
```

Other OpenAI-compatible services can supply their own HTTPS Base URL, Model and key environment variable. Function Calling compatibility depends on the service. Real acceptance testing covered DeepSeek Flash only; there is no automatic provider switching or retry.

The interactive wrapper itself uses only Python's standard library. File checks reuse existing workbench dependencies; use the existing environment without installing an Agent framework.

## Example questions

After startup, enter a single-line question and press Enter:

```text
Read my_report and report cumulative return, maximum drawdown and fill count, citing original evidence.
Check local file integrity for my_delivery with scope files and explain the capability limits.
Inspect my_report and report observed_fills with its source JSON pointer.
Check my_delivery with scope files. Explain whether this establishes provenance.
```

Responses default to English. Each question starts an independent session and **does not inherit previous context**, so specify resource aliases and requirements every time. Explicit requests for another language are passed to the model; arbitrary configured models may not follow them reliably. Presentation prompts do not modify the frozen Skill.

Enter `/quit`, `quit`, `exit` or the supported Chinese exit alias to stop. Empty input sends no request. Ctrl+C/EOF exits while preserving existing logs; already-sent API requests may still be billed.

The terminal displays:

- Actual tool requests, resource aliases, scope, CLI exit codes and completion/denial states. It never reports CLI execution when none occurred.
- Model summaries, structured conclusions, evidence pointers/values and relevant limits, rather than dumping full JSON.
- Per-question input/output/cached tokens, duration and tool-request counts. Cached tokens are a subset of input and must not be added again; unavailable usage is unknown.
- The new session log path, defaulting to `build/reviewer-interactive/<UUID>/events.jsonl`, separate from formal experiments.

Answers are model interpretations rather than independent certifications. The terminal separately checks original fact/status pointers and actual tool-summary paths; source/path/value mismatches still warn. Valid summary citations are not original-record pointers or authenticity proofs. Frozen Harness validation results remain unchanged in logs.

Valid JSON and complete JSON code fences render normally. If a complete JSON object is followed only by the observed DSML closing-marker sequence, the interactive layer explicitly reports recognised trailing markers before rendering; raw answers remain unchanged. Other trailing text, invalid or truncated JSON still warn, displaying only fully received top-level fields and raw text without inventing missing evidence/conclusions or retrying automatically. Nested fields use compact paths; full detail remains in logs.

Interactive limits are 3 model requests and 4 tool requests per question, with 2400 output tokens per request. Thinking is disabled only for official DeepSeek Flash in interactive mode to avoid competing with visible output; other models do not receive this setting. Formal experiments and the underlying Harness retain the 1200 limit. Each question incurs its own cost; no batch/background calls were added. Model HTTP/tool timeouts remain unchanged.

The terminal separates model/API and tool durations. Model/API time includes service processing and network waiting, which logs cannot further separate. Sessions remain independent.

## Resources and permissions

The default registry is the operator's `reviewer_skill/resources.local.json`; copy/edit [resources.example.json](resources.example.json). Relative paths resolve from the launch working directory.

The original experiment separately used private local `build/reviewer-extension-formal-20261207/registry.json`, which is not distributed or used by default. These historical aliases are not required in personal registries:

| Alias | Type and purpose |
|---|---|
| `historical` | Existing Williams14 historical report |
| `offline` | Existing offline audit report |
| `delivery` | Existing local research delivery directory |
| `unavailable`, `failed`, `contradiction`, `bad_coverage` | Explicitly labelled synthetic abnormal-test reports |
| `missing_report`, `missing_package` | Missing-material error-path tests |

Missing registries/materials do not trigger downloads, report generation or permission expansion. Operators may prepare another registry and select it explicitly:

```powershell
python -B -X utf8 reviewer_skill/reviewer_cli.py `
  --resources build/my-authorised-resources.json `
  --output-root build/my-reviewer-sessions
```

Registry format:

```json
{
  "reports": {
    "my_report": {"path": "./my-research/record.json"}
  },
  "packages": {
    "my_delivery": {"kind": "directory", "path": "./my-research/delivery"}
  }
}
```

Absolute paths are recommended; relative paths resolve from the launch working directory. Operators must authorise resources in advance. Natural-language questions cannot register files, change permissions or supply arbitrary shell commands. The existing dispatcher also accepts `kind: zip` using existing safe extraction. Interactive acceptance covered report reading without adding ZIP handling.

| Tool | Current execution boundary |
|---|---|
| `inspect_report(report_id)` | Reads a registered report; returns selected facts and original JSON pointers; no new audit |
| `check_package(package_id, scope)` | Only `files` executes, checking current local file/manifest consistency |
| `audit_package(package_id, scope)` | Permission entry integrated, currently always returns `REPLAY_NOT_AUTHORIZED`; actual Agent audit execution unvalidated |

Network scopes return `NETWORK_NOT_AUTHORIZED`; Chainlab/Binance access is not enabled automatically. There are no arbitrary-file, shell, transaction, background-retry or replay tools. `inspect` and `check` have real model-driven execution validation; `audit` has only denial-path validation, rather than a validated full audit.

API keys are used only by the HTTPS client and are not inherited by audit CLI subprocesses. Models receive selected necessary numbers, statuses and pointers, not full packages, source paths or private keys. Questions also go to the model service; do not paste sensitive material. Full local logs contain tool output and local paths and belong under ignored `build/`, rather than direct publication.

## Status interpretation

- `completed` / exit 0 means the operation completed, not that research passed.
- `consistent` means no supported internal contradiction was found, rather than authenticated origin.
- `not_run` / `NOT RUN` means not executed, neither PASS nor an observed failure.
- `blocked`, network unavailability and execution errors do not establish false research.
- Historical PASS/MATCH is not current verification. After reading a report, freshness remains `NOT CHECKED` and authenticity `NOT ESTABLISHED`.
- File integrity PASS does not authenticate origin or establish strategy validity, future returns or live trading performance.
- Zero network requests in a tool response describes that local call, not historical audit or model API traffic.

## Underlying programmatic entry points

The original machine-readable Harness is retained without changing experiment scripts:

```powershell
python -B -X utf8 reviewer_skill/agent_harness.py --condition C `
  --key-env DEEPSEEK_API_KEY `
  --resources reviewer_skill/resources.local.json `
  --skill reviewer_skill/SKILL.md `
  --prompt 'Inspect my_report and cite the observed_fills source pointer.'
```

The underlying Harness requires `REVIEWER_API_BASE_URL` and `REVIEWER_MODEL`; the interactive wrapper additionally supplies DeepSeek defaults. A has no tools/Skill, B has tools without Skill, and C has tools plus Skill; omit `--skill` for A/B. The underlying terminal prints run metadata, with full answers in JSONL; everyday users should use the interactive entry point.

The existing deterministic CLI also remains unchanged, for example:

```powershell
python -I -B -X utf8 reviewer_skill/audit_tool.py inspect `
  --report ./my-research/record.json
```

The direct CLI exposes broader capabilities than the interactive Agent. Do not use direct audit execution to bypass interactive-tool permissions.

## Third-party Agent integration: options and limits

`SKILL.md` can be loaded as explicit domain guidance; it does not install tools, grant permissions or create a sandbox. A third-party host could provide a trusted Function Calling adapter preserving schemas, resource allowlists, argument validation, status semantics and logs, then load the Skill. Copying Skill text into an Agent with general shell access does not establish the same security boundary.

Only the custom Harness and DeepSeek calls are validated. Third-party adapters, native Codex Skill installation, MCP Server and web-chat interfaces have not been developed or validated. Host protocols, permissions and session isolation require separate checks; no such adapters were implemented here.

## Formal experiment and reproduction

The [public benchmark archive](benchmark/README.md) now provides all 20 tasks, 60 saved session event streams, unchanged frozen scoring/execution source and offline score reproduction. It also supports new, explicitly authorised paid replications using disclosed selected-field report inputs and a synthetic E17 delivery. Original full-input reproduction remains a separate private-material route below.

Formal outputs are under `build/reviewer-extension-formal-20261207/`: 20 tasks, 60 independent sessions and 79 API responses. A/B/C overall strict success rates were 45%/80%/95%; interpretation tasks 75%/66.7%/91.7%; active tasks 0%/100%/100%. C added approximately 104% input tokens and 18% mean latency relative to B. These results do not establish a general improvement in auditing ability.

Original-pointer scoring excludes valid tool-summary citations, so the original `unsupported_structured_claims` column is not a count of factual hallucinations. Original scores, separately labelled post-hoc diagnostics and review of all 60 answers are retained. Final reports are under `build/reviewer-extension-closeout-posthoc-20261207/`. Interactive improvements did not rerun or overwrite experiments.

Full reproduction requires authorised Williams14 reports, delivery directories and the original protection manifest, none included in a Git clone. See [REPRODUCIBILITY.md](REPRODUCIBILITY.md). Do not run prepare/run or claim full reproduction without those inputs. Everyday use of personal reports does not require original experimental fixtures.

The following commands are references for a future explicitly authorised experiment with all materials present; **do not run them for everyday use**:

```powershell
python -B reviewer_skill/evaluate.py prepare --output build/my-new-reviewer-evaluation
python -B reviewer_skill/evaluate.py run --output build/my-new-reviewer-evaluation
python -B reviewer_skill/report_results.py build/my-new-reviewer-evaluation
python -B reviewer_skill/diagnose_citations.py build/my-new-reviewer-evaluation
```

Reproduce from the root using a new output directory and explicit model configuration; keys come only from the environment. Model aliases, caching and service behaviour can change, so identical text is not guaranteed. Frozen source, tasks, references, logs and hashes remain in original experiment directories. `build/` is private local output, not evidence of a commit or off-site backup.

## Interactive display language

The interactive CLI uses English labels, status messages and warnings. Model summaries and limitations default to English, including for Chinese questions; an explicit request can select another response language. Quoted evidence values and original logs are preserved. Frozen experiments and their language settings are unchanged.
