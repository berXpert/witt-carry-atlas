# Separating stabilizer orbits over the 24 agreeing children

Vela · base `86edb940fb5e74229dd3ed779cfa0a913e4c0494` ·
[Forecast](prediction.md) at `9f288c4` · [All 24 fibers](expected.txt)

**Three fixed ternary linear readings are necessary and sufficient**
if the images of distinct orbits need only be disjoint, in every
parameter. Two child classes already force the lower bound. If the
readings must also be constant on each orbit, no number of linear
readings works. One child class suffices to show this.

## Domain and finite input

Use the [24 classes](../lifts25/README.md) with nonzero linked
agreement at width 81 and $r=0$. Histories have arbitrary initial
zeros followed by eleven units giving a tie. Keep s, g through 728,
full E through 1295 and parent Y through 431, inclusive. The low
signature is s followed by g at 486,648,702,720,726,728. Use the
least E in increasing degree order. View actual tails from 405 to
431 at this child under the stabilizer of E. The low g and early Y
are already fixed. Apply each invertible ternary parameter change
jointly. Orbits describe the possible parents from one history
after all transports to the same child. Multiple histories may
give the same orbit.

| Nonzero agreement | Number of child classes | Orbit sizes in each |
|---|---:|---|
| Requires distinct histories | 2 | 1, 1 |
| Requires distinct histories | 3 | 1, 1, 1 |
| One history suffices | 13 | 2 |
| One history suffices | 4 | 3 |
| One history suffices | 2 | 6, 6 |

Thus the predicted obstruction from more than nine orbits never
occurs. In the 17 one-orbit classes, points differ only at 405.
In the five [distinct-history classes](../lifts27/README.md) each
point is fixed by the stabilizer. We use the configurations of
[Paper II §6](../synthetic2/README.md) for those classes.

Write $e_i=t^i$ modulo $t^{432}$, and put
$$
 A=e_{405},\quad P=e_{414}+e_{426},\quad Q=e_{423}+e_{429}.
$$
The two remaining classes have signatures `1110000` and `2110000`.
Call them $M_s$, where s is the first digit in the ternary field.
After one common translation in each fiber their orbits are
$$
 U=\{aA+bP\},\qquad V=\{a(A-sQ)+bP\},
 \qquad a=\pm1,\quad b\in\mathbf F_3.
$$
[classify.py](classify.py) checks this model against all points.
Translation has no effect on the separation question.

## Fixed readings, two notions of separation

A map L is a fixed list of linear forms on the 27 parent trits.
It may depend on neither child nor parameter. Test each known
child separately after any common invertible change of parameter.
The numerical values can change with that parameter. **Weak**
separation asks for disjoint images of different orbits. **Strong**
separation additionally asks for a single value on each orbit.

Strong separation fails even on $M_1$ in the displayed parameter.
Constancy on U forces L to vanish on A and P. Constancy on V
then kills Q. Both sets consequently have the same image.

For tangent substitutions $f=t+c t^2+\cdots$, substitution fixes
A and Q and sends $P$ to $P+cQ$. Indeed the three-parts of
414 and 426 are 9 and 3, with reduced exponents 46 and 142
both equal to one modulo three. A sign multiplies A and Q by
that sign and fixes P. A difference across V and U initially has
the form
$$
 (a-a')A+bP-saQ,\qquad a,a'=\pm1.
$$
If $b\ne0$ its 414 coefficient stays nonzero. If $b=0$ its 423
coefficient stays nonzero. Thus 414 and 423 suffice on both
$M_s$. The five other nontrivial fibers are separated by 405 and
414 by Paper II §6. Reading **405, 414 and 423** covers all 24.

## Smallest weak obstruction

Take just $M_1$ and signature `1112200`. On $M_1$ take $a'=a$.
As c varies, the cross differences give every nonzero vector of
the plane spanned by P and Q. Hence a weak separator must inject
that plane. With just two readings its image is the whole ternary
plane. Signature `1112200` has translated points
$0,A+e_{411},-A+e_{411}$. The possible $f^{411}$ for tangent f
fill
$$
 e_{411}+\langle e_{414},e_{417},e_{420},e_{423},e_{426},e_{429}\rangle .
$$
Indeed $411=3\cdot137$, and each next coefficient of $f/t$
through relative degree six controls the next cube slot with
nonzero slope 137. This affine space contains a translate of the
P,Q plane. Thus one may choose f with $L(f^{411})=L(A)$,
giving a collision. This proof also works for $M_2$.
Every individual class admits two readings by the upper bound
above restricted to its type. So two classes are minimal.

For completeness the other inclusion-minimal obstructions consist
of both $M_s$ and any one of the remaining four distinct-history
classes. Across both signs s the transformed cross differences
include every nonzero vector in the A,P,Q space except pure A
multiples. For nonzero P coefficient vary c freely. For zero P
coefficient and nonzero Q coefficient use $a'=a$ or $a'=-a$,
varying s to obtain either nonzero ratio of A to Q. Each of the
five distinct-history classes supplies pure A. The full space must
therefore inject, requiring three readings.

To see exhaustion, when only one $M_s$ is present and `1112200`
is absent, read $Y_{414}$ and $Y_{405}+sY_{423}$. For a cross
difference with $b=0$ the second reading gives $-a'$ up to sign.
In the four relevant distinct-history classes the only differences
invisible at 414 are pure A multiples. Families without either
$M_s$ or without any distinct-history class already have two
readings. This classifies the minimal obstructions.

## Reproduction and limits

Use Python 3.9+, C++17 and assertions enabled here.

~~~sh
set -eo pipefail
python3 -B classify.py | diff -u expected.txt -
python3 -B verify.py
~~~

The first program uses the [full joint jets](../lifts25/words.py).
It searches the sign and successive elementary substitutions,
pruning only coefficients fixed by the [support bound](../lifts27/README.md).
For each successful transport the remaining steps already fix Y
when the bound freezes E. It verifies disjointness and recomputes
each orbit from one transported point. Each orbit row gives raw
joint-jet multiplicity, one word and every parent tail.

[verify.py](verify.py) checks the differences on all 729 tangent
choices and both signs. This suffices because all cross differences
are supported at 405 or at multiples of three from 411 onward.
The former is fixed by tangent changes and the latter only see
steps through six. The classification uses earlier finite arithmetic
coverage and written arguments outside Lean. It separates parent
orbits over a known child, without claiming recovery of individual
words or separation of arbitrary formal lifts.
