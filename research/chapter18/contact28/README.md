# The five-unit source of the lost winners

Cycle 28 · base `86edb940fb5e74229dd3ed779cfa0a913e4c0494` · [Forecast](prediction.md) `f8b42ed` · [Replay](expected.txt)

Take z initial zeros followed by nine units and N further unit pairs
as in [cycle 27](../contact27/README.md), in the original parameter.
The changes at normalized offsets 18 and 36 come from the same
two five-unit trits carried by the **second** Frobenius power.
The two lowest contributions from the nine-unit rows cancel
identically through 51.

## A calculation on the ten lost paths

All ten lost base words at N = 6,7,8 start with `122111` followed
by b,c,d with $d=-c$. Write A,B for the stripped responses at
five units, X,Y at seven, P,Q at nine. Their scales are 9,27,81.
Use $\Delta$ for the value at any positive z minus its value at
zero. [The finite input](transport.py) at `12211` is
$$
 A=-1+O(t^{11}),\quad B=1+O(t^9),\qquad
 \Delta A=-t^{11}-t^{13}+O(t^{15}),\quad
 \Delta B=O(t^{15}).
$$
Set $D=B-A^2$. Then $D=O(t^9)$ and $\Delta D=-\Delta A$
through 14. The [pair windows](../realize/README.md#two-unit-steps)
give
$$
 X=A^3+t^{18}(A^4-bD^2)+t^{36}A^5,\qquad
 Y=D^3+bt^{36}D^4
 \pmod{t^{54}} .
$$
Consequently $\Delta X=t^{29}+t^{31}$ through 32 and
$\Delta Y=t^{33}+t^{39}$ through 44. In particular
$\Delta Y_{27+3i}=\Delta X_{27+i}$ for $0\le i\le5$.

Now center differences at the corresponding scales. Write
$x=t^{-27}\Delta X$, $y=t^{-27}\Delta Y$,
$p=t^{-81}\Delta P$, $q=t^{-81}\Delta Q$ and $F(u)=u^3$.
The next pair yields
$$
 p=Fx+cx+y\pmod{t^{18}},\qquad
 q=F(y-cx)\pmod{t^{52}}.
$$
Indeed $X=-1+O(t^{18})$, $Y=O(t^{27})$. The change in
$H=Y-cX^2$ through degree 44 is $\Delta Y-c\Delta X$.
In $P=X^3+t^{54}(cX^4-dH^2)+O(t^{108})$ the shifted
change is $-c\Delta X-dc\Delta H=c\Delta X+\Delta Y$
before shifting. In Q the shifted fourth power at 108 has
unchanged coefficients through 132. Thus
$$
 Fp+q=F(Fx-y)=0\pmod{t^{52}},\qquad
 p=c(t^2+t^4)\pmod{t^6}.
$$
The first equality uses $y=Fx$ through 17, including vanishing
away from multiples of three.

Let U,V be the primitive reverse polynomials of cycle 27.
[The check](transport.py) verifies $U_0=0$, $U_1=V_0$ and
$U_2-V_1=1$ on the ten words. Nonlinear corrections here are
independent of z by the sparse support argument there. Hence
$$
 \Delta C=U(F)p+V(F)q=F^2p=c(t^{18}+t^{36})\pmod{t^{52}},
$$
since $F^3p$ starts at 54. The variable in this last formula
measures normalized offsets. The [insertion proof](../contact25/README.md#the-remaining-paths-and-the-positive-comparison)
transports the changes strictly below 51 from lengths 7 and 8.
This uses the previous response and free-tail hypotheses.

## Which five-unit coefficients suffice?

Here subscripts on measurements are **absolute** degrees. The
[coordinate search](probes.py) concerns the first nonnegative
graph hit through 51 including its trit, using a separate symbol
for silence. The continuation is known.

* Given the five units, the pair $A_{29},A_{30}$ distinguishes
  z = 0 from z positive for all 32 prefixes. This bit determines
  the hit by the calculation below. Among the 54 coordinates
  $A_{18..44},B_{36..62}$ no single coordinate determines all
  these hits. Exactly 12 pairs do. Through 29 the two zero
  choices for `11111` still agree.
* Without the five units, the 64 labels (five units and the bit)
  give 60 different A prefixes through 32 and 64 through 33.
  The seven degrees 18,26,27,28,30,31,33 suffice. Seven is
  minimal for recovering the **label** among coordinates through
  33. This stronger task also determines the applicable reverse
  paths. No minimality for linear combinations is claimed.

The complete state through degree 33 stabilizes at z = 12 and
these measured prefixes stabilize at one. For the lower bounds
form a set of differing coordinates for each pair with unequal
targets. A successful list must intersect every such set. The
script enumerates lists by increasing size. It uses the full
degree-62 states to certify the lookup. These smaller readings
do not replace the derivative proof or recover the whole series.

## Outside negative silence

[The comparison](compare.py) retains the two-loss reverse paths
with zero first constant at N = 6,7,8, including all 6,688 paths
previously removed by the negative test. Their **actual** first
graph hit is negative and independent of z by
[sparse support](../support/README.md#initial-zeros-and-coverage).
The following table instead starts at offset zero and stops at 51.
The projection proof uses the row valuation and sparse errors,
neither of which requires negative silence.

| Paths | Unchanged | Only trit changes | Offset or silence changes |
|---|---:|---:|---:|
| Pass negative test | 1,152 | 176 | 176 |
| Fail negative test | 3,728 | 1,077 | 1,883 |

The forecast of later changes fails for this observation. All
8,192 readings stabilize at one. For 21 rejected paths at least
one reading is silent through 51. We leave later nonnegative
terms there undetermined. In the output the key gives N, negative
silence, last offset change, last change including trit, and
whether silence through 51 occurred. The sentinel is (52,0).
This comparison excludes other reverse rows and interior zeros.

## Replay

Use Python 3.9+ with assertions enabled in this directory.

~~~sh
set -eo pipefail
python3 -B transport.py
python3 -B probes.py | diff -u expected.txt -
~~~
