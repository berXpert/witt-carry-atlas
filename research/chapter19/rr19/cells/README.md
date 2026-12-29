# RR19 · Six cell layouts per allocation

Base `f69072a01e0c63f456b38b73c0b427cb41968729`, [forecast](../forecast.md)
`2efac6c`. This research argument uses the [RR14 cell equations](../../rr14/grid/README.md)
and [column multiplicities](../../rr14/allocations.txt). It gives necessary
conditions. See the [construction](../README.md) for attainment.

## The halves are opposite

Use the ternary field and RR14 coordinates $x,D,q,u$. A cell fixes
$(x,D,q)$. Denote the vector first and second moments in u by m and n,
and the coordinate vectors for the three tests by $e_A,e_B,e_C$.

In one half let j be D in its split block and let s be q in the
single cell at $D=-j$. Write $i,h$ for the two distinct values of
$q-s$ in the split block and t for the omitted value. By RR14 the
single cell has $m=j e_C$. The two other moments sum to $-j e_C$,
and the three cells satisfy $\sum qm=e_B$. Hence

$$
m_i=(e_B+jh e_C)/(i-h),\qquad
m_h=(e_B+ji e_C)/(h-i).
$$

In this half $\sum Dqm=j e_B-2s e_C$.
The global sum is zero, so j and s are opposite in the two halves.
The B component of $\sum q^2m$ in a half is $2s+i+h=2s-t$.
Its global sum is zero, so t is also opposite. This proves antipodality
of the **cell labels** and their m values. We use $j,s,t$ from the
$x=1$ half below. The other half is determined. The possibilities
number $2\cdot3\cdot3=18$ before specifying the allocation.

## Reading the allocation

Each pair contributes two columns of projective type m by zero mass.
Each triple has constant nonzero A weights. All [three RR14 profiles](../../rr14/README.md)
require two columns of type 100. The three columns in one triple have
distinct projective types, so each triple supplies one 100. Its other
two columns are proportional to $e_A\pm m$ up to ordering, by
[weight recovery](../../rr17/formal/README.md) and the unit A weight.

All profiles require four columns of type 001, so both single cells
are pairs. The other pair columns have two distinct finite C/B slopes,
two columns each, so each of the two antipodal split cell pairs contains
one triple. The two slopes are $jh,ji$. Comparing their missing slope
with the RR14 profiles gives

| Missing slope $jt$ | Four excess sites at | Allocation |
|---|---|---|
| 0 | 001 | 01 |
| 1 | 012 | 26 |
| 2 | 011 | 18 |

Thus each allocation allows both signs of j and all three values of s,
with t determined.

## Triple placement

Let S be the sum of the three residual triple signs. Their A second
moments are those signs by [RR16](../../rr16/groups/README.md).
On the grid the A components of $\sum n,\sum xn,\sum Dn,\sum qn$
are respectively $-S,0,0,-1$ by cubic cancellation, the grid selector
and [RR12](../../rr12/bounds/README.md). In each antipodal split cell
pair write $\delta_i$ or $\delta_h$ for the positive-half A second
moment minus the negative-half one. Only the triple contributes.
The x and q equations give

$$
\delta_i=-1/(i-h),\qquad \delta_h=-\delta_i .
$$

The D equation follows from $D=jx$ on these cells. If the two triples
occur in halves $\varepsilon_i,\varepsilon_h$, the total equation is
$(\varepsilon_i-\varepsilon_h)\delta_i=-S$. There are two choices
when S vanishes, both triples in the same half. Otherwise there is
exactly one choice and the triples are in opposite halves. Changing
placement leaves the six cell labels unchanged.

The [check](check.py) examines all 324 pairs of halves and, on each
survivor for each S, all 60 placements with signed second moments.
It compares the counts with the [recorded output](expected.txt).
Replay from this directory with `python3 -B check.py | diff -u expected.txt -`.

## Exactly three site choices per placement

Fix a residual support, six grid lines and the locations of both
grid triples. Assume one completion exists. The residual weights
are fixed by [RR18](../../rr18/bounds/README.md), since its seven
omissions determine all first and second moments there. On the grid
the A weights are fixed by the placement equations above.

For both pairs and triples the B,C components of n lie in the span
of m. For a pair this follows from its omitted site. For a triple
use the site of type 100, where the B,C components vanish. In both
cases $W(u)=-(n+um)$ gives the assertion.

Compare any two completions. The second moment change in cell i
is $c_i m_i$ since its A component is zero. The grid sums of these
changes against $1,x,D$ vanish by global cubic cancellation with
the same residual data. The first two equations imply the change
sums to zero in each half. In a half the three m vectors have rank
two and sum to zero, hence the coefficients there are constant,
say $c_+,c_-$. In each half $\sum Dm=-2e_C$. Thus the D equation
gives $c_++c_-=0$, leaving $c_i=c x_i$ for one trit c.

All three choices occur. Translate the weights on each line by
$-c x_i$ in u, which changes n by $c x_i m_i$. The lines are
complete on the grid by RR15. For antipodal intercepts the changes
in n are equal at the two lines, so their moments against linear
coordinates of the intercept cancel. Their sum over all cells is
zero by the zero sum of m in each half. By the
[RR17 expansion](../../rr17/formal/README.md) every cubic moment is
therefore preserved. The translation permutes the columns within
each line and moves the omitted site of every pair, giving distinct
supports. This uses the antipodality of the full intercepts proved
in the [main argument](../README.md).

The replay checks all $3^6$ coefficient vectors on each of the
18 layouts against the three necessary equations. Thus there are
three site completions per placement and either six or three per
sextet according as S vanishes or not.
