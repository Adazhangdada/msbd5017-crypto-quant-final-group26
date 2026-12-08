# Prototype report example

`review-report.json` is a local-check example for frontend fields/layout. Environment fields use example text. It is not a current check record and cannot justify a newly-passed status.

For real use, run `python final_project/review_workflow.py prepare` and read the returned `report_path`. Show current errors on failure; do not fall back to this example as a passing result.

Suggested page sections:

1. Calculation and file checks: current timestamp, replay state and changed/missing files.
2. Three-case analysis: returns/drawdown, benchmark, regimes, exposure/fees, annual differences and concentration.
3. Delivery verification: package hash, saved receipt and current online status. Explicitly show NOT RUN when no online check occurred.

Display each status independently. Calculation PASS cannot replace chain verification, and a chain match cannot establish computational correctness.
