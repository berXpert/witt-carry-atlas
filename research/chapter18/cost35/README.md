# 55 units · minus descent and the first uncertain coefficient

Cycle 35 · base `e6419552126ddee2522d81a361bdd2993674d310` ·
[Forecast](prediction.md) · [Gate replay](../cost34/README.md).

The [first comparison](../cost34/gates.txt) left 2,551,449,164
nonzero-sign histories on the minus side. The next sparse tests
leave **2,328,304** histories for midpoint analysis. The maximum
number of divisions is seven, exceeding the forecast of six.
The 55-unit endpoint 39351848749690 remains a lower bound.

## Sparse tests

Use the projected equations of the [preceding descent](../cost33/README.md#sparse-descent)
one pair higher. These are counts for that algebraic test. We do
not assume that the entire derivative ledger extends to 55 units.
The [driver](minus.cpp) visits all 15-pair prefixes starting at
digit 1, representing both orientations. On the last five pairs
it tabulates the first tests by the first five positive slots
and second constant, then uses the sixth slots to filter the first
comparison. Only passing suffixes require the full rows.

[The recurrence](descent.inc) reads through slot 19 of the
20-pair state. After computing D it retains 14 positive C slots.
At step j a zero second constant stops division and we seek the
first remaining nonzero slot. Otherwise the division continues
exactly when $qv=1$ and $C_1=(-1)^j$. The constant in the second
multiplier then changes sign. See [counts](counts.txt) and
[division stops](depth.txt). Index zero in each branch counts
midpoint candidates. The last counts row is identically zero,
so no division exhausted the window.

| Branch | First step | Midpoint candidates |
|---|---:|---:|
| Delayed | 3424956032 | 2225024 |
| Opposite | 2904582414 | 0 |
| Matching | 1718979746 | 103280 |

[The audit](audit.py) checks the preceding independent six-slot
totals and delay counts. Removing the factor two leaves 1112512,
51496 and 144 pending representatives at depths zero, one and
two respectively.

## Which input routes could read Y at 3417?

Use the [linear midpoint calculation](../cost33/README.md#precision-after-composition)
with cap $3^{19-d}$ at division depth d. For each route form the
polynomials x,y in the dilation and take the minimum K of cap,
the dilated intermediate error bounds and the dilated row-15 input
bounds. [routes.cpp](routes.cpp) starts with the four constant
choices of polynomial pair printed by [the audit](audit.txt).
They are the undivided final map on the two basis columns.
For division j multiply the previous row by $p\ell(1+qv)$
and add the direct pair
$$
 p\ell(-1)^j(-\ell+qp\ell,q).
$$
Thus each direct pair enters at its parent stage multiplied by
the factors of all subsequent divisions. Between stages pull
back by the ordinary [two-component update](../cost33/forms.py).
The starting polynomial degree is at most five. Thirteen steps
raise this by at most thirteen. The code compares a sample with
the original forward computation.

| d | Largest K | Cap |
|---:|---:|---:|
| 0 | 43046721 | 1162261467 |
| 1 | 43046721 | 387420489 |
| 2 | 531441 | 129140163 |

The resulting bound $2K<3^{19-d}$ holds on all these inputs.
It controls the first error window, without bounding the actual
first hit if that window is silent. The [histogram](routes.txt)
records d, K, whether the Y slot lies inside the window and the
number of representatives. Stop strictly before K for a tied X
input and before 2K otherwise. With h the first exponent of y,
the Y slot is at $1230\cdot3^h$ since $3417-2187=1230$.
Of 1164152 representatives, 782936 reach this position in that
window. In all of them $K=729\cdot3^h$ and x begins later than h.

The relevant unknown is the row-13 first coefficient at 1139.
It affects Y at 3417 and X at 2597. Using the
[joint coefficient](../cost33/README.md#input-bounds-and-the-first-surviving-uncertainty),
discard those with $(1+jz)x_{h+1}+y_h=0$ where j is digit 15
and z the updated second constant. This leaves 296336
representatives. The cancellation removes this particular input
dependence only. It does not supply either coefficient separately.

[screen.py](screen.py) divides out the common dilation and
consolidates identical linear tests, retaining both actual signs.
Below 729 only Y offsets up to 728 and X offsets up to 242
can enter, inside the known input bounds. No nonlinear term enters
yet. Of 17338 distinct jobs on each of the 403 representative rows,
[28 survive](screen.txt), all on the unprefixed row. Their six
fifteen-unit prefixes are listed in [controls.in](controls.in).

[Direct integer ghosts](../../../exploration/fast_suffix.cpp) give
the two arrays for those prefixes. [final.py](final.py) checks all
784 retained histories on the six prefixes in their actual orientation.
The older forward calculation reproduces K and both multipliers.
Through normalized offset 1230 the only possible [tied corrections](../cost30/README.md#corrections-through-twice-the-first-cutoff)
are at 729 and 1215. The next position is 1377. The direct input
already contains the row-15 terms. All [hits](final.txt) on these
six prefixes occur at 729 or 732. Thus no uncancelled first
uncertainty at 3417 is needed **inside this test window**.

## Two old controls

The [one-slot extension](boundary.py) uses the same shortened
reducer with the ninth-unit B coefficient at absolute degree
815 from the scaled difference machine. In the row-11 first
response the shifted square at 162 now needs U through 491.
Extend both the square of the ninth-unit first response and U
to that offset. At relative 653 the remaining cube terms cannot
contribute, and the noncube derivative formulas already cover this
degree. The [precision audit](../scale13/precision.md) identifies
the shortened square as the first possible error. The two new
R values are 1 and 0. At 3417 in Y the cube needs U through 1139
and the shifted fourth power through 501. The [previous bounds](../cost34/README.md#two-wide-controls)
cover the other terms. Both Y trits are 2 and [agree with the
independent calculation](boundary.txt).

Keep the 32 new representatives on the two previous prefixes
separately, even though their X input ties at K. For the two
unprefixed oriented controls the independent arrays allow a
direct extension past K. The correction at 729 cancels and
the first hit occurs at 730. These are new histories, distinct
from extending the old 32 cases by their prescribed pair.

The rest of the minus midpoint analysis, possible extensions of
tied windows, the plus branch, and the full comparison ledger
remain open. No all-scale bound follows from this finite test.

## Replay

Use Python 3, C++17 and GMP with C++ headers. See the
[ghost build notes](../ghost33/README.md#replay) for compiler paths.
The rows and ghost file from cycle 34 can be reused. The full
descent takes several minutes. Keep its large outputs in scratch.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B ../scale13/rows.py "$work/rows"
c++ -O3 -std=c++17 ../ghost33/ghost.cpp -lgmpxx -lgmp -o "$work/ghost"
"$work/ghost" > "$work/ghost.txt"
python3 -B boundary.py "$work/rows/0" "$work/ghost.txt" | diff -u boundary.txt -
c++ -O3 -std=c++17 minus.cpp -o "$work/minus"
"$work/minus" > "$work/out" 2> "$work/depth"
tail -5 "$work/out" | diff -u counts.txt -
diff -u depth.txt "$work/depth"
c++ -O3 -std=c++17 routes.cpp -o "$work/routes"
"$work/routes" < "$work/out" > "$work/jobs" 2> "$work/hist"
diff -u routes.txt "$work/hist"
python3 -B audit.py "$work/out" "$work/jobs" | diff -u audit.txt -
python3 -B screen.py "$work/rows" "$work/jobs" 403 | diff -u screen.txt -
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp -lgmp -o "$work/fast"
"$work/fast" < controls.in > "$work/six"
python3 -B final.py "$work/jobs" "$work/six" "$work/ghost.txt" | diff -u final.txt -
~~~
