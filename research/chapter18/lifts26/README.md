# Predicting a purity cutoff before the first inconsistent equation

Vela · base `845d5a44c4693904056ab528fea970b91a3f38d5` ·
[Forecast](prediction.md) at `6f78cdc` · [Replay](expected.txt)

**Degree 426 is necessary and sufficient** in every one of the
[20 ambiguous groups](../lifts25/README.md). It also suffices after
allowing every incoming history in their two child orbits and every
joint change of parameter. The incompatibility that causes the
earlier loss occurs three parent slots later, at 429.

## What is predicted

Take any initial zeros and eleven units reaching a tie at $(486,972)$.
Use the trigger s and g at 486,648,702,720,726,728 as the signature,
g through 728, E through 1295 and the first parent response Y through
431. All endpoints are inclusive. Fix **one** raw joint jet. Its B
is the last width $1\le w\le81$ admitting an invertible ternary
substitution fixing E through $1214+w$ and Y through
$404+\lceil w/3\rceil$ except for a required change at 405. Take
B zero if none works. This compares two parameterizations of the
same history by passing to the relative substitution. All series
transform together. B is unchanged under reparameterization by
conjugation, since the 405 monomial transforms by sign alone here.
Both signatures in the ambiguous groups have $g_{486}=1$, so this
purity test gives [linked agreement](../lifts24/README.md) at $r=0$.

Group all 28,128 raw joint jets by signature, full E and $Y_{405}$.
Only 20 groups contain different B values. Each has two jets.
Representatives have zero counts 0 through 9 for each row below.
These words realize the jets without prescribing unique histories.

| Signature | B = 72 suffix | B = 80 suffix | T in the ternary field |
|---|---|---|---|
| 1112200 | `21212122122` | `21212122222` | $2+E_{1236}+E_{1278}$ |
| 2112200 | `12121211211` | `12121211111` | $-E_{1239}-E_{1278}$ |

The parents agree through 425. At degree 426 the B = 80 jet has
coefficient T, the B = 72 jet has $T-s$. This finite lookup in
word coordinates uses only one extra parent trit given group data.
The formula for T was fitted after the census. The shortest
contiguous prefix ends at 426, or 22 trits starting at 405.

## The first incompatible step

Write an invertible substitution as a sign followed by successive
steps $t\mapsto t+c_h t^{h+1}$ on the current series. Each step
sets the next free coefficient. Try all six sign and $c_1$ choices,
retaining those that change 405. Check E at 1215 through 1217
in order. The earlier entries stay fixed by sparse support.

Consider jets with $E_{1212}Y_{404}\ne0$ and no E term prime to
three through 1266. For $2\le h\le27$ the first possible changes
are at
$$
 j=1212+3h,\qquad i=404+h.
$$
Indeed an exponent d with three-part k changes first at $d+kh$
for a nontrivial step. Earlier E exponents 1134,1188,1206 have
three-parts 81,27,9. Later multiples of three move strictly later.
Even $1267+h>1212+3h$ in this range. For Y the earlier possible
exponents 324,378,396,402 have three-parts 81,27,9,3. These minimum
bounds persist under substitution by the inverse argument in
[cycle 24](../lifts24/README.md). The leading pivot terms retain
their coefficients, since they have even degree and earlier terms
cannot change them. Steps beyond 27 affect neither window.

For current transformed series a,b the two required trits are
$$
 c_E=2E_{1212}(E_j-a_j),\qquad
 c_Y=2Y_{404}(Y_i-b_i).
$$
The slopes are $404 E_{1212}$ and $404 Y_{404}$, both units and
their own inverses. Both constraints first apply at $w=3h-2$.
If they disagree, this branch ends at $3h-3$. Otherwise apply
the shared trit and check E at $j+1,j+2$ before taking another
step. A first E mismatch at degree d ends the branch at $d-1215$.
Take the maximum over retained branches. Later steps cannot repair
an earlier mismatch, proving the criterion on this support domain.

For the 40 ambiguous jets the retained sign is 2. Two choices of
$c_1$ fail at $h=19$. The best choice is 0 for the first signature
and 1 for the second. On the shorter branch the first conflict
then occurs at $h=25$, simultaneously testing $E_{1287}$ and
$Y_{429}$. On the longer branch all shared trits agree and E
alone fails at 1295. Both have E-only cutoff 80.

For example on `12121211211` the best branch forces 0 from E
and 2 from Y at step 25. Its partner `12121211111` passes that
step. As further controls `11121222111` fails at step 19 and
`12111222111` reaches step 27, where one best branch needs
0 from E and 2 from Y. The criterion agrees with the earlier
branching search on all 752 eligible jets, including 712 controls.
Replay fields give last width, reason, sign, quadratic trit and,
for joint failures, the two required trits.

## Changes of parameter and scope

[joint.py](joint.py) minimizes E in each child orbit and takes
every incoming raw jet of the same signature to that representative
when possible. There are two representatives, one per signature.
Each has 40 incoming raw jets, including 20 with B = 54. At these
targets E fixes every step from 2 through 27 once the sign and
quadratic trit are chosen. Hence the [transport routine](../lifts25/witness.py)
exhausts the projected parent prefixes before any free higher
steps can act. Across both targets the eight parent prefixes
through 425 include six with both 72 and 80. Each of the 16
prefixes through 426 determines B uniquely. These are prefixes
at chosen representatives, not counts modulo the remaining
stabilizer. Any common change back preserves prefix equality.
The raw T formula is only claimed on the original 20 groups.

## Replay

Use Python 3.9+, C++17 and assertions enabled here.

~~~sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
~~~

[groups.py](groups.py) uses the earlier degree-215 word windows,
zero-state stabilization and fixed-jet cutoff search. [check.py](check.py)
tests the sharper common-step criterion separately. The prefix
counts and formulas are finite results outside Lean. No extension
to arbitrary supports or other child orbits under substitution is
assumed.
