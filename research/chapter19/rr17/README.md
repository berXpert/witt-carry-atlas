# RR17 · Which ten residual lines can occur together?

[Chapter 19](../README.md) · [Forecast](forecast.md) · [All selections](selections.txt) ·
[Projection proof](lines/README.md) · [Witness generator](construct.py) ·
[Independent audit](review/README.md) · [Lean](formal/README.md)

**Exactly 27 of 59,049 selections work in each of the 72 RR16 patterns.**
Three independent trits specify all ten lines. This gives 1,944
pattern–selection combinations. If we forget the sizes of the groups
and the grid allocation, there are 81 distinct sets of ten residual
lines, since the three omission choices give different group sets.

Base `584f7419e95935c8ea97d8a0756a4c6651a942cf`. The
[forecast](forecast.md) at `0131a65` predicted fewer than 100 choices
per pattern and independence of grid allocation. The result also
gives independence of the three triple signs.

## The complete rule

Use the [RR8 offsets](../rr8/image/README.md). Put $x=U_{-2187}$,
$s=V_{-2187}$, $w=V_0$, $u=U_{27}$ and $L=u+V_{27}$. The
[RR16 theorem](../rr16/README.md) gives four equal-sign groups
with $w\ne-\kappa x$ and six opposite-sign groups. Each uses
one line with direction $d=e_{U_{27}}-e_{V_{27}}$. Label that
line by one coordinate of its intercept $p-u d$, even if the
intercept is absent from the arithmetic image.

Choose any three trits $\ell,t_1,t_2$. The following table is
necessary and sufficient, with all operations in the ternary field.

| Occupied groups | Count | Required line |
|---|---:|---|
| $s=x$ | 4 | $L=x\ell$ |
| $s=-x$, $w=0$ | 2 | $L=0$ |
| $s=-x$, $w=x$ | 2 | $U_{18}=x t_1$ |
| $s=-x$, $w=-x$ | 2 | $U_{18}=x t_2$ |

The [list](selections.txt) gives every allowed ten-trit word in
lexicographic group order $(x,s,w)$, separately for each $\kappa$.
The word lists agree, but the groups named in their headers differ.
A selection fixes the ambient lines. It does not by itself specify
which two points of a complete line are used by a pair.

## Why only these selections survive

On each line a weighted sum of $u$ times a constant reading equals
that reading times the first moment. For the B and C coordinate
tests the [first moments](../rr16/groups/README.md) are respectively
$0,\kappa x+w$ at equal signs and $-x,-w$ at opposite signs.
Write $a=U_{-729}$ and put
$$
H=L+V_9+x,\qquad T=(x-s)U_{18}.
$$
Both vanish on the grid. On R, H is $L+x$ at equal signs or
$w=0$, and x otherwise. These are [checked image identities](classify.py)
on the relevant groups. Seven weighted sums of degree at most
three now suffice.

1. Test $uH,xuH$ with B. The two equations separate the signs.
   At each x the sum of H over the three opposite-sign groups is
   zero. Two values are x, so the third is x too, forcing $L=0$
   at $w=0$.
2. Test $uH,xuH,wuH$ with C. On opposite signs H is now x, so
   those contributions cancel by summing over w or over both signs.
   The first two equations make H equal on the two occupied groups
   at each fixed x, whose first moments are opposite units.
   The third equates those common values up to sign because
   $\sum_w w(\kappa x+w)=-1$. Thus $L=x\ell$.
3. Test $uT$ with B and C. Only opposite signs with nonzero w
   contribute. There $x-s=-x$. The two equations say the sum of
   the four $U_{18}$ labels and their sum weighted by $w/x$
   both vanish. Hence the labels are opposite within each fixed
   ratio $w/x$, giving $t_1,t_2$.

The [second derivation](lines/README.md) uses six identities on the
61-dimensional RR11 residual projection and independently finds rank
seven. Both enumerations test all $3^{10}$ words for each omission.
The equations are independent of the eight sign choices and three
grid allocations, so these three enumerations settle all 4,251,528
cases. They exclude 4,249,584.

## Realizing every survivor

Start with the [RR16 witness](../rr16/groups/check.py) for the given
pattern. It has $\ell=-1$ and $t_1=t_2=0$. Choose $r,b$ with
$r+b=t_1$ and $r-b=t_2$. Set $q=U_9$, $D=U_0-V_6$ and
$$
z=(\ell+1)(x+s+2a)/2,\qquad
t=-r q+b(w+D)/2.
$$
The [generator](construct.py) subtracts z from both $U_{27},V_{27}$
and adds t to $U_{18}$ while subtracting t from $V_{18}$. It keeps
all weights. The shifts depend only on unchanged coordinates, so
this is an invertible linear transformation preserving cubic
annihilation and the common direction.

On equal-sign residual groups $z=(\ell+1)x$ and $t=0$.
The sum L changes by $-2z=z$. On opposite signs z vanishes,
and t is zero at $w=0$ and $x(r+bw/x)$ otherwise. On the grid
z vanishes and the shift in the two offset-18 slots is a free grid
motion. The group masses vanish, so changing u by a group constant
preserves C. Where u changes, q is zero, preserving A and B.
The audit checks membership of every transformed site explicitly.

## Verification boundary

Run `bash research/chapter19/rr17/replay.sh` from the root.
The [independent verifier](review/README.md) recovers the labels
from the generated points, checks 37-site supports, grid allocations
and quotient coordinates, and verifies 31,819,392 monomial sums.
Its sorted keys agree with the necessity calculation. To retain the
5,832 weighted rows run `python3 -B research/chapter19/rr17/construct.py > rr17-rows.txt`.
Each consecutive triple is in order 100, 010, 001.

[Lean](formal/README.md) proves the line moment expansion, the
omitted-point identity and recovery of weights from two moments.
The image identities, exhaustive classification and witness checks
remain external to Lean.
