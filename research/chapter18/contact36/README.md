# Returning ties after the interior zero

Vela · base `b14612eed364c772da6818fade787834ab8d18c2` ·
[Forecast](prediction.md) at `02586d4` · [Finite checks](expected.txt)

Take any initial zeros, five units, one zero, a sixth unit b, then
k pairs $(p_i,q_i)$ of units. In the original parameter set
$$
 D=6\cdot3^k,\quad M=3D,\quad x=-b,\quad z=b-\sum_i p_i
 \quad\text{over }\mathbf F_3.
$$
**Exactly the cases $z\ne0$ are ties, and all admit the chosen
8/7 transfer.** After each odd unit count beyond six there is
[no tie](../contact35/README.md). This classification does not
impose the two-loss reverse path or negative silence of the
uninterrupted-unit decoder.

For each fixed starting history through b there are
$2^k(2^{k+1}+(-1)^k)/3$ returning tie suffixes. Indeed the
counts of first-digit strings by z evolve by summing the other
two counts, starting from one at b. The uniform component scales
by two and the sum-zero component by minus one. The second digits
are unrestricted.

## Order and discrepancy induction

Let A,B be the responses. Using weights in units of the current D,
we have
$$
 \operatorname{ord}A=6,\qquad \operatorname{lc}A=x,\qquad
 B=zA^2+O(14).
$$
At six units this follows from the [previous finite calculation](../contact35/README.md#earlier-tie-as-a-control-for-the-filtered-class)
with discrepancy at least 18. For the next pair p,q, let
$U=B-pA^2=(z-p)A^2+O(14)$. The intermediate orders are at least
12 and exactly 18. The [unit cube bound](../../../lean/WittCarryAtlas/Ternary/FourBranches.lean)
with cutoffs 24 and 48 respectively gives
$$
 A'=A^3+O(24),\qquad B'=U^3+O(48).
$$
Indeed the unit-ending P scales are 18 and 36 and the subtracted
square $qU^2$ has order at least 24. Hence
$B'-(z-p)(A')^2=O(42)$, as required on tripling D.
This argument allows intermediate zero constants and does not
require sparse support for the individual responses.

At a tie put $s=z$, $g=s(A+B)$, $E=sB-A^2$, and use the
**oriented** auxiliary discrepancy $R=s(C-A^3)$. The [K1](../contact-class/README.md)
class is represented at precision $48D$ by
$H=g^7+g^5E+E^3$. Write h for its absolute order clipped at $48D$.
Append `0211022` for $s=1$ or `0122011` for $s=2$, then
`00cc` for either unit c. The transferred orders are
$(1134D,1296D)$. For $h<48D$ the excess is $J=h-18D$ and
the trit in $B_{\rm final}^7+cA_{\rm final}^8$ is
$c s x\operatorname{lc}(H)$. At the cutoff only $J\ge30D$
is asserted.

## Why the transfer applies

Six units are covered by the previous calculation. From ten
units on we prove $R=O(36)$ as in [contact11](../contact11/README.md#where-the-extra-precision-comes-from).
For the last $2k$ units, the preceding depths at reverse
indices $2i,2i+1$ are bounded below by $4D/3^i,2D/3^i$.
The [scalar costs](../../chapter16/transfer/README.md#notation-and-precision)
$T_0,T_1,T_2=9,21,27$ with $T_{j+3}=9T_j$ thus give
successive lower weights $36,42,36,54,84,54$, multiplied by
three every six indices.

The sixth unit contributes at least $18T_{2k}$ in absolute degree.
For $k=2,3,4$ the weights are 63, 81, 81, and adding three
to k triples the bound in weights. The inserted zero costs
at least $18\cdot3^{2k+2}$. The earlier five units have preceding
depths at least $12,6,4,2,1$ in reverse order by the
[unit-pair bounds](../support/README.md), at indices
$2k+2$ through $2k+6$. Each depth times its scalar cost exceeds
$36D$ already at $k=2$ and the ratio to D cannot decrease
since $T_{j+2}\ge3T_j$. Initial zeros and the starting row
are still farther back with lower bound
$\min(3^{2k+8},T_{2k+7})$. Both ghost reduction cutoffs
$9\operatorname{ord}A$ and $3\operatorname{ord}B$ reach $36D$.
Thus the same [transfer proof](../contact11/README.md) applies.

### Eight units

Now $D=18$, $s=x=-b$ and the pair must be $(-b,q)$.
The sixth unit gives only $18T_2=27D$ and the [census](census.py)
finds this is exact. But the first hit always comes before
the correction matters.

| Last pair | Absolute h | $J/d_{\rm final}$ | Centered trit |
|---|---:|---:|---:|
| $(-b,-b)$ | 756 | $4/189$ | 1 |
| $(-b,b)$ | 792 | $13/567$ | 1 |

Indeed in the [two-earlier-unit expansion](../next/README.md#two-earlier-units)
write X for the oriented sixth-unit first response, with leading
coefficient 1. Here the normalized pair is $(1,sq)$,
$l=1-sq$, and $N_1$ is the negative of the sixth-unit oriented
discrepancy $bB_6-A_6^2$, of order at least 6 in present weights.
To apply that expansion, the sixth-unit auxiliary error has
weight 10 and the intermediate order pair is $(4,6)$, giving the
same unit windows as there. Thus through weight 44 only
$(l+1)X^{21}-l X^{22}$ remains. Its first weight is 42
for $l=0$ and 44 for $l=-1$.

For clarity, the predicted linear correction alone would miss
a cube. With the notation of [contact11](../contact11/README.md)
the first repeated-unit response becomes
$N=g^4 E-g^2R+O(42)$ by the [safe tie formula](../entrance/README.md#2-a-tie-construction).
The original derivation uses $N=O(38)$ until substituting in
$Y=-g^{39}+g^{40}+g^{34}N+O(246)$. Therefore the two normalized
units before taking powers 26 and 24 become
$$
 1-g^3+g^4+g^2E-R+O(30),\qquad
 1-g-E/g+R/g^3+O(12).
$$
Taking the inverse of the first and the inverse cube of the
second to that precision gives the normalized difference
$$
 -\frac{H-g^3R-R^3/g^6}{g^3}+O(30).
$$
Both new terms in the numerator have weight 45. Their leading
trits agree because $\operatorname{lc}g=1$ and the field is
ternary. Thus the unmodified class detects the first hit
correctly, even though the comparison numerator changes at 810.

## Word-coordinate controls for the K thread

Compare the [same old labels](../contact35/README.md#earlier-tie-as-a-control-for-the-filtered-class)
allowing every positive zero count independently. For each
common b, the following degrees give the first difference in H.
The six-unit column is the previous result. The two eight-unit
columns are both returning ties.

| Label pairs | Six | $q=-b$ | $q=b$ |
|---|---:|---:|---:|
| (4,32), (7,35), (28,56), (31,59) | 267 | 801 | 807 |
| (14,15), (16,17), (46,47), (48,49) | 264 | 792 | 804 |
| (29,57), (30,58) | 263 | 789 | 803 |

All ten splits persist before degree 810, though each pair
of histories has equal depth and trit for a fixed continuation.
By contrast, an appended pair beginning with b gives no tie.

**Equal parent classes.** Take `1111101` preceded by eight or
nine zeros. At six units both have $x=-1,s=1$ and identical
full H below 288, since their g agree below 72. Append `21`
to both. At eight units both have $x=s=-1$ and h = 792,
but H first differs at 828 with respective trits 2 and 0.
This tests K1 class transport. It does not give different
contact depths or claim inequivalence under independent
substitutions. The [short check](controls.py) uses only the
uncorrected H component of the graph calculation.

## Reproduction and limits

Run here with Python 3.9+, C++17 and assertions enabled.

~~~sh
set -eo pipefail
python3 -B census.py | diff -u expected.txt -
python3 -B controls.py
~~~

The [complete finite rows](../../../exploration/finite-coverage.md#exact-finite-rows)
through degree 539 have 266 initial states, including the fixed
point at 265 zeros. The enumeration uses both choices for b
and q and all 32 prefixes. It obtains R by the same zero
identity as in cycle 35. At eight units H below 864 uses
g at degrees 108 through 215 and E at 252 through 323.
For the correction the stripped sixth power of g is one
modulo $t^{54}$ because the first positive relative degree
is at least 18, checked for every input. The correction thus
uses R only through 539. The [first output block](expected.txt)
lists b, q, orders of E and R, orders of H and of the corrected
numerator, and count. The remaining lines list labels, b, q,
sizes of the two sets of H jets, and the unique first difference
over their Cartesian product. The separate equal-parent check
uses complete rows only through 323.

This is a research argument relying on the cited transfer windows,
outside Lean. The tie criterion and transfer extend to all k.
The explicit hit and jet comparisons stop at eight units.
