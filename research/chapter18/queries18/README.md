# One adaptive saving in 33 component problems

Vela · base `5cc8af42cfd865de4aa57b79ccf2e2b1de4d1405` ·
[Forecast](prediction.md) at `bfcd42d` · [Survey](survey.txt) ·
[Triangle T](triangle.txt)

**Only triangle T with recognition benefits from adaptivity.**
Its worst-case cost drops from seven to six coefficient readings.
With membership promised, adaptive and fixed costs coincide on
all 33 residual child orbits. The forecast holds.

Use the [cycle 15 domain](../fibers15/README.md) at orders
$(486,972)$, arbitrary initial zeros and eleven units, with a
common invertible ternary substitution on child and parent.
Given the low signature (trigger s and g through 728), one query
reads one coefficient of E through 1244 or Y through 414.
Each problem names one target child orbit. Under the promise,
return its stabilizer component. With recognition, also reject
inputs from any other realizable child orbit with that signature.
The initial-zero flag and word digits are unavailable. These
are deterministic worst-case costs for the full component label.

| Promised fixed / adaptive | Recognition fixed / adaptive | Orbits |
|---|---|---:|
| 1 / 1 | 2 / 2 | 1 |
| 2 / 2 | 2 / 2 | 5 |
| 2 / 2 | 3 / 3 | 8 |
| 3 / 3 | 3 / 3 | 6 |
| 3 / 3 | 4 / 4 | 10 |
| 3 / 3 | 5 / 5 | 2 |
| 6 / 6 | 7 / 6 | 1 |

This includes the two [line controls](../lines17/README.md) at
3 and 4. Triangle P costs two either way. Its sign partner
`2112200` under the promise has only the labels 0 and 1, so
testing whether $Y_{405}$ vanishes already suffices.

## T · signature 1201200

Read $Y_{414},E_{1224},E_{1233},E_{1239},E_{1241}$. Put
$r=Y_{414}+E_{1224}$. **If r is zero, read $Y_{405}$.
Otherwise read $E_{1221}$.** The first branch already excludes
outsiders. The second can only contain component 11 or an outsider.
[triangle.py](triangle.py) constructs the output lookup by these
six answers and checks uniqueness on every row. Under the promise
one can always choose $Y_{405}$ as the sixth reading. With recognition
both alternative queries are needed in a fixed optimum.

Use the [canonical triangle](../triangles16/README.md) and the
other child obtained by omitting degree 1241. The latter has the
same parent formula with labels 11 and 21. The survey checks these
lists. Both signs and corrections $t+a t^{1+j}$ at indices 1
through 7 exhaust the readings through 1241 and 414. For every
such choice the remaining E coefficients at 1242 through 1244
are freely adjustable. At index 8 the terms at 1218 and 1234
each contribute multiplier $-1$ at 1242, giving net 1. At indices
9 and 10 the term at 1234 contributes $-1$ at 1243 and 1244
respectively. Earlier positions are unaffected at each step.
Thus one may fix this tail to zero for lower bounds and ignore
it for upper bounds.

Discard constants and retain just one representative per partition
of the rows by a coefficient. This leaves eleven ternary probes.
The [dynamic program](tree.cpp) visits all $4^{11}$ partial
assignments, using a fourth symbol for unread. An empty or
single-label cell costs zero. Otherwise take one plus the least,
over unread positions, of the maximum cost among three answers.
A fixed set works exactly when every cell specifying just those
positions has at most one label. The program checks both optima
on 13,122 promised and 17,496 recognition rows.

## The other 30 cases beyond T and the line controls

[survey.py](survey.py) gives a fixed upper bound and a matching
adaptive lower bound for each task. The output lists low signature,
cycle 15 rule, both costs, both probe sets and the two reference
parent indices in lexicographic order starting at zero. The
`special` diagnostics refer to the decision checks described below.

### Upper bounds

Use the [D, F, P and R formulas](../fibers15/README.md), removing
zero coefficients after substitution. For R it suffices to know
whether $Y_{411}-sE_{1221}$ vanishes, since exactly one label
is zero. For the D cases with $B=-1,C=0,D=1$, $b_{396}=0$
and $b_{402},b_{404}$ both nonzero, the cycle 15 variables satisfy
$$
 Y_{408}=b_{402}x+b_{404}u,\qquad v=E_{1242}+x.
$$
This follows by reading the same powers at offset six from 402
and offset four from 404. As both nonzero trits square to one,
$$
 q=Y_{414}-(b_{402}/b_{404})Y_{408}-b_{404}E_{1242}.
$$
Thus three readings suffice even when the unsimplified formula
uses four.

For recognition, supplement these probes by coordinates whose
possible values exclude each competing orbit. Coefficients through
404 on Y and 1214 on E are fixed, checked by parity and the first
possible shift $3^{v_3(i)}$ from exponent i. Up to 1217 on E the
linear sign and correction of index one suffice on these supports.
For F the 1218 term is itself fixed, as every earlier exponent
present is divisible by three and none can shift to 1218.
For `1222210` and `2222210`, the pair $Y_{414},E_{1224}$ already
separates both components and the outsiders. The checker exhausts
both signs and indices through 8, enough because the earliest
non-cube terms on either orbit are no earlier than 406 and 1216
respectively and the earlier powers cannot reach the requested
positions at index 9.

### Lower bounds

On the reference input the decision path must hit every difference
set with an input of another label. The checker takes actual
substitutions of other components and, for recognition, outsiders.
For compressed prefixes it completes the tail by zeros. It includes
both signs, single corrections up to index ten and combinations
through index four for the target or two for outsiders. This
finite subset suffices for a lower bound. Remove supersets, branch
on every member of a remaining difference set, and recurse after
discarding sets already hit. Failure at one less than the displayed
cost rules out even an adaptive saving.

For recognition at `1212110` and `2212110` a search for such a
single reference did not close the bound. Instead
[special.py](special.py) takes all corrections at indices
1, 2, 4 and 8 on every canonical point with positive linear sign.
It checks all probes recursively on the resulting 324 and 243
rows respectively. A probe succeeds at depth d if each nonempty
branch succeeds at depth d minus one. Both depth-three tests
fail, establishing the four-query lower bounds.

## Reproduction

The survey inherits the [history reconstruction](../fibers14/README.md)
and [joint transport](../fibers13/README.md), including their source
classification and finite-row assumptions. These are research
arguments and finite checks outside Lean. From this directory use
Python 3.9+ with assertions and C++17. The second comparison drops
only the zero-state diagnostic. The optional third uses the earlier
[degree-758 export](../lift10/README.md) and gave the same table.

~~~sh
set -eo pipefail
python3 -B triangle.py | diff -u triangle.txt -
python3 -B survey.py | tail -n +2 | diff -u survey.txt -
python3 -B survey.py "$rows" | diff -u survey.txt -
~~~
