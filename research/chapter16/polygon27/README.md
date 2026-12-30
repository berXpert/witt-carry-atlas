# The last 0.00119 on the regular hexagon

Cycle 27 · Base `456295d1c7ca135166308ba400f5cccdb7696c4f`.
Written bounds and exact finite certificate for one ternary copy in
the [pairwise wire model](../geometry.md). Use a regular unit hexagon
in digit order, the unaugmented numerical output at the center and the
[2,17] window. With cost measured in units of $\log_2 3$,

$$
 5.99881 < 38392393347/6400000000 \le C \le 6.
$$

This allows finite auxiliary sites, integer dimensions and cycles.
The star gives the upper bound. The exact minimum remains open.
There is also an obstruction to **any** sharp certificate in the
offset-independent class below, even with arbitrarily many directions.

## A certificate with nine normals

Start with $u_1,u_2,u_3$ pointing toward digits 1, 2 and 3 at angles
0, 60 and 120 degrees. For each choose the three weighted normals
$$
 v=r(u_i+\sqrt{3}\,tJu_i), \quad
 (t,r)=(-299/1000,3/40),(0,17/20),(299/1000,3/40)
$$
in this order, with $J$ a positive quarter turn. Use offsets in the
coordinate $v\cdot x$. The weights are already included. Since $|t|<1/3$, each tilt is below 30 degrees and leaves the same extreme triples on each axis.
The three negative and three positive vertex projections stay nonzero.
Summing their absolute values over the normals gives exactly two per
vertex, since the two tilts cancel without any change of sign.

The [checker](check.py) recomputes all six singleton, adjacent pair and
cyclic triple ranks by elimination over the ternary field. The lower
bounds are $3^k$ for $k$ isolated digits except for 612 (25) and 561
(24). For each of the nine normals take the corresponding row in the
checker, in millionths. Write $q_p$ for the first four entries at
$p=2,5,7,13$, zero at every other prime, and $d$ for the last entry.
On a cut with crossing product $P$ use
$$
 \log_3 P-\sum_p q_p v_p(P) \ge k-d\,{\bf1}_{P<3^k}.
$$
Here $v_p$ denotes valuation. The checker verifies all admissible
products below 125, including cuts with zero digits. Above that range
use $|q_p|\le(\log_3 p)/4$ and $125^3>27^4$.

Integrate over the offsets and sum over the nine normals. For each
prime factor of a wire with displacement $e$, the required payment is
$$
 \sum_v (\log_3 p-q_p(v)) |v\cdot e|
 \le 2\log_3(p)\|e\|.
$$
The code checks every signed sum of the nine weighted vectors by
squaring its norm. One uncorrected case covers every other prime.
The logarithms use rational bounds. For $1\le x\le2$, the first 15
odd terms of twice the atanh series at $(x-1)/(x+1)$ miss at most
$2(1/3)^{31}/(31(1-1/9))$. Reducing integers below 125 by powers of two
uses at most seven such errors. Thus the lower endpoint in the code
and that endpoint plus $10^{-11}$ enclose each log ratio (the
denominator exceeds one). The norm inequality extends between the
endpoints by convexity. The original numerical search for weights is
unnecessary for verification.

Only one side of a normal can incur a loss, over offsets of total width
at most $\min_i|v\cdot u_i|$. Subtract these widths times $d$ from
twelve and divide by two. Only rows 1, 7 and 9 pay a loss, each on a
narrow tilted strip. In particular a cheaper network requires a
sub-full product on a positive measure of offsets in those strips.

## Why adding more directions cannot give equality here

Consider any finite list of normals with nonnegative per-prime charges
constant over offsets. On each cut use only the product lower bound
from the rank, requiring payment at least the proposed bound for
**every** admissible factorization. Normalize the charges so that
each prime's total payment on a unit wire is at most $\log_3 p$.
Absorb the charge for prime three into the normal, omitting zero
charges for three since their right sides can be at most zero.
Write $H(x)=\sum_v|v\cdot x|$. Then $H(x)\le\|x\|$.

A sharp bound of six requires $H(u_i)=1$ for each $i$ and full
payment $k$ almost everywhere, since $3^k$ is always admissible.
At each $u_i$ every maximizing signed sum must equal $u_i$ by
Cauchy–Schwarz. Thus no nonzero normal is perpendicular to a vertex
(two different signs would maximize), and
$\sum_v\operatorname{sgn}(v\cdot u_i)v=u_i$.

Subtract the identities for $u_2,u_1$ and use $u_2-u_1=u_3$.
The normals on which those signs differ carry exactly **half** of
$H(u_3)$, by taking the dot product with $u_3$. Precisely these
normals isolate 561 on one side over a nonempty offset interval.
There $24=3\cdot2^3$ forces the charge for two to be at least $2/3$
times the charge for three. Every other normal has a triple interval
as well, where $32=2^5$ forces at least $3/5$. A unit wire parallel
to $u_3$ therefore requires at least
$(2/3+3/5)/2=19/30>\log_3 2$, a contradiction.

This explains the failure of the [three-normal argument](../polygon26/README.md)
and its tilted variants to reach six. A next test is to impose
compatibility of crossing products on neighboring cuts of the same
network. The obstruction deliberately ignores that information.

## Replay

From the repository root with assertions enabled run

```bash
D=research/chapter16/polygon27
python3 -B "$D/check.py" | diff -u "$D/results.txt" -
```
