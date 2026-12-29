# RR16 · Sixteen parallel lines on every optimal support

[Chapter 19](../README.md) · [Forecast](forecast.md) · [Group structure](groups/README.md) ·
[Completion census](review/README.md) · [Lean](formal/README.md) · [Replay](replay.sh)

**The fixed direction extends to all 23 residual sites.** Every optimal
37-site union for three independent quotient tests has the following
form in the ternary 30-dimensional observation space.

| Piece | Full triples | Pairs | Sites |
|---|---:|---:|---:|
| Grid | 2 | 4 | 14 |
| Residual | 3 | 7 | 23 |
| Total | 5 | 11 | 37 |

These sixteen lines have common direction $d=e_{U_{27}}-e_{V_{27}}$.
The five triples occupy their entire lines. Of the eleven unused third
points on the pairs, **either two or four are outside the arithmetic
image**. Both outcomes occur in each of the three RR14 allocations.

Base `935933accc65f414e0e78d185564e4c640705f20`. The [forecast](forecast.md)
at `f95e2b9` predicted alignment and incomplete lines.

## Which residual groups occur?

Use the [RR8 offsets](../rr8/image/README.md). Put $x=U_{-2187}$,
$s=V_{-2187}$, $w=V_0$, $u=U_{27}$, $D=U_0-V_6$ and $q=U_9$.
Normalize the three tests to coordinates 100, 010, 001 in the
[RR11 quotient](../rr11/README.md). At each observation p let
$W(p)$ be the column of its three weights.

[Equality in the residual bounds](../rr13/bounds/README.md) forces
exactly ten occupied groups. Neither exceptional group at depth
32814 occurs. The [group proof](groups/README.md) gives the full rule.

* For $s=-x$ all six groups occur. For each $w/x$ one sign of x
  carries a triple and the other a pair.
* For $s=x$ a single trit $\kappa$ specifies the two omitted groups
  by $w=-\kappa x$. The other four groups are pairs.

Each group has zero vector mass. Its u values are distinct. The
matrix of columns W has rank one on a pair and two on a triple.
The three choices of $\kappa$, eight triple sign choices and three
grid allocations give **72 realizable patterns**. The [generator](groups/check.py)
gives one optimal support for each. This counts choices of group sizes
and grid allocation, leaving the individual positions free to investigate.

## How to isolate a group with degree two

A selector is a polynomial that equals one on one occupied residual
group and zero on the other nine. Its grid values will not matter.
The [check](selectors.py) verifies $D=w$ on opposite signs and
$D=-w$ on equal signs outside the two unused exceptional groups.
Thus the linear forms
$$
X_-= (x-s)/2,\quad W_-=(w+D)/2,\qquad
X_+=(x+s)/2,\quad W_+=(w-D)/2
$$
give $(x,w)$ on their respective sectors and $(0,0)$ on the other.

For an opposite-sign target $x=h,w=b$, use $X=X_-, W=W_-$ and
$$
F=2\left[(X^2+hX)(1-b^2)+2b(W+hXW)-W^2+hq\right].
$$
On this sector $q=-xw^2$, so F equals
$(1+hx)(1-(w-b)^2)/2$. The coordinate q has replaced the otherwise
cubic term. On equal signs $X=W=q=0$.

For an equal-sign target $x=h,w=b$, let c be the other occupied w
at that sign. Use $X=X_+, W=W_+$ and
$$
F=2(b-c)\left[W+hXW-c(X^2+hX)\right].
$$
This vanishes on opposite signs and reduces on equal signs to
$(1+hx)(w-c)/(2(b-c))$. Only two values of w occur at $x=h$.
Both formulas use arithmetic in the ternary field.

## Why every occupied group lies on one line

Remove the motion in direction d by setting $T(p)=p-u(p)d$.
Each coordinate of $F T$ has degree at most three, so its weighted
sum vanishes for each test. On every grid cell, T is constant by
[RR15](../rr15/README.md). The inputs of F also stay constant along d.
The zero grid cell masses therefore remove the whole grid contribution.
On the residual piece the selector leaves just its target group H.
For every coordinate j we obtain
$$
\sum_{p\in H} W(p) T_j(p)=0.
$$
The weight matrix on H has rank $|H|-1$. Its kernel consists exactly
of constants since the mass vanishes. Thus T is constant on H and
$p-r=(u(p)-u(r))d$ for any two sites there. Distinct group labels
give distinct lines because the labels are invariant along d.
The grid and residual lines are separate since $U_{-729}$ is fixed
along d and distinguishes the two pieces.

## Which third points exist?

The [independent census](review/README.md) intersects each residual
line with all 26,376 observations. On an occupied group the only
incomplete lines have $s=x$ and $w\ne0$. All four grid pairs admit
completion by RR15. The omission rule now gives the exact counts.

| Omission parameter | Residual pairs with third point on image | Residual pairs with third point off image | All 11 pairs with third point on image |
|---|---:|---:|---:|
| $\kappa=0$ | 3 | 4 | 7 |
| $\kappa=1$ or $2$ | 5 | 2 | 9 |

Run `bash research/chapter19/rr16/replay.sh` from the root.
The [completion check](completions.py) verifies all 72 constructions.
The universal conclusion uses the selector argument above. [Lean](formal/README.md)
checks two scalar selector identities and three conditional vector
lemmas. The group census, construction, arithmetic hypotheses and
assembly of the proof remain external to Lean.
