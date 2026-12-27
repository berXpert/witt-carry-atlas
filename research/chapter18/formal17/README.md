# Cycle 17 · Two short inputs for the inner coefficient

[Lean](../../../lean/WittCarryAtlas/Binomial/Inner18.lean) · [Audit](Audit.lean) · [Ghost check](check.py) · [Expected](expected.txt) · [Previous comparison](../bridge16/README.md)

Base `8606d33e198661b2888dc9205a834419e3522918`. Work over
$\mathbf F_3[t]$ with exclusive cutoffs. A noncube term is one
whose degree is prime to three. The coefficient 2 denotes $-1$.

## What remains to be checked outside Lean

Take the fourteen units `21111212211212` with zero or one leading
zero. Write $L$ for their first response and $C$ for their third
difference coordinate, called `auxC` in Lean. The two hypotheses
for the unprefixed word are the leading term of $L$ and a short
interval of vanishing noncube coefficients of $C$. With one initial
zero we additionally need the first noncube term of $L$.

| Initial zeros | Leading term of $L$ | First noncube of $L$ | Noncube slots of $C$ required zero |
|---:|---|---|---|
| 0 | $-t^{3889}$ | follows from the order | $[13122,14099)$ |
| 1 | $-t^{3807}$ | $-t^{3889}$ | $[13122,13853)$ |

The finite integer-ghost check verifies both rows. It asks for
three coordinates only on the fourteen-unit prefix, including the
optional initial zero, and also checks the auxiliary noncube slots
below 13122. The Lean proof obtains the needed lower comparison
from the previous unit theorem. The ghost checks are external
evidence for the hypotheses. No computation of the fifteen-unit
response is an input.

## What Lean proves

`prior_start` derives the thirteen-unit starting data from
[arbitrary list transport](../formal15/README.md), for any number
of initial zeros. Write $D,R$ for those responses. Appending 2
gives $L=R+D^2$. The class of $R$ vanishes below 4130, so
$D^2$ has first noncube term $-t^{3889}$ under the table assumptions.

Append 1 and write $X,W$ for the fifteen-unit responses, $P=X^2$,
$\ell=\operatorname{ord}L$. The [unit updates](../formal13/README.md)
give $X=D^3-D^4+D^5-L^2+O(t^{8748})$.
Squaring $D^2$ shifts its first noncube term by 2916 and reverses
its sign. Thus $X$ has first noncube coefficient $-1$ at 6805 and
$P$ has coefficient $1$ at $6805+4374=11179$.

For $W$ the leading term is $-t^{3\ell}$. The auxiliary hypothesis
implies that $W$ agrees with a cube below $3\ell+2432$. In the
inner comparison $Q=P^2-(W-P)^2=-WP-W^2$, the two possible
contributions to the first noncube degree of $WP$ begin at

$$
3\ell+11179,\qquad (3\ell+2432)+8748=3\ell+11180.
$$

The first wins by one degree. Also $6\ell>3\ell+11179$ so
$W^2$ cannot affect it. The proof uses polynomial representatives
and the product of their cube approximations.

The [matching law](../formal16/README.md) shifts the result by
78732 and negates its coefficient after four final units 1111.
The conditional theorems `no_zero` and `one_zero` conclude

| Initial zeros | First noncube of $Q$ | First noncube of final discrepancy |
|---:|---|---|
| 0 | $t^{22846}$ | $-t^{101578}$ |
| 1 | $t^{22600}$ | $-t^{101332}$ |

The drop of 246 comes from $3(3889-3807)$. This proof concerns the
two specified inputs. It does not establish the finite ghost
hypotheses inside Lean or classify other histories.

## Replay

From `lean/` run

```sh
lake build WittCarryAtlas.Binomial.Inner18
lake env lean ../research/chapter18/formal17/Audit.lean
```

The targeted build passed. All 17 audited declarations reported
only `[propext, Classical.choice, Quot.sound]`.

From the repository root run

```sh
set -eo pipefail
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o lean/.lake/inner17check
python3 -B research/chapter18/formal17/check.py lean/.lake/inner17check | diff -u research/chapter18/formal17/expected.txt -
```
