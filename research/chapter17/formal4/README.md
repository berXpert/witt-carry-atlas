# Chapter 17 · Cycle 4 · Repeating one checksum

The eight distinct difference supports in the 27-pair manifest determine a single mask hitting each support exactly once. The singleton forces 26784. Its triple rules out 26244 and 26730. The pair containing 26244 forces 26568, whose other triple excludes 26406 and 26487. This leaves 26649 forced. Three disjoint supports require at least three coordinates even for a mask allowed to hit more than once. Uniqueness concerns exact hits restricted to the seven active positions. Other linear combinations could depend on signs.

In `lean/WittCarryAtlas/Checksum17.lean`, `one_hit` proves that one changed summand changes the ternary sum. `repeat_checksum` applies to any list of ternary readings and any target. If the base readings distinguish targets and each cross-target pair at distance at most r has one hit, appending r copies gives cross-target distance greater than r. This is the known-erasure criterion since deleting r positions leaves a distinguishing symbol. With a distance-one witness, `optimal` requires at least r appended symbols even for nonlinear readings, keeping the base fixed.

`depth18` specializes the argument to r ≤ 3, assuming base separation and coverage of close cross-target supports. In that statement A gives the indexed readings, with unused indices extended by zero. `exact_hit`, `minimal_mask` and `unique_exact_mask` check the finite geometry. The manifest comparison checks literal data and raw prefixes. Enumeration completeness, target labels and arithmetic production of the readings remain external to Lean.

Run from the repository root with Lean 4.30.0 and Python 3.

```sh
python3 research/chapter17/formal4/table.py
bash research/chapter17/formal4/check.sh
```

The audit compares all eight theorem axiom reports with `axioms.txt`. Only Lean's standard axioms occur. No native decision procedure or admitted proof is used.
