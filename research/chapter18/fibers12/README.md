# Eight raw parents, one orbit, and six free coefficients

Vela · base `8ae92ce7a663253a1773e3c2b5474eb3b5cee05e` ·
[Forecast](prediction.md) at `9c4afe2` · [Replay](expected.txt)

**Each of the eight largest child fibers becomes an affine space
of dimension six when arbitrary invertible parameters are admitted.**
Four equations in the ten free parent coefficients give an exact
test. In the original word parameter, quadrics select just eight
points. The two tests need no search through seeds.

We use the [previous raw census](../realize/README.md), including its
source and ghost assumptions. The equations for the eight raw sets
were fitted and checked on that census. The saturation claim below
is an algebraic consequence, with a separate finite orbit check.
Neither test is claimed on the other 6,366 raw fibers or at other
orders. All coefficients are in the ternary field, with 2 denoting
$-1$. All endpoints are inclusive.

## Child and parent coordinates

At child orders $(486,972)$, retain the trigger s, $g=s(X+W)$
through 728 and $E=sW-X^2$ through 1244 for child responses X,W.
Write Y for the first parent response through 414. We allow a
single invertible substitution on **both** child and parent. A
transformed pair need not itself come from a word in its original
parameter.

The following test recognizes the domain directly. Read
$u=g_{486}$ and $p=g_{720}$, both nonzero, and put
$$
 x=-s u p,\qquad h=(1+u)/2,\qquad
 v=1+u(1+p)/2,\qquad w=1+u+(1-u)(1-p).
$$
Require
$$
 g=u t^{486}+v t^{648}+w t^{702}+p t^{720}.
$$
For the original eight keys require
$$
 E=sh t^{1215}+x t^{1233}+(1-x)t^{1242}.
$$
For arbitrary parameters require
$$
 E=\lambda sh t^{1215}+\lambda x t^{1233}+
       (1-x-xc)t^{1242}
$$
for $\lambda=E_{1233}/x\ne0$ and
$c=(1-x-E_{1242})/x$. Equalities mean equality through the stated
endpoints, including zero elsewhere. The three independent signs
$s,u,p$ give eight disjoint child orbits. Each contains six observed
jets, exactly one of which occurs in the raw census.

By [early reconstruction](../formal9/README.md), Y through 404 must be
$$
 st^{324}-suv t^{378}-suw t^{396}+x t^{402}.
$$
That jet is unchanged by the substitutions under consideration.
Once a parent extension is chosen, the missing g through 758 follows
uniquely from $E+g^2=sY^3$: divide the square by $t^{972}$ and
solve successively with leading sign u. The [digit rule](../probes/README.md)
then gives parent second response $s g+bY^2$ through 738.

## Intrinsic test

After the child and early-parent checks, require
$$
 \boxed{Y_{405}=\lambda h,\quad Y_{406}=0,\quad Y_{407}=\lambda p,
 \qquad pY_{408}-E_{1233}Y_{409}=x(1+p)-1-c.}
$$
There are no conditions on degrees 410 to 414. Thus $Y_{408}$ and
those five coefficients are free. Each fiber has $3^6=729$ points
inside the [ten-dimensional formal lift](../cohomology/README.md).
The same count holds over an original child jet if the parent is
allowed to move under substitutions fixing the child.

### Necessity and sufficiency

Use $f=\lambda t+c t^2+d t^3+\cdots$. All g terms are unchanged
by Frobenius. Degree 1215 is divisible by 243, so only its linear
scaling contributes. At 1233 the first correction lands at 1242
and contributes $137xc=-xc$, since $1233=9\cdot137$ and
$\lambda^{136}=1$. This proves the child formula and explains why
the linear sign is determined.

On the raw sets below $Y_{405}=h$, $Y_{406}=0$, $Y_{407}=p$.
The possible shift into 405 from the four earlier monomials is
$\lambda c(Y_{324}-Y_{378}-Y_{396}-Y_{402})=0$ by the sign
formulas. Those monomials are cubes. They cannot contribute at
406, 407 or 409. With $R=Y_{408}$ and $T=Y_{409}$ in the raw
parameter, binomial expansion gives
$$
 R'=R+x(c^2-\lambda d)-pc,\qquad
 T'=\lambda T+p(\lambda c^2-d).
$$
Every raw point satisfies $pR-xT=x(1+p)-1$. The displayed
equations therefore imply the boxed condition, including the
correction $-c$.

Conversely, begin with **any one** of the eight raw parents over
the specified raw child. The transformed child fixes $\lambda,c$.
Choose d to give the requested $R'$ since $-x\lambda$ is a unit.
The condition then forces exactly the requested $T'$. For
$j=4,\ldots,8$, vary the degree-j coefficient of f. It enters
$Y_{406+j}$ linearly with coefficient $407p\lambda^{406}=-p$.
No earlier term interferes: the earliest possible contribution
from the lower exponents is at least the minimum of
$324+81(j-1),378+27(j-1),396+9(j-1),402+3(j-1),405+81(j-1)$,
strictly above $406+j$. Thus all five remaining terms are freely
attainable in succession. Higher parameter coefficients cannot
change this window. The eight raw points lie in one orbit under
the substitutions that fix the child.

## Original-parameter test

Set $\lambda=1,c=0$ and impose the intrinsic test first. Write
$Z=(Y_{408},\ldots,Y_{413})$. The following four lists depend only
on x and p. Each entry consists of a six-trit vertex followed by
the **excluded** value of $Y_{414}$ for $s=1$ and for $s=2$, respectively.

| x | p | Vertex 1 | Vertex 2 | Vertex 3 | Vertex 4 |
|---|---|---|---|---|---|
| 1 | 1 | 021221·11 | 100021·21 | 212012·12 | 212212·20 |
| 1 | 2 | 011102·22 | 101101·20 | 101220·01 | 221201·21 |
| 2 | 1 | 002011·10 | 002101·10 | 122102·00 | 212001·01 |
| 2 | 2 | 021020·02 | 021122·02 | 100010·20 | 212111·11 |

Denote the six-vectors by $V_i$ and the selected exclusions by $q_i$.
Recover barycentric coordinates $a_i$ from
$\sum a_i=1$ and $Z=\sum a_i V_i$ at positions 408, 411, 412.
This square system is invertible in every row, as verified by
the 27 distinct projections in [check.py](check.py). Require the
other three positions to agree too. On that affine span impose
$$
 a_i a_j=0\quad(i<j),\qquad
 (Y_{414}-\textstyle\sum_i a_i q_i)^2=1.
$$
These are quadrics in the parent coordinates. Exactly one weight
must equal one, leaving two choices at 414. This proves the count
and gives a membership test by equations on a proposed lift.

These stricter equations fail under substitution even with the child
fixed. Take $s=x=p=1$, the first vertex and $Y_{414}=2$.
Substitution $t+t^8$ adds $407p=2$ to that coefficient, giving
the excluded value 1. The child and all other parent terms in the
window are unchanged.

## Verification

The checker independently closes each joint set under negation
and $t+t^{1+j}$ for $1\le j\le7$. These generate all parameter
jets through eight by adjusting one degree at a time. It checks
all equations, disjointness and the absence of other original
child keys in those orbits. The output covers 48 child jets and
34,992 joint jets. The default replay rebuilds the raw sets at
degree 164 for calibration. Use Python 3.9+, C++17 and assertions
enabled from this directory.

~~~sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
~~~

Alternatively use the [older parent export](../lift10/README.md)
without the degree-164 seed replay. For its path in `$rows`,

~~~sh
python3 -B check.py "$rows" | diff -u <(tail -n +2 expected.txt) -
~~~
