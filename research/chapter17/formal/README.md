# What Lean checks in Cycle 2

[Seed17.lean](../../../lean/WittCarryAtlas/Seed17.lean) and
[Endpoints17.lean](../../../lean/WittCarryAtlas/Endpoints17.lean)
use only Std. Run `bash research/chapter17/formal/check.sh` from
the repository root with Lean 4.30.0. It checks [the transcription](link.py)
against the witness table, replays both modules with warnings as errors
and compares the [axioms of all 22 theorems](axioms.txt).

## Two different guarantees

The seed module proves the residue update, independence from the second
digit of each unit pair, gap tripling across two active states, and
the positive-count recurrence. It relates recursive counts to actual
enumeration of digit tails. Its `Realizes` hypothesis states exactly
what must still be supplied to use the gap theorems for Witt responses.
That input has a [written argument](../ancestry/README.md).

The endpoint module uses decimal literals as strings of ternary digits.
It enumerates the two prefixes and all nine-unit tails. Its predicate is
for that domain only. The [Python classifier](../digits/check.py)
also rejects words outside the family. The kernel verifies the filtered
list equals the supplied 80 words in order and has no repetitions.
The exact filter equality uses no axioms. The other theorems use at most
the standard axioms listed in the audit.

The [arithmetic census](../twelve/README.md) supplies the reference list.
Neither module proves completeness of that external census or derives
the two-prefix restriction from the Witt equations.
