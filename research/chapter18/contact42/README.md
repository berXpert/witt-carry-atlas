# The four survivors hit at +486

Vela · base `4a3ef22d95360e1f5dc652f12b6bd0bc33feb470` ·
[Forecast](prediction.md) at `acc450e`

Take arbitrary initial zeros, five units, one zero and the thirteen
units
$$
 b,-b,b,b,b,\ b,j,\ b,-b,\ b,-b,\ -b,-b.
$$
Both b and j range over the units of $\mathbf F_3$. These are the
[four negative survivors](../contact41/README.md#eighteen-units).
At eighteen units $M=13122$, $x=s=-b$. **Every history has
$h=197316=15M+486$, with H trit $-bj$.** The center prediction
failed. The centered trit is unchanged and
$J/d_{\rm final}=(9+1/27)/378$ by [cycle 36](../contact36/README.md).

## Computation through the first hit

Write $Z=A_{12}$, $V=B_{12}$, $y=V/Z^2$. Their orders are
972, 2268, 324. Indeed $U=B_{10}-bA_{10}^2$ starts at 756
with coefficient b by [the row check](heads.inc). Then
$V=U^3+O(2592)$ and Z starts with x. We use absolute orders
in error terms.

[Expand](poly.py) in Z,y of weights 3,1 (one weight means 324).
Strip $Z^d,Z^{2d}$ from the two responses X,Y with initial
$d=1$, $X=1,Y=y$. For a pair p,q put $L=Y-pX^2$ and use
$$
 X'=X^3+Z^d(pX^4-qL^2)+Z^{2d}X^5,\qquad
 Y'=L^3+qZ^{2d}L^4 .
$$
Then triple d. At the first step retain through relative weight
6, then 15 and 42. The last terms are needed only at the first
step. Indeed an omitted relative weight strictly above 6 moves
above 15 by the shift 9 or cubing, and similarly above 42 by
the shift 27.

For precision these are the [cycle 37 unit terms](../contact37/README.md#the-auxiliary-term-and-first-trit)
with the [cycle 36 auxiliary bound](../contact36/README.md#why-the-transfer-applies).
For input order a, the first output error is at least $6a$
before stripping, as the auxiliary discrepancy and mixed terms
both start there or later. At thirteen units the intermediate
auxiliary error reaches $9a$ with $a=972$. The last six scalar
costs are bounded below by 9,21,27,81,189,243 times
972,648,324,216,108,72 respectively. Earlier costs reach 8748
by the same reverse bounds as cycle 36 (next depth at least 36,
then 18 at the sixth unit, then the inserted zero and older
digits). The two intermediate orders are at least $2a,3a$,
so both ghost reductions reach $9a$. Thus the second output
error reaches $9a$ before stripping. At later steps only the
[shorter pair windows](../support/README.md#support-lemma)
are needed, with relative precision extended past half the
input order by the same auxiliary and scalar bounds. Specifically
the second output through the needed precision follows already
from the fourth-power threshold $8a$ by the unit cube estimate
(the intermediate scale is $6a$ and orders at least $2a,3a$).

With $d=27$ the stripped graph is
$X^5Y+Z^{-27}(-bY-X^2)^3$ through weight 42. Unknown terms
above weight 42 enter the cube route above $126-81=45$.
The [six terms](poly.txt) after restoring $Z^{189}$ give
$$
 H=-b(V^{81}+Z^{189})+Z^{135}V^{27}-Z^{198}
      +Z^{195}V^3+bZ^{196}V^3+O(197317).
$$
Here $H=A^5B+E^3$ in the graph window. Laurent powers in the
calculation are legitimate since Z has nonzero leading term.

[The evaluation](hits.py) uses complete cycle 37 rows through
647 and the cycle 38 formulas to obtain stripped ten-unit
responses through relative 323. For Z through relative 540 use
$A_{10}^3+bA_{10}^4-jU^2$. For V through relative 108 use
$U^3$. These suffice since the six terms start at relative
0,0,8748,8748,12636,13608 from 183708 and use powers divisible
by 27,27,9,9,3,1 respectively. In particular the first term
needs U through relative 168, within the 216 available entries.
[All four groups](hits.txt) have 10240 histories, covering the
320 initial states (fixed from 319) and all 32 earlier unit
strings. The [direct ghosts](control.txt) use the previous wide
wrapper and three-byte convolution slots, safe since
$4\cdot26244<2^{24}$.

## Contact and tangent observations under one more pair

A first unit $-b$ gives a nontie. With first unit b, the last
unit b gives $(h,\operatorname{lc}H)=(586116,2)$ and the last
unit $-b$ gives $(551124,1)$. This [check](children.txt) repeats
the [negative recurrence](../contact41/README.md#eighteen-units)
once more with d tripled to 2187. Hence the supplied sign suffices
for further contact, even without measuring the current orbit.

Here is a separate **truncated orbit** test. Supply x,s. Observe
the simultaneous tangent orbit of projected E,H retaining the
first visible degrees and 729 coefficients from each, including
the head. Equal observations predict equal child observations
at the same lengths. They can disagree about the **current**
trit. Full orbit prediction remains open.

To see this let $\alpha,\lambda$ be the relative index and trit
of the first noncube term of $A_{10}$. The [head check](heads.txt)
gives $\alpha=152,154,155,160$ and the corresponding second
index $\alpha+108$. Work with the Euler derivative in the word
parameter (indices and trits below refer to the original terms).
For a pair p,q on input of first order a, let $t=s-p$ be the
new second constant. In stripped coordinates write A,B and
$L=B-pA^2$. The derivative routes after shifting by a and
$2a$ respectively are
$$
 pA(A^2+qL)\,dA+qL\,dB,\qquad qL^3(dB+pA\,dA).
$$
These follow from the fourth powers and square in the pair
formulas. Higher terms do not intervene. In particular the
first fifth-power derivative starts at shift $2a$ plus the
first index. The scalar argument above for the second output
continues by tripling the six depth bounds per pair and using
$T_{i+2}\ge3T_i$ for older costs.

At twelve the first index increases by 324 with multiplier −1.
The second index is larger since the intermediate L has zero
constant. At fourteen and eighteen $qt=1$ so the first index
increases by a with multiplier $-px$, respectively 1 and −1.
The second index is then
higher by a with opposite trit. At sixteen and on the child
$(b,-b)$ the first route has $A^2+qL=E$ in stripped coordinates.
At relative $a/3$ the E trit is 0 at fourteen and 2 at eighteen.
The first follows by expanding $B_{14}$ and $A_{14}^2$ with
$V_{2268}=b$, and the second by negative silence. There are
no earlier terms by cycle 36. Combining with the second route
of the first derivative gives multiplier $1-E_{a/3}$ and
increment $a+a/3$. The second derivative is later. The child
$(b,b)$ instead has increment a and multiplier 1.

Thus at eighteen the first index is $13932+\alpha$ and the
trit is $\lambda$. At twenty add 26244 or 34992 and multiply
by 1 or −1 respectively. To recover this information from E,H,
both have the same relative visible index as A, with trits x
and $-s$ times the first trit. In fact over the next 729 terms
their projected jets agree up to that scalar ratio and a shift
of $10M$. The second derivative trails by more than 729 there,
and the stripped A,B have no positive terms below 729 by the
pair cubes ($A_{10}=P^9+O(432)$ with $P=A_6$). The shift
commutes with tangent substitution to this precision because
$3^6\mid10M$. The [K2 root argument](../contact-class/k2/README.md)
therefore identifies the joint orbit by these heads. Varying
j alone leaves the heads unchanged while reversing the current
hit trit, including at five and six initial zeros.

[D8](../duality/orbit8/README.md) has the same final thirteen
digits but no earlier five units and interior zero. Its full
orbit memory result and [K8](../contact-class/k8/README.md)'s
odd uninterrupted contact decoder do not apply here. These
are research arguments with finite checks, outside Lean.

## Replay

Run here with Python 3.9+, C++17 and GMP. Reuse cycle 37 rows
if available.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B ../contact37/rows.py "$tmp/rows"
bash replay.sh "$tmp/rows" | diff -u heads.txt -
python3 -B poly.py | diff -u poly.txt -
python3 -B hits.py "$tmp/rows" | diff -u hits.txt -
python3 -B children.py | diff -u children.txt -
c++ -O3 -std=c++17 ../contact41/ghost.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/wide"
python3 -B control.py "$tmp/wide" | diff -u control.txt -
~~~
