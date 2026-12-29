# Two cubic constraints invisible to every contained plane

[Plane tests](planes.py) · [Signed rows](planes.txt) · [Rank calculation](filtration.py) ·
[Filtered ranks](filtration.txt) · [Lean](formal/README.md)

Let X be the distinct reachable observations. Let T be the span
of the five depth indicators and the observed trit L over the ternary
field. Use the final two digits of each depth as subscripts. Write
$C_j$ for evaluations of polynomials of total degree at most j on X.
The supported cubic dual consists of weights on X annihilating $C_3$.
Its restriction to T has rank $\dim T-\dim(T\cap C_3)$.

## Why all the plane tests vanish

A contained affine plane gives a dual weight by summing its nine
points. Substituting the two plane coordinates into a cubic leaves
each monomial with at least one exponent below two, so its sum is zero.

On **every** contained plane the signs $x=U_{4374}$ and $s=V_{8748}$
are constant. An affine function on a ternary plane either has one
value or takes all three, and these signs never vanish. The same
argument applies to $U_{5832}$ and $U_{6480}$, whose values belong
to $\{0,-x\}$ and $\{0,x\}$ respectively. These distinguish the
two special depths, where all targets are constant.

On the remaining points project to
$$
(w,d)=(V_{10935},xV_{10962}-sU_{6588}).
$$
This projection is affine at fixed signs. The [image check](planes.txt)
shows that it omits $(1,-xs)$ in every sector. Thus each plane
projects to at most a line. The targets factor through this projection
with the signs fixed. Nonzero w gives $(32805,-xw)$, otherwise nonzero
d gives $(32832,d)$ and the origin gives $(32856,-xs)$. Each projected
value occurs with multiplicity three or nine on the plane. Every
target sum vanishes. This covers the large image without enumerating
planes or pairs of points.

## What the supported dual detects

On the 36 deep observations, x and s vary over the two units and
$u=U_{6588},v=V_{10962}$ vary freely. All other coordinates are linear
in these four, as in [RR7](../rr7/linear.md). There $I_{32}=d^2$,
$I_{56}=1-d^2$ and $L=d-xs(1-d^2)$.

| Support | Weight | $I_{05}$ | $I_{08}$ | $I_{14}$ | $I_{32}$ | $I_{56}$ | L |
|---|---|---:|---:|---:|---:|---:|---:|
| x,s,u,v all units | xsuv | 0 | 0 | 0 | 1 | 2 | 0 |
| x,s units, u arbitrary, v zero | xs | 0 | 0 | 0 | 0 | 0 | 2 |

The first sum requires a positive odd exponent on each variable
before weighting to give a nonzero result. The second requires odd
powers of x and s and a positive even power of u. Both therefore
annihilate cubics. The replay verifies every monomial through degree
three using the actual jet columns. [Lean](formal/README.md)
verifies the calculation on the four-coordinate model.

Consequently a combination $\sum a_j I_j+bL$ on the pooled image
admits a cubic exactly when $a_{32}=a_{56}$ and $b=0$. For sufficiency,
$I_{32}+I_{56}=1-I_{05}-I_{08}-I_{14}$ and the three earlier
indicators are quadratic. With signs supplied all six targets are
already cubic in each sector. Thus the ranks of the full dual
restricted to T are **two pooled and zero in each sector**. Plane
sums have rank zero in both settings. No claim about equality on
general functions follows.

## Filtered dimensions

Each list runs from degree zero through four. Sector counts are per
choice of the two signs, with each sector evaluated separately.

| Image | Points | $\dim C_j$ | $\dim(T\cap C_j)$ |
|---|---:|---|---|
| Equal signs | 13,161 | 1, 15, 71, 232, 617 | 1, 3, 4, 6, 6 |
| Opposite signs | 27 | 1, 6, 14, 22, 26 | 1, 3, 4, 4, 4 |
| Pooled | 26,376 | 1, 17, 94, 327, 890 | 1, 1, 4, 4, 6 |

Start with constants and a basis of the coordinate columns modulo
constants. At each step multiply this affine basis by a complement
of the preceding degree in the current degree. Products involving
older layers are already in the current space. Stream the new columns
into ternary elimination, keeping two bit sets per vector. Adjoin the
targets to a copy of the basis and subtract the rank gain from
$\dim T$. The largest evaluation basis has 890 vectors on 26,376
points, under the [rank budget](forecast.md). This calculation checks
all points independently of the small lower certificates.
