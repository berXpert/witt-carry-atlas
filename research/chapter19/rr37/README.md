# RR37 · Three module orbits and 108 support orbits

[Scope](plan.md) · [Site classification](bounds/README.md) · [Independent slope check](review/README.md) · [Module checker](check.py) · [Results](expected.txt) · [Lean](formal/README.md) · [Replay](replay.sh)

**All three RR36 module orbits remain intact when every grid
observation is fixed individually.** The selected sets themselves
split into 108 orbits under this same group. Thus the module forgets
some information about where the optional sites occur.

| Parents at zero | Minima | Fixed-coordinate modules | Pointwise module orbits | Pointwise support orbits | RR33 representative |
|---|---:|---:|---:|---:|---:|
| 64 | 324 | 54 | 1 | 36 | 22 |
| 66 | 324 | 108 | 1 | 36 | 19 |
| 70 | 324 | 324 | 1 | 36 | 1 |

Base 5f5272671e145471465749373d6f5ab81301afa7. We use the same 56
histories at actual 45 through 6606 and 10980, [RR29 minima](../rr29/README.md)
and [RR33 presentations](../rr33/README.md). Over the ternary field
we require an invertible substitution L fixing Z and restricting to
the identity at each of the 19,131,876 grid sites. A module map T
must be a graded bijection with $T(pm)=L(p)T(m)$.

## What the grid fixes

Let $X=U_{-27}, S=V_{-27}, E=-X-S, R=X-E$. The
[grid equations](../rr36/review/README.md) include $X=S=0$.
Every variable correction below belongs to the span of X and S.
All substitutions therefore fix the entire subspace $X=S=0$
pointwise. This proves the grid condition in all degrees without
iterating through the grid.

On the selected sites X reads $x=U_{-2187}$ and S reads $s=V_{-2187}$.
E equals x on the equal chart and zero elsewhere. R equals x on
the opposite and mixed charts. In particular R differs from
$-U_9$ only on the mixed chart. There $t=U_{45}=0$, so all six
degree-one generators vanish. The difference annihilates the
whole module by [RR32 generation](../rr32/README.md). This allows
corrections using R even where they move selected mixed sites.

## Explicit certificates

Use [RR34 parameters](../rr34/review/README.md). Let $w=V_0$,
$v=U_{27}$ and $a=-t$. In RR33 order use
$$
(e,f,g,h,i,j)=(ax,a^2x,a(w-\sigma x),a(s+x),a^2(w-\sigma x),a^2(s+x)).
$$
Write b for the zero-based small layout index to avoid confusion
with generator i. We describe rules on variables and generators
from a representative towards a given presentation. All changes
use the original coordinates on the right. Unlisted entries stay
fixed.

### Removing the free parameters

Put $d=\sigma-1$. Use the following additive changes.

| Coordinates | Increment |
|---|---|
| $x,U_{-243},X,V_{-81}$ | $dR$ |
| $s,V_{-729},S$ | $-dR$ |
| $(U_9,V_9)$ | $(-dR,dR)$ |
| $(U_{18},V_{18})$ | $(-JR,JR)$ |
| $(U_{36},V_{36})$ | $(-KR,KR)$ |
| $(v,V_{27})$ | $(-BR+bE,(B-d)R+bE)$ |

On each generator triple $(p,q,r)=(e,g,h),(f,i,j)$ use
$$
(p,q,r)\longmapsto(\sigma p+d r,\ q-d r,\ r).
$$
On the opposite chart the new x is $\sigma x$, so the compulsory
sign becomes one. The fixed old trits and the pair's v become
zero on their respective optional sites. The small layout becomes
zero on the equal chart. The remaining slopes are $(\sigma A,\sigma C)$.
At 64 their order already gives the same RR33 table. At 66 and
70 a negative nonzero slope requires one more step.

### Reversing the slope

For the map from the positive to the negative normalized presentation,
add E to $x,U_{-243},X,s,V_{-81},S,v$ and subtract E from
$V_{-729},V_{27}$. Add S to t and subtract S from $V_{45}$.
Use the generator images
$$
(e-h,\ f-j,\ g+h,\ -h,\ -i-j,\ j).
$$
Compose this rule first when $\sigma(A+C)=-1$, then apply the
previous rule. This occurs 162 times in each of the 66 and 70
profiles. The [independent audit](review/README.md) verifies the
reverse direction on paired readings in degrees one through nine.
It finds 12 and 16 images outside the respective site sets. A
test insisting on a site bijection would discard these module maps.

## Completeness and verification

The [checker](check.py) inverts each combined matrix and checks
both inverse identities on the 43 variables and six generators.
It verifies the pointwise condition in both directions. Using the
inverse it transports every minimal relation of each input to its
representative. In degree d the representative relation space is
spanned by the degree-d generators and the variable multiples of
the preceding space. All 247,212 reductions vanish, counting a
table once per minimum. The induced map is onto by invertibility
on free generators and variables. The equal graded dimensions
within a profile give bijectivity in each degree.

This gives at most one orbit per row. The [RR35 counts](../rr35/review/README.md)
of rank-three directions are 6, 12 and 27. They distinguish the rows
even under the larger group. For the separate site problem the
[exact key](bounds/README.md) is $(\sigma,J,K,A,C)$, with nine
supports per key. This explains the two counts without assuming
that every intertwiner comes from a site map.

[Lean](formal/README.md) proves the pointwise criterion, descent
from relation generators and invariance of multiplication image
counts on each grid evaluation fiber. The specific matrices,
finite reductions and counts are external. These maps use offset
$-27$ in earlier coordinates. Whether one can simultaneously fix
every grid point and preserve all paired cutoffs remains open.
