# RR38 · Five simultaneous normalizations suffice

Base `95d4c5926ef870aba6a91c977f5fa38894c39b85`. Use all 972
[RR29 minima](../../rr29/README.md) at actual 45 on the 56
histories through absolute degrees 6606 and 10980. This upper bound
assumes the [RR33 presentations](../../rr33/README.md) and equal
graded dimensions within each [RR32 profile](../../rr32/README.md).

## Moving the correction to the first pair

Write $x=U_{-2187},s=V_{-2187},X=U_{-27},S=V_{-27}$ and
$E=-X-S$. The [RR37 normalization](../../rr37/README.md) uses
$R=X-E=S-X$ to change x and s. This uses later coordinates.
On every selected site $X=x$ and $S=s$, so use instead
$$D=s-x.$$
Both D and E vanish on every grid observation by the
[grid equations](../../rr36/review/README.md). Replacing R by D
changes no variable action on the selected module. It also
changes nothing in the degree-one generator map.

In detail put $d=\sigma-1$ and let b be the zero-based small
layout. The table gives increments for the pullback from the
representative to the input presentation. Keep Z and all unlisted
coordinates fixed.

| Coordinates | Increment |
|---|---|
| $x,U_{-243},X,V_{-81}$ | $dD$ |
| $s,V_{-729},S$ | $-dD$ |
| $(U_9,V_9)$ | $(-dD,dD)$ |
| $(U_{18},V_{18})$ | $(-JD,JD)$ |
| $(U_{36},V_{36})$ | $(-KD,KD)$ |
| $(U_{27},V_{27})$ | $(-BD+bE,(B-d)D+bE)$ |

The first pair stays unchanged for $\sigma=1$ and swaps for
$\sigma=-1$. Every later pair acquires only earlier coordinates.
Hence each paired prefix is preserved in both directions, and
the entire grid is fixed pointwise. On each of the RR33 generator
triples $(p,q,r)=(e,g,h),(f,i,j)$ take
$$ (p,q,r)\longmapsto(\sigma p+d r,\ q-d r,\ r). $$
These two blocks are invertible. As in RR37, this is a module
construction. It need not send the selected support onto the
other support.

## Result and verification

The compulsory sign becomes one and $J,K,B,b$ become zero. The
remaining slopes are $\sigma A,\sigma C$. At 64 the two opposite
orders already give one RR33 table. At 66 and 70 we retain each
nonzero sign separately. The previous slope reversal changes
$(x,s)$ to $(-s,-x)$ on the selection. A first-pair substitution
inducing that action there would have to equal this matrix since
the selected first pairs span both axes, and the grid has $x=s$
nonzero. This explains why the old slope map is unavailable.
Excluding all other possible reversals needs the separate
[lower bound](../review/README.md).

| Parents | $\sigma(A+C)$ | Table | Minima | RR33 classes |
|---|---:|---:|---:|---:|
| 64 | 0 | 22 | 324 | 54 |
| 66 | 1 | 19 | 162 | 54 |
| 66 | $-1$ | 25 | 162 | 54 |
| 70 | 1 | 1 | 162 | 162 |
| 70 | $-1$ | 4 | 162 | 162 |

The [checker](check.py) first verifies the repeated first pair on
all 384 nonspecial residual sites. It checks both directions of
every displayed ambient map for the cutoff and grid conditions.
Using the inverse it reduces each minimal relation of the input
in the representative relation space, built from variable multiples
and new relations in degrees two through four. All 247,212
reductions vanish, counting once per minimum. Thus the maps on free
generators descend to surjections, which are isomorphisms by the
equal graded dimensions. The code reuses the RR37 inversion and
presentation routines and checks the RR37 replay output before
the new tests.

With regenerated RR28 cuts, run from this directory

~~~sh
set -o pipefail
python3 -B check.py /tmp/wca-rr28 | diff -u expected.txt -
~~~
