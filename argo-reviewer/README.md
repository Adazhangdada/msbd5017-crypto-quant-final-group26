# Argo Reviewer / Quantitative Research Review Skill

No DeepSeek key or custom Agent startup is required. Use these review scripts through your own WorkBuddy
or another Agent supporting local commands. Private research, experiment registries and keys are excluded.

## Standalone scope

| Operation | Requirement |
|---|---|
| `inspect`: read historical audit reports | This folder + Python 3.10+, standard library only; standalone |
| `check`: verify local delivery files | Also requires a trusted main-project checkout and its `requirements-workbench.txt` dependencies |

**This folder does not replace the complete main project.** Its report inspector is copied unchanged from existing `audit_tool.py`;
file checking delegates directly to main-project `run_delivery.verify`, without reimplementing algorithms.
See `provenance.json` for sources and SHA-256. Do not invoke implementation modules under `_vendor` directly.

**This folder is standalone for report inspection, not for delivery verification.**
The inspector is an unchanged copy of the existing implementation; check delegates
to the operator-selected main project. No audit algorithm is reimplemented.

## Install

1. Copy the entire `argo-reviewer/` folder anywhere, retaining its structure, and install Python 3.10+.
2. Load `SKILL.md` using your Agent host's mechanism, or explicitly ask the Agent
   to read it and use the local scripts. The host must support and authorise local Python commands.
3. For `check`, obtain a trusted main-project checkout and install its dependencies in the current Python environment:

```text
python -m pip install -r <trusted-main-project>/requirements-workbench.txt
```

Copy this entire folder anywhere and load `SKILL.md` through your Agent's supported
Skill mechanism, or explicitly ask it to read the file. The host must support
authorised local Python execution. For check, obtain a trusted main checkout and
install its workbench requirements using the same Python interpreter.

No WorkBuddy-specific installer, native plugin or automatic tool registration has been implemented or validated.
Skill locations and permissions vary by host. This is not an MCP Server or general shell authorisation;
installing a Skill does not grant execution or file access.

No WorkBuddy-specific installer/native integration has been implemented or tested.
Skill discovery and approvals depend on the host. This is not an MCP server or an
automatic grant of shell/file permissions. Your Agent's own model/service may have
its own configuration and charges; this package itself makes no model API calls.

## Direct usage

Run within this folder; from another directory, use an explicit script path instead of a relative one.
Paths below are placeholders: replace them with your own authorised inputs.

```text
python -B scripts/review.py inspect --report "/path/to/record.json"
python -B scripts/review.py check --directory "/path/to/extracted-delivery" --project-root "/path/to/trusted-main-project"
```

PowerShell examples:

```powershell
python -B .\scripts\review.py inspect --report 'D:\my-research\record.json'
python -B .\scripts\review.py check --directory 'D:\my-research\delivery' --project-root 'D:\projects\msbd5017-crypto-quant'
```

When this folder remains inside the main-project root, `check` can detect the same repository and omit
`--project-root`. After copying it elsewhere, specify that option explicitly; reports/network are not used to discover a project.
Both operations optionally accept `--expected-sha256 <digest>`: it pins report bytes
for inspect and manifest bytes for check. Omit it if no independently trusted digest
exists. Relative input paths resolve against the caller's current working directory.

## Ask your Agent

```text
Use the argo-reviewer Skill to inspect my authorised /path/to/record.json and explain returns and risks.
Cite original JSON pointers and distinguish historical results from current verification.

Use the argo-reviewer Skill to check my extracted delivery at /path/to/delivery.
Use the trusted main project at /path/to/project. Explain what a files-only PASS
does and does not establish. Do not run replay or network checks.
```

Agents must pass only explicitly authorised paths as separate command arguments, rather than concatenating untrusted text into shell commands.
Scripts are not an OS sandbox; the host remains responsible for execution and local-file restrictions, and controls
which report contents reach the model. Do not send complete packages or sensitive data to remote models without authorisation.

## Supported formats and results

- `inspect` only accepts full `group27.receiver-audit.v1` JSON, raw or `{record: ...}`
  envelope. It does not parse arbitrary research PDFs, Word files or unrelated JSON.
- `check` accepts an **extracted Argo delivery directory** containing the existing
  `delivery-manifest.json` format and required records/materials. It is not a generic
  directory scanner. ZIP ingestion is not exposed by this wrapper.
- JSON is written to stdout. Exit 0 means completed consistent inspection or passing
  file verification; it is not an investment/research certification. Exit 1 means a
  completed inconsistent inspection or failed files check. Exit 2 means invalid
  input, unavailable dependencies/project, or execution error; do not infer PASS.
- Historical PASS/MATCH remains historical; current freshness is NOT CHECKED and
  authenticity NOT ESTABLISHED after inspect. `not_run` is not PASS or FAIL.
- File PASS establishes current local consistency/internal bindings, not authorship,
  replay correctness, market agreement or future profitability. No operation exposed
  here performs live chain/market queries, transactions or backtest/replay.

Existing files are read-only; scripts neither write audit records nor modify research data. Never supply private-key or credential files.
Read-only tool results still require interpretation; source authenticity and narrative
conclusions are not automatically certified. Original main-project tests and any
private research fixtures are not included in this distribution.
