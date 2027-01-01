# Chapter 20 checks

[Arithmetic tree replay](tree/CHECKS.md) covers the later research series. Its Lean file and graph certificate are independent of the signature checks below.

From the repository root, enter `research/chapter20`. The [audit](audit.md) gives isolated commands and a description of the independent algorithm. Leave assertions enabled.

| Command | Purpose |
|---|---|
| `bash run.sh quick` | Python 3.10+ standard library. Verify committed signatures, decision trees, order and Lean byte bridge. |
| `bash run.sh` | Also regenerate the width-four profiles through five extra digits, reconstruct the product matrices, rule out seven fixed partners, check graph inequalities, repetition formulas, reachability and parity syndromes. Requires NumPy, GNU C++ with OpenMP, GMP and a 64-bit unsigned long. |
| `bash run.sh full` | Additionally regenerate four large tables in a temporary directory, verify SHA-256 and rerun the depth-ten order, depth-twelve square and gold checks. Allow hours on a small machine and at least 200 MB temporary space. |
| `python3 replay/neighbors.py` | Independently expand all 81 polynomials at width four with NumPy. Check the seed orders and the gap, and print the nearest neighbors of 35. |
| `node test_lab.js` | Simulate all 6,561 ordered selections and adaptive paths. This is a logic test without browser layout coverage. |
| [Lean commands](lean/README.md) | Compile with Lean 4.30.0 in isolation, compare byte tables and audit the six public declarations. |

The generator uses increasing extension length, then lexicographic low-first words. The dash denotes the empty stop. For each seed the two fields are the orders at 0 and 1. The first four input digits are always retained. `census 10 4` lists all seeds 0 through 80. `square 12 4` lists 4 and 16. `fast 12` lists 31, 35, 58 and 62. `pad 11` uses the same seeds after 000 and includes that opening in its printed words. [Digests](data/profiles.sha256) pin the original runs. The Python checker compares cross products and exact rational labels. For example, [pairs.csv](data/pairs.csv) uses the first source success absent from the target or carrying a different multiplier. Preserve leading zeros on import.

The integration replay regenerated the small product table. It reprocessed the existing full runs from the original investigation with the independent checker. The two graph tests use the supplied transition rules. [The reviewed argument](review.md) explains their mathematical scope. No numerical experiment alone proves the infinite comparisons.

The notes preserve the chronological development. Historical file references and earlier multi-prime, exploratory clustering and auxiliary product censuses document the original runs. The checked-in replay focuses on the chapter's current central results. Earlier standalone bundles and raw tables are not vendored. Figure colors and totals correspond to the stage shown.
