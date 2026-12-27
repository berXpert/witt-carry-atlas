# Sharp cutoffs for the two parallel-line cases

Vela · base `8606d33e198661b2888dc9205a834419e3522918` ·
[Prediction](prediction.md) at `e05460a` · [Replay](expected.txt)

**Both cases require E through 1244 and Y through 411.**
There is no tradeoff. Every one of the 27 possible parent jets
through 414 occurs in both components. The forecast holds.

| Case | Minimal inclusive cutoffs (E, Y) | Parent alone |
|---|---|---|
| [Triangle P](../triangles16/README.md) | (omitted, 407) or (1217, 405) | Separates all three |
| [Triangle T](../triangles16/README.md) | (1241, 414) | Cannot distinguish 10 and 20 |
| Either line pair | (1244, 411) | Identical projections |

These are cutoffs for identifying the component at the specified
child orbit. They also suffice to reject every other realizable
child orbit of the same low signature. As before, we retain s,
g through 728, child discrepancy $E=sW-X^2$ through at most
1244 and first parent response Y through at most 414. A single
invertible substitution over the ternary field acts on E and Y.
All claims concern these windows.

## Reduction to six points

For either signature `s122100`, $s=1,2$, use the [cycle 15
classification](../fibers15/README.md#parallel-lines-l). The child
representative and two lines of parent representatives are
$$
 V=t^{1215}+t^{1239}+t^{1241},\qquad
 Z_{q,r}=s(t^{324}+t^{378}+t^{396}-t^{402})
           +q t^{411}+r t^{414},
 \qquad q\in\{0,s\},\quad r\in\mathbf F_3.
$$
The third unit digit is $s+q$. The [checker](check.py) verifies
this correspondence on the reconstructed histories. Each history
reaches its entire line under the measured child stabilizer.
The following coefficient arguments apply whenever these six
points and their joint substitutions are the input domain.

Write $E=V(H)$, $Y=Z_{q,r}(H)$ and $H=tU$ with $U(0)=\lambda$.
Then $E_{1215}=E_{1239}=E_{1241}=\lambda$. At 1244 only the
last term contributes, giving $E_{1244}=[t^3]U^{1241}$.
At 411 only 402 and 411 contribute, giving
$Y_{411}=\lambda q-s[t^3]U^{134}$ by Frobenius.
The powers 1241 and 134 differ by $27\cdot41$, so the two
degree-three coefficients differ by the factor $\lambda$. Hence
$$
 \boxed{q=\lambda Y_{411}+s E_{1244}.}
$$

**Two collisions prove sharpness.** At the identity and fixed r,
changing q changes only $Y_{411}$. Next apply $H=t+t^4$ to
$(V,Z_{0,r})$. The new parent equals $Z_{s,r}$ through 414
because only the 402 term contributes a correction, at 411.
The child differs from V only at 1244, where the correction is
$-1$. Thus every lower cutoff in either coordinate fails even
with the full other coordinate.

## The whole parent projection

Write $U=\lambda+c t+d t^2+\cdots$. Through 404 the displayed
early powers of Z are fixed. At 405 their four contributions
are $s\lambda c$ times $1,-1,-1,1$, respectively, summing
to zero. All exponents are multiples of three. At 408 the
coefficient is $-s(c^2-\lambda d)$. Already with $\lambda=1$
and $c=0$ this takes all three values. Corrections of indices
3 and 4, obtained by composing on the right with $t+a t^{j+1}$
for $j=3,4$, first change Y at 411 and 414 respectively with
nonzero multiplier s from the 402 term. Thus the coefficients
408, 411 and 414 are independently free even for a single
starting point. Both lines project onto exactly these 27 jets.
No parent-only test through this precision can decide q, even
on a subset of the observed parent values.

## Individual coefficient costs

Count a query to one E or Y coefficient as one, with the low
signature given. For the promised pair, **three are necessary
and sufficient**, even for adaptive queries in the worst case.
The minimum fixed choices are exactly $Y_{411},E_{1244}$ and one
of $E_{1215},E_{1239},E_{1241}$.

To see necessity use $H=\lambda t-bt^4$, taking $r=0$.
The only variable readings are the three copies of $\lambda$,
$E_{1244}=b$ and $Y_{411}=\lambda(q-sb)$. At the single input
$(q,\lambda,b)=(0,1,2)$ compare the three alternatives
$(s,1,2),(s,1,0),(s,-1,2)$. Their differences from the input
are exactly the three disjoint groups of readings in the minimum
choices above. Any correct decision path on this input has to
hit each group.

**If membership must also be tested, four queries suffice and
are necessary.** Among the nine child orbits of each low signature,
require $E_{1217}=0$ and $E_{1241}\ne0$. In the canonical list
all exponents through 1241 are multiples of three except the
1217 term in one competing orbit and 1241 in the target. Cubes
stay cubes, so the first test removes that competitor and the
second identifies the target and its sign. Now read $Y_{411}$
and $E_{1244}$.

For the lower bound consider $(q,\lambda,b)=(0,1,0)$.
The inputs $(s,1,0)$ and $(s,1,1)$ force $Y_{411}$ and
$E_{1244}$ separately. Three outside witnesses in
[expected.txt](expected.txt) agree on both readings. The first
two difference sets intersect only at $E_{1239}$ and $E_{1241}$,
and the third witness agrees on those as well. No single extra
query can reject all three on this input's decision path.

## Coverage and replay

[check.py](check.py) uses the [degree-164 reconstruction](../fibers14/README.md)
and [joint transport](../fibers13/README.md) to recover all
18 child orbits under the two signatures. All-length word coverage
inherits the earlier source and finite-row arguments. This work
is outside Lean.

For the six points per sign the checker runs both linear signs
and all corrections of indices 1 through 4, giving 162 trials
per point. Later corrections are inert in both windows since the
first possible shift of exponent i at index j is $3^{v_3(i)}j$.
The output lists signature sign, sparse child, parent count,
the disjoint mandatory groups and three outside witnesses.
Each witness starts from the least canonical parent, then applies
the indicated pairs of correction index and trit in order.
The final column lists all differences from the reference input.

From this directory run Python 3.9+ with assertions and C++17.
The first command drops the zero-state diagnostic. The optional
second uses the [degree-758 export](../lift10/README.md) at
`$rows`. Both gave the same output.

~~~sh
set -eo pipefail
python3 -B check.py | tail -n +2 | diff -u expected.txt -
python3 -B check.py "$rows" | diff -u expected.txt -
~~~
