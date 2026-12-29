# RR18 · Simultaneous omissions on the seven residual pairs

[Chapter 19](../README.md) · [Forecast](forecast.md) · [Projection](bounds/README.md) ·
[Classification](classify.py) · [Witnesses](construct.py) · [Audit](review/README.md) ·
[Lean](formal/README.md)

**Exactly 40,824 different residual supports occur.** Each extends to
all three grid allocations. The seven omissions have three independent
ternary choices when $\kappa=0$ and four otherwise.

| $\kappa$ | RR17 cases | Tuples allowed by site availability per case | Realizable per case | Distinct residual supports |
|---|---:|---:|---:|---:|
| 0 | 648 | 27 | 27 | 5,832 |
| 1 | 648 | 243 | 81 | 17,496 |
| 2 | 648 | 243 | 81 | 17,496 |

Of 332,424 case–tuple combinations, 122,472 occur and 209,952 are
excluded. We construct one full 37-site witness per realizable
combination. Counting every possible grid extension is a separate problem.

Base `d7d4c69cf3b5b85a6b898c829702b8c7ad4ccece`. The [forecast](forecast.md)
at `08788a8` underestimated the counts. Its prediction that the RR17
transports preserve the counts was correct.

## The rule

A pair lies on a ternary line in the [RR15 direction](../rr15/README.md).
Write r for the missing value of $u=U_{27}$, whether or not that site
belongs to the arithmetic image. Use $x=U_{-2187}$, $s=V_{-2187}$,
$w=V_0$ and $h=w/x$. The [RR16 parameter](../rr16/groups/README.md)
$\kappa$ excludes $h=-\kappa$ at equal signs. The [RR17 trit](../rr17/README.md)
$\ell$ gives $u+V_{27}=x\ell$ there.

* **Opposite signs.** For each of the three h values one group is
  a triple and its opposite group a pair. Choose the pair's r freely
  and independently.
* **Equal signs with nonzero w.** The missing point is outside the
  image and $r=-x(1+\ell)$. This fixes four omissions if $\kappa=0$
  and two otherwise.
* **Equal signs with zero w.** These two pairs occur only for
  $\kappa\ne0$. Choose one trit j. Their omissions must be $r=xj$.

For example at $\kappa=1$, $\ell=0$, the equal-sign groups have
$h=0,1$. At $h=1$ the omissions in sign order $+,-$ are $(2,1)$.
At $h=0$ they may be $(0,0),(1,2)$ or $(2,1)$. Each possibility
allows all 27 choices at opposite signs.

## Necessity without fixing the grid

Write m and n for the vector first and second moments in u of the
three normalized rows. On a pair $n=-rm$ by zero mass.
The [projection proof](bounds/README.md) checks all 61 directions
of the unrestricted residual projection. At each sector the difference
of second moments between the two signs is independent of h.
At equal signs one ratio is absent, so every such difference is zero.
The first moments at opposite x for a given occupied equal-sign
ratio are opposite nonzero vectors. Thus the omissions are negatives.

One can also see this equal-sign constraint directly. On R outside the
unused exceptional groups, $D=U_0-V_6$ is $-w$ at equal signs and w
otherwise. The residual moments of $x u^2$ and $s u^2$ vanish by
testing $(x+U_{-729})u^2$ and $(s+U_{-729})u^2$, which vanish on G.
The residual $w u^2$ moment vanishes since w is zero on G.
The [RR12 identity](../rr12/bounds/README.md) gives zero residual
$D u^2$ moment. Combining these equations gives zero equal-sign
moments of $x u^2$ and $w u^2$. Hence the two differences at occupied
ratios sum to zero both unweighted and weighted by their distinct h
values. Both differences must vanish.

## Why every allowed tuple extends

Use the [RR17 construction](../rr17/construct.py) as the starting basis
for each case. Its sixteen lines come in eight pairs of opposite
intercepts $p,-p$ at $u=0$. Their first moments are $m,-m$, with
zero A component. The generator checks this structure directly.
Leave incomplete lines untouched. On any two opposite complete
lines translate the weights by $\delta$ in u on the positive half
and by $-\delta$ on the negative half.

For each component the [RR17 recovery formula](../rr17/formal/README.md)
is $W(u)=-(n+um)$. Translation adds the same constant $\delta m$
at all three positions on **both** lines. On an opposite-sign
residual pair this moves the omission and rotates the weights of
its companion triple. On the two equal-sign complete pairs this
moves their omissions in opposite directions. These moves give
every tuple in the rule. The residual A weights and all first
moments stay fixed, preserving the quotient coordinates.

For a polynomial of degree at most three, its sum on a full line
is affine in the intercept. Adding the sums at p and $-p$ cancels
the linear part. The resulting constant depends only on the common
direction and the polynomial. Thus all cubic moments are preserved
if the sum of the vectors $\delta m$ over the eight line pairs is
zero. In the seed grid the two pairs with $D=x$ have independent
B,C first moments. Solve the two equations for their shifts, leaving
the third grid pair fixed. The grid stays in the image by RR15,
and translating weights within lines permutes columns, preserving
all thirteen grid costs. This proves sufficiency.

The RR17 linear transformations preserve the direction and commute
with these translations. At equal signs they translate u by
$-(1+\ell)x$, which preserves the opposite-omission rule. At
opposite signs they keep u fixed. The [audit](review/README.md)
nevertheless checks all cases directly.

## Counting and replay

The 23 residual sites recover their group sizes, the ten line
intercepts and all seven omissions. Only the grid allocation is
absent from this information. Dividing the case–tuple count by three
therefore counts distinct residual supports. The independent verifier
also counts the actual site sets and checks every realization.

Run `bash research/chapter19/rr18/replay.sh` from the root. To list
all accepted keys use `python3 -B research/chapter19/rr18/classify.py --keys`.
Each key appends seven trits to the RR17 key in lexicographic
$(x,s,w)$ order of the pair groups, skipping triples. The [generator](construct.py)
streams consecutive triples of weighted rows in order 100, 010, 001.
The key list is sorted separately from the witness stream.

[Lean](formal/README.md) verifies the effect of simultaneous shifts
on products of affine readings under the stated line hypotheses.
The projection, image membership and exhaustive counts are external.
