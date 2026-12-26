# What a single leading term changes

The [Lean module](../../../lean/WittCarryAtlas/Shift17.lean) reuses the
[Cycle 5 distances and crossings](../formal5/README.md). A crossing
with parameter r at degree k is a pair's (r + 1)-st difference.

Let D and E denote the old and new signed differences, starting at
degree 2. In characteristic three, cubing copies the coefficient at
degree i to degree 3i and leaves the other positions zero. The module
uses this coefficient description directly. Its hypothesis `Shift`
assumes, through an inclusive degree H,

$$E+D^3=-t^L \pmod{t^{H+1}},\qquad
D_i=0\ \text{for all } i\ge2 \text{ with }3i\le L.$$

Here $L\ge 2$. The second condition matters. A monomial residual alone
need not insert a new first difference. At the same degree a term
from the old cube might cancel it. For the two final stems, the old
first difference is 26784, so its triple 80352 exceeds 78732.

The theorem `changed` identifies the changed positions and `step`
updates a distance by one coefficient. Together they give `count`.
For every k through H the new distance is

$$d_E(k)=d_D(\lfloor k/3\rfloor)+\mathbf 1_{L\le k}.$$

Consequently `shift_crossing` sends an old j-th difference at i to
the new (j + 1)-st at 3i, provided $3i\le H$. In `fourth_and_fifth`,
the third and fourth old changes at 26856 and 26865 become fourth
and fifth at **80568** and **80595** respectively. The first result
requires precision only through 80568. The second uses 27 more degrees.

The theorem `threshold` uses the shifted fourth change as a lower-bound
witness. It assumes this pair has opposite flags and every opposite-flag
pair still at distance at most three at 80136 has its fourth change by
80568. With those inputs, protection against three known erasures holds
exactly from degree 80568 onward.

The [arithmetic bridge](../forecast/README.md) and the
[competitor census](../twenty/README.md) supply external evidence.
Lean proves the implications from the hypotheses. It does not derive
the residual from the digits or certify the census.

Run from the repository root with Lean 4.30.0.

```sh
bash research/chapter17/formal6/check.sh
```

The script builds both dependencies from source and compares the six
axiom reports to [the saved audit](axioms.txt).
