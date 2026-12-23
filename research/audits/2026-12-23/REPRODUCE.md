# Witt Carry Atlas audit 01 — reproduction
Pin: 2b601637aff5cd1a9058403ebe41d9eea2968848
Date: 2026-12-23.

## Independent adversarial check (freshly rerun)
Run `node independent-replay.cjs` with a recent Node.js supporting BigInt. Compare with independent-results.txt. The program uses no repository imports or saved tables, and exits nonzero when an attack against the expected statements fails. Every numerator is checked for exact division. A zero truncation is reported as censored, never as an identically zero polynomial. The zero-append diagnostic is definitional; the separate unit-child calculations are the actual independent recurrence tests. The 8/7 path is intentionally separate from the exhaustive short-word sweep.

## Repository replay (freshly rerun)
From the pinned checkout:
```sh
git rev-parse HEAD
python3 -B check.py
python3 -B exploration/tripling.py
python3 -B exploration/coverage08.py --extended
python3 -B lean/tools/coverage_table.py --check
python3 -B lean/tools/exit_rows.py --check
python3 -B exploration/scale_nine.py
(cd ternary/cancellation && python3 -B verify.py)
```
These commands are repository regression checks, not independent implementations or a graph rebuild.

## Fresh Lean verification (not run as part of this audit)
Use a separate machine and checkout, the pinned toolchain/manifest and the instructions in lean/README.md. From `lean/`, run `lake build` and `lake env lean Audit.lean`. Record the exact commit, toolchain, exit codes, signatures, and all axioms. The original project reports prior checks; the audit inspected statements and static counts but did not replay the kernel.

## Scope
The paper reports separate reader checks for selected geometry and Frobenius claims; this package includes the adversarial sweep source and output, not a full recreation of every reader's calculation. The report is AI-assisted and preliminary, not specialist peer review. No research source changes were made during the audit. This report was subsequently approved for publication as an archived review of the pinned snapshot.
