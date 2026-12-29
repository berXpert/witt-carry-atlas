# RR38 · Five orbits when both constraints apply

[Scope](plan.md) · [Constructions](bounds/README.md) · [Independent obstruction](review/README.md) · [Triple counts](check.py) · [Output](expected.txt) · [Lean](formal/README.md) · [Replay](replay.sh) · [Chapter assessment](../ASSESSMENT.md)

**The 64-parent orbit survives. The 66- and 70-parent orbits each
split into two.** The complete key is the zero-slice size together
with the ternary value
$$
\epsilon=\sigma(A+C).
$$
Here $\sigma=xV_0$ on the compulsory opposite half, $x=U_{-2187}$,
and A and C are the ratios $U_{45}/x$ on the optional six sites and
the extra pair. At 64 these slopes cancel. Otherwise the sign of
the nonzero slope relative to the compulsory sign matters.

| Parents | $\epsilon$ | Minima | RR33 fixed classes | Representative table | Triple count divided by $3^{46}$ |
|---|---:|---:|---:|---:|---:|
| 64 | 0 | 324 | 54 | 22 | 2 |
| 66 | +1 | 162 | 54 | 19 | 0 |
| 66 | −1 | 162 | 54 | 25 | 1 |
| 70 | +1 | 162 | 162 | 1 | 0 |
| 70 | −1 | 162 | 162 | 4 | 1 |

Base 95d4c5926ef870aba6a91c977f5fa38894c39b85. These are the
972 [RR29 minima](../rr29/README.md) for actual offset 45 on the
56 histories through 6606 and 10980. The ring substitution is
invertible over the ternary field, fixes Z and each grid site,
and preserves the span of Z and all U,V pairs through each of the
21 offsets. We allow arbitrary compatible graded module isomorphisms.

## Why five suffice

On all selected sites $s-x=V_{-27}-U_{-27}$ with $s=V_{-2187}$.
Both differences vanish on the grid. Thus the first normalization
in [RR37](../rr37/README.md) can use $s-x$ from the first pair.
It now either swaps or fixes that pair, and every later pair changes
only by earlier forms. The [explicit maps](bounds/README.md) pass
247,212 relation reductions on the [RR33 presentations](../rr33/README.md).
This reduces the list to the five representatives above.

The second RR37 step reverses a slope by using offset −27 in the
first pair. Ruling out that particular change would leave open
other intertwiners. The following count excludes them all.

## Why five are necessary

Write $\rho(b)$ for the rank of multiplication by b from degree
one to degree two of the [RR32 cokernel](../rr32/README.md). Consider
triples of linear forms $(X,T,Y)$ with these prescribed grid readings.

* X lies in the first prefix and agrees with x on the grid.
* T and Y agree there with $U_{45}$ and $U_0$ respectively.
  Both are allowed to use all variables.

Count triples satisfying all four conditions together
$$
(\rho(X+Z),\rho(T),\rho(Y),\rho(Y+X+T))=(3,1,2,2).
$$
The substitution permutes the admissible triples because it fixes
the grid pointwise and preserves the first prefix. The graded
isomorphism preserves the four ranks on each triple. Thus the
count is intrinsic even if no site map exists.

On the grid $s=x$ and x takes both signs, so X is one of
$x,s,-x-s$. Each other fiber is a translate of the 26-dimensional
space of [linear grid equations](../rr36/review/README.md).
Its restriction to each selected support has basis $x,s,V_0$.
Each of the 27 restrictions occurs $3^{23}$ times. As multiplication
only uses the restriction, enumerating T and Y on the support
divides the full count by $3^{46}$.

The [calculation](check.py) uses ordinary quadratic readings and
the six generators without assuming the presentation maps. Each
minimum has one qualifying X, one restricted T and six restricted
Y before the final test. The final counts distinguish the signed
slopes. The [independent audit](review/README.md) also recovers
the rank of multiplication by $U_0+U_{45}$ from the permitted data.
It is two at positive sign and three at negative sign in both split
families. The [RR35 invariant](../rr35/review/README.md) separates
the three parent sizes. Already the first prefix together with
pointwise fixation forces the five classes.

[Lean](formal/README.md) proves a filtered pointwise criterion and
invariance of the joint count under intertwiners. The concrete
representatives, reductions and ranks are external. The result
concerns modules, without imposing any bijection on selected supports.
