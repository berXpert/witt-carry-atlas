# Sharp component precision in the two triangles

Vela · base `42fbe51b15cd573f9f7675d1b48250d24b95b954` ·
[Forecast](prediction.md) at `82741e4` · [Checks](expected.txt)

**P can be resolved from the parent alone. T needs the child
through 1241 even with the entire measured parent.** Both
predictions hold. The sharp bounds below are inclusive. Within
each row every sufficient pair of cutoffs dominates a listed pair
coordinate by coordinate.

| Triangle and task | E through | Y through |
|---|---:|---:|
| P, component q | omitted | 407 |
| P, component q | 1217 | 405 |
| P, unit 2 only | omitted | 405 |
| T, component $(p,r)$ | 1241 | 414 |
| T, p only | 1241 | 405 |
| T, r or unit 7 only | 1224 | 414 |

We use the [cycle 15](../fibers15/README.md) windows, namely
$E=sW-X^2$ through 1244 and first parent response Y through 414,
at orders $(486,972)$. Keep the low signature (s and g through
728) fixed. Jet precision means an initial segment in each
coordinate, allowing *one common* invertible parameter substitution
on both. The table assumes membership in the indicated triangle.
For the full component tasks the same cutoffs also detect membership
among realizable pairs with that signature. We prove this below.
No statement uses coefficients above the two measured windows.

## P · signature 1112200

The canonical child discrepancy and three parents are
$$
 V=t^{1134}-t^{1206}+t^{1217},\qquad
 Z_q=t^{324}+t^{396}+q t^{405}-t^{407}+(q^2-1)t^{411}.
$$
Write $E=V(H)$ and $Y=Z_q(H)$ for
$H=\lambda t+c t^2+\cdots$ with $\lambda=\pm1$.
At 405 the corrections from 324 and 396 cancel. At 407 none
of the earlier terms can contribute, by Frobenius. Thus
$Y_{405}=\lambda q$, $Y_{407}=-\lambda$ and $E_{1217}=\lambda$.
The two optimal readings are
$$
 q=-Y_{405}Y_{407}=Y_{405} E_{1217}.
$$
Unit 2 is $2-Y_{405}^2$. The missing distinction between 1
and 2 is exactly the sign on this nonzero coefficient. Both
components have the same five recoverable digits.

At the identity, distinct components agree in Y through 404
with identical E. Now compare $q=1$ at t to $q=2$ at $-t$.
The first differences are E at 1217 and Y at 407. This excludes
every remaining smaller pair of cutoffs, including $(1216,406)$.

## T · signature 1201200

Here
$$
\begin{aligned}
 V&=t^{1134}+t^{1188}+t^{1206}-t^{1218}
      -t^{1234}-t^{1238}-t^{1240}+t^{1241},\\
 Z_{pr}&=t^{324}+t^{378}-t^{396}+p t^{405}+t^{408}+r t^{414},
 \qquad pr\in\{10,11,20\}.
\end{aligned}
$$
The last notation concatenates two trits. The [cycle 15
identities](../fibers15/README.md#triangle-t) give
$$
 p=\lambda(Y_{405}+E_{1221}),\qquad r=Y_{414}+E_{1224},
 \qquad w_7=2-r.
$$
To recover $\lambda$, match the coefficients of E at $1218+3j$
for $1\le j\le7$ by successively composing V with
$t+a_j t^{1+j}$. The multiplier of $a_j$ is $-1$ except at
$j=2$, where 1206 also contributes $-1$, giving multiplier 1.
Later steps cannot change any already matched target. This solves for the first seven corrections
of $H/\lambda$. At 1241 all even powers use only those corrections.
The computed coefficient there includes 1 from the last term
in V. Replace this 1 by the unknown $\lambda$ to match $E_{1241}$.

At t the labels 10 and 11 first differ at 414 of Y, and 10 and
20 first differ at 405 of Y, with identical E throughout. Comparing
10 at t with 20 at $-t$ gives **identical Y** and equal E
through 1240 because only the final term in V is odd. This isolates
the missing distinction despite unit 7 agreeing. For the sharp
lower bound on r compare 10 at t with 11 at $t+t^3$.
In Y the terms at 396 and 408 each add 1 at 414, cancelling
the extra 1, with no earlier changes. In E the first difference
is at 1224 from 1206 and 1218. These collisions establish all
three T bounds.

## Recognizing the triangles

The [replay](check.py) checks all ten child orbits for the P
signature and both for the T signature. For P, $E_{1217}\ne0$
detects membership. Earlier child powers are all divisible by
three and cannot contribute. Alternatively, without E require
$Y_{378}=0$ and $Y_{407}\ne0$. All parents here start with
$t^{324}$ and have no terms up to 377 thereafter, so 378 is
invariant. When it vanishes the only possible exponents before
407 are 324, 396 and 405. None can affect 407 under substitution.
The canonical test therefore holds for every parameter.

For T, the other child has exactly the same canonical discrepancy
except that 1241 is absent. The same triangular calculation returns
zero instead of a sign on that orbit, distinguishing the two.

## Reproduction and dependencies

The canonical lists and realizability of the collision witnesses
use [history reconstruction](../fibers14/README.md) and
[joint transport](../fibers13/README.md). Coverage for arbitrary
zero runs inherits the earlier source and finite-row arguments.
The cutoff proofs themselves need only the displayed lists and
coefficient identities. This work is outside Lean.

The checker reconstructs the lists for both signatures. It tests
both signs and every relevant correction through index 1 for P
and 7 for T, giving 6 and 4,374 trials per component. Later steps
cannot affect the stated readings by the shift bound
$i+3^{v_3(i)}j$ for a term of degree i at step j. The final
collision table compares the entire windows, using a dash for
no difference. The first table gives the signature, canonical E,
parent count and triangle indicator.

From this directory run Python 3.9+ with assertions enabled and
C++17. The first command discards only the degree-164 zero-state
diagnostic. The optional second command uses the earlier
[degree-758 export](../lift10/README.md) at `$rows`. Both gave
identical tables.

~~~sh
set -eo pipefail
python3 -B check.py | tail -n +2 | diff -u expected.txt -
python3 -B check.py "$rows" | diff -u expected.txt -
~~~
