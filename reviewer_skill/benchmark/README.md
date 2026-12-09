# Public AI Reviewer benchmark

This package makes the original 20-task, 60-session experiment inspectable and its
frozen scoring reproducible without an API key. A separate, explicitly authorised
command can start a **new paid replication** using public inputs. These are different operations.

## 1. Reproduce the original scores offline

From the repository root, using a new output directory:

```powershell
.\.venv\Scripts\python.exe -B -X utf8 reviewer_skill/benchmark/reproduce.py verify --output build/ai-archive-check
```

This needs Python 3.11 and its standard library only. It verifies archive hashes,
checks frozen source/task hashes, rescoring all 60 answers with the unchanged
original scorer. It also reconciles model responses, tool events, token/cache
counts, timing, and the original aggregate results. It calls no model, audit
network, backtest, or blockchain transaction. Results are written to the new output
directory; the archive is never overwritten. `verification.json` should report
`status: pass`, 60 matching scores, 79 model responses, 19 tool requests and 15 CLI executions.

The archive's original overall success rates are A=45%, B=80%, C=95%. These are
typed-field/task scores, not an independently adjudicated factual-accuracy rate for
every natural-language statement. Post-hoc analysis is separately labelled.

## 2. Validate the public tools and prepare a new replication

Install `requirements-workbench.txt` as described in the root README, then:

```powershell
.\.venv\Scripts\python.exe -B -X utf8 reviewer_skill/benchmark/reproduce.py prepare --output build/ai-public-replication
```

No API key or model request is needed for prepare. It creates an isolated runtime,
new resource registry, task copy, freeze and protection manifest. Existing audit
algorithms, original Skill, Harness and scorer are reused. It compares the 20
questions/answers/initial-evidence sets and seven reference inspection results with
the archive, then performs the eight active-task dispatcher checks locally. Reports
are inspected and file hashes checked for real; network/replay requests are denied.
`preparation.json` records these comparisons and zero model API calls.

### Public input provenance

- Historical/offline reports are selected-field derivatives retaining exactly the
  facts, statuses and pointer namespaces exposed to the original model. Local paths,
  trade-level data and unrelated provenance are omitted. They are not full original
  reports, authenticated sources, or fresh audits.
- E17 uses a **synthetic, data-only delivery** in place of the original approximately
  94 MB delivery containing private engine/WASM files. Its actual files-only tool
  result exposed to the model matches the recorded result. It establishes only
  local file/record consistency, not registered research provenance.
- E17 is explicitly marked synthetic in the **new** task copy. The original archived
  task and its score remain unchanged. Thus the original set has 13 non-synthetic/7
  synthetic tasks; this public replication has 12/8. Do not call it an input-byte-identical
  rerun of the private historical experiment or pool it with the frozen results.
- Original questions, expected answers, initial evidence, tools, permissions, Skill,
  generation parameters and scoring rules are preserved; this new synthetic label
  is deliberately disclosed rather than hidden.

## 3. Optionally start a new paid model experiment

Only after prepare succeeds, set your own `REVIEWER_API_KEY` or
`DEEPSEEK_API_KEY` securely in the environment. Never put its value in a file or
command-line argument. Then explicitly opt in:

```powershell
$env:REVIEWER_API_BASE_URL = 'https://api.deepseek.com'
$env:REVIEWER_MODEL = 'deepseek-flash'
.\.venv\Scripts\python.exe -B -X utf8 reviewer_skill/benchmark/reproduce.py run --output build/ai-public-replication --allow-api
```

This runs 60 new independent sessions: A has no tools/Skill, B has tools only,
C has the same tools plus Skill. The frozen protocol uses temperature 0, thinking
disabled, at most 3 model requests and 4 tool requests per session, 1200 output
tokens per response, and global ceilings of 180 requests/600000 tokens. It refuses
existing run results and does not retry failed model calls. The generated resource
registry authorises only prepared inputs; no arbitrary paths/shell, audit-network
grants, replay or signing tools are added. API traffic is the explicitly authorised
model-service traffic, distinct from denied chain/market checks.

New results and JSONL events are under `build/ai-public-replication/run/`. They can
differ from the historical percentages: model aliases, provider behaviour, caching,
sampling and the disclosed input substitutions prevent guaranteed identical model
answers, cost or latency. No new model experiment was run to publish this package.

## Archive contents and disclosure

`benchmark-archive.zip` contains 20 task/reference contracts, original results and
aggregates, 60 event streams, the five original source/Skill files required for
scoring/execution, generation/budget/environment metadata, public report inputs,
and separately labelled post-hoc review. It is about 250 KB compressed.

Model messages/responses, answers, scores, tool-result values, usage and observed
times are retained. Local session/CLI paths are relocated or redacted. Those files
are **publication derivatives**, not byte-identical original logs. Per-file original
and published hashes and transformations are in `publication-manifest.json` inside
the ZIP; `archive-sha256.json` pins the public ZIP. The path-redacted original freeze
also lists hashes of private inputs that are deliberately not included.

The unchanged complete originals remain in the private local archive. Exact
historical full-input recreation still requires the authorised original delivery
and reports. Neither the public package nor its hashes establish live chain status,
historical authorship/build identity, third-party Agent compatibility, or strategy validity.
