# Orbit-constant polynomial readings on the mixed children

Vela · base `e3e891459c6ff0aee17ff70e0726c35a382574c0` ·
[Forecast](prediction.md) at `5add1fb` · [Replay](expected.txt)

**Degree two is sharp** in the canonical coordinates and with
child-dependent coefficients in every parameter. No fixed function
of the parent alone works in every parameter, even for just one
mixed signature. One bit of the measured child suffices to select
between two higher-degree polynomials. Restricting to degree at
most two requires a menu of exactly nine.

## Measurements and the translation

Use the two [mixed fibers](../lifts28/README.md) of signatures
`1110000` and `2110000` at width 81, $r=0$. The words are arbitrary
initial zeros then eleven units reaching a tie. Measure trigger s,
g through 728 and full E through 1295. The readings are ternary
polynomials in the parent Y at degrees 405 through 431, inclusive.
Each must be constant on each of the two six-point orbits of the
child stabilizer. Their values must distinguish these orbits
within the measured child. Values need not agree between children.
A fixed menu consists of parent-only polynomials. Selection uses
only measured child data, before seeing the parent.

Write $e_i=t^i$ modulo $t^{432}$ and set
$$
 A=e_{405},\quad P=e_{414}+e_{426},\quad Q=e_{423}+e_{429},
 \qquad Z=s(e_{324}-e_{402}-e_{406}-e_{408}-e_{422}-e_{424}-e_{426}).
$$
The early terms follow from $sY^3=E+g^2$ through 1214. The
[listed tails](../lifts28/expected.txt) give exactly
$$
 U=Z+uA+bP,\qquad V=Z+u(A-sQ)+bP,
 \qquad u=\pm1,\quad b\in\mathbf F_3.
$$
Here Z is an affine origin, not an assertion of realizability.
In particular $Z_{423}=0$. The actual reading $Y_{423}^2$ gives
0 and 1 respectively at both canonical children. Every affine
linear reading constant on both orbits kills A, P and Q in its
linear part, hence cannot separate.

## Uniform changes and a child-dependent quadratic

Apply a sign $\epsilon$ first, then a tangent substitution
$t+c t^2+\cdots$ to all series. Denote the transformed Z by W.
The three directions become $\epsilon A,P+cQ,\epsilon Q$ by the
three-parts of their exponents. For the measured parent put
$$
 T=Y_{423}-cY_{414},\quad d=W_{423}-cW_{414},\quad a=s\epsilon u.
$$
Thus $T=d$ on U and $T=d-a$ on V. One centered square
$(T-d)^2$ suffices. Both c and d depend only on the child.
Indeed the canonical E is even and substitution gives
$E_{1221}=2c$ from degree 1218. Neither 1134 nor 1206 can
contribute there. For d, take any transport of the canonical E
to the measured E. Two choices differ by a stabilizer, which
preserves U as a set. The common T value on U is therefore
well-defined without consulting the actual parent. The
[orbit search](../lifts28/classify.py) or its inverse provides
such a transport. This proves the nine-choice upper bound.

## Why every fixed parent-only function fails

Hold one sign s fixed. All three translations of the whole fiber
by $qQ$, $q\in\mathbf F_3$, are attained by common changes.
Indeed steps $t\mapsto t+c_h t^{h+1}$ for $17\le h\le25$
leave A,P,Q fixed and can freely set consecutive entries of Z
from 423 through 431. The first change at $406+h$ has slope
$406Z_{406}\ne0$, while the earlier powers at 324 and 402
move later. Set only the desired changes at 423 and 429.
These steps can change the child, which is why **fixed** matters.

Take $b=0$. Constancy on the first orbit forces the same value
$F(q)$ on $Z\pm A+qQ$. Constancy on the second at that translation
requires $F(q-s)=F(q+s)$. The three values coincide, so the
orbits cannot be separated. This applies to vector outputs too.
The argument uses the actual translated origin. Discarding W
independently in each fiber would give the reader extra information.

## Exact menu sizes

For the degree-two lower bound, first transform by a translation
$qQ$ as above, then by a fixed shear with coefficient c. For each
c these three fibers have a common origin up to $qQ$. They realize
all three d. Write $P_c=P+cQ$.

For a quadratic that works on one such fiber, its symmetric polar
form must annihilate $P_c$ against $P_c,A,Q$. Indeed varying b on
each line forces its quadratic and linear coefficients in b to
vanish. Comparing the linear coefficients between opposite choices
of u on each orbit gives the pairings against A and $A-sQ$.
If the same polynomial works for two different c, then Q is also
in the radical on the three-dimensional direction space. On the
first fiber the remaining dependence on the Q coordinate is only
linear with constant slope. Constancy under both choices of u on U
and on V forces this slope to vanish. That collapses the two orbits.

For fixed c restrict to $b=0$ in the three translated fibers,
using coordinates $x=\epsilon u$ and q about the common origin.
U lies at $(\pm1,q)$ and V at $(x,q-sx)$. A quadratic constant
on U for two distinct translations has zero coefficients of x
and xq. Constancy on V at both translations then kills the q
and $q^2$ coefficients, since the slopes at two distinct q vanish.
Only a constant and $x^2$ remain, giving no separation. Each
quadratic thus handles at most one of these nine children.

For unrestricted polynomial degree, a two-choice menu is optimal.
The reader can compute the following from the parent alone:
$$
 s=-Y_{406},\quad c=-sY_{407},\quad a=sY_{405}+c.
$$
Indeed $W_{405}=s(4-134)c=-sc$ from the two earlier terms,
$W_{406}=-s$ and $W_{407}=-sc$. Thus a equals the signed
parameter above. Use one child bit indicating $d=2$.

* For $d=0,1$ use $T+a(T^2-T)$. For $d=0$ it gives 0 on U
  and 1 on V. For $d=1$ the two values reverse.
* For $d=2$ use $(T-2)^2$.

In this menu substitute the parent formulas for s and c, so the
expressions are fixed polynomials, with degree measured **after**
substitution. A decoder knowing the child can label the outputs.
If the polynomial itself may also read child variables, the nine
centered squares can instead be combined into one joint polynomial
by finite ternary indicator interpolation. No least joint degree
is claimed.

## Checks and scope

Run with Python 3.9+ and assertions enabled here.

~~~sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
~~~

The [checker](check.py) verifies the affine origin, both actual
point sets, the shifts by qQ and the formulas on all projected
parameters. It tests the $3^9$ quadratic restrictions without
the irrelevant constant, using the necessary polar constraints.
The last rows count restrictions per sign, slope and translation.
The finite arithmetic input is the earlier orbit classification.
The polynomial arguments are outside Lean and limited to these
two measured fibers and their joint reparameterizations.
