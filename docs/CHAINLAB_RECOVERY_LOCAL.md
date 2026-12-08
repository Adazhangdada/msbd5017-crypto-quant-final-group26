# Local review entry for the new network (2026-12-03)

Legacy network configuration and Record #13 Proof retain their original bytes. The new contract has Record #0 with a separate recovery-20261203 Proof. A trusted local terminal selects the profile at launch; delivery packages and HTTP requests cannot specify network configuration or arbitrary paths.

Startup on the current machine, from the root after stopping the old 8765 service:

```powershell
$env:ARGO_CHAINLAB_PROFILE='recovery-20261203'
.\build\diagnostics-venv\Scripts\python.exe -u final_project/review_server.py
```

This is an existing local Python environment. For a separate installation, create .venv following README and use its interpreter. Without an explicit profile, legacy remains the default; historical configuration is not rewritten automatically.

Open http://127.0.0.1:8765/ and Ctrl+F5. Reviewer Workspace -> Use Registered Example · Record #0 -> Start Independent Review. Alternatively select the extracted original ZIP directory and new recovery Proof, leaving the manual digest blank.

Integration includes a trusted launch-profile helper, workbench receipt matching/download paths and read-only receiver subprocesses. Recovery verify can check received snapshots without the sender's run store; it forces verify and never forwards registration approval or secrets. New audit records bind actual configuration, tool and profile fingerprints. This recovery configuration covers only the explicitly approved MA60 delivery; other registrations require separate preparation. Backtest and replay algorithms are unchanged.

Validation: 104 existing Python regressions and 3 new profile-isolation/mismatched-Proof/read-only-environment tests passed, as did compilation/typechecking. An isolated original-ZIP extraction with new Proof passed review, matching 168 fills and 1765 daily NAV values. The real 8765 browser entry completed the same review, downloaded new-network Record #0 Proof and had no browser errors. Old/new Proofs, configurations and original ZIP/manifest were unchanged; no transactions were sent.

Evidence is in ignored build/local-recovery: actual-audit.json, regression.log, browser/checks.json and screenshots. At this historical checkpoint the public website was not switched, deployed or pushed. Historical source identity remains unknown/unverified.

Browser audit ID: audit-570b40157675475592c8779d20c438fa
