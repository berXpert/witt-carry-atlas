# RR17 · Seven independent restrictions on the ten line labels

Base `584f7419e95935c8ea97d8a0756a4c6651a942cf`, [forecast](../forecast.md)
`0131a65`. This proof uses the [RR11 residual projection](../../rr11/review/README.md)
and the [RR16 first moments](../../rr16/groups/README.md). The arithmetic
calculation is external to Lean.

## One trit per line

Write $x=U_{-2187}, s=V_{-2187}, w=V_0, u=U_{27}$. Discard the two
unoccupied exceptional groups at depth 32814. Each other group admits
three lines in the fixed direction. Label each by a trit z.

| Group | Label z |
|---|---|
| $s=x$ or $w=0$ | $u+V_{27}$ |
| $s=-x$ and $w\ne0$ | $U_{18}$ |

Both expressions are constant along a line. The [check](check.py)
verifies on the RR8 residual image that these labels correspond
bijectively within each group to the three intercepts at $u=0$.
An intercept may lie outside the image.

## Six identities

For a scalar cubic test with weights $\lambda_p$, write $E_{x,w}$
for the sum of $\lambda_p u z$ in the equal-sign group with labels
$x,w$. Write $O_{x,h}$ for the corresponding opposite-sign sum
at $x,w=xh$. The following hold for every test.

$$
\begin{aligned}
O_{1,h}&=O_{-1,h} &&(h=0,1,2),\\
O_{x,0}+\sum_w E_{x,w}&=0 &&(x=1,-1),\\
\sum_{x,w} w E_{x,w}&=0.
\end{aligned}
$$

These are six linear forms on residual weights. The replay reconstructs
the full 61-dimensional projected space using RR11 and verifies that
each form vanishes on every basis row. Thus they hold independently
of the grid completion and the second moments.

## Consequences for optimal unions

RR16 forces the occupied sites in each group onto one line. Each sum
therefore factors as z times the first u moment. For the B test the
equal-sign moments vanish and the opposite-sign moments are $-x$.
The second identity forces both opposite-sign labels at $h=0$ to be
zero. The first shows that the labels for each remaining h are
negatives across signs. Write them $x t_h$ for $h=1,2$.

For the C test the two occupied equal-sign groups at fixed x have
first moments $\kappa x+w$, which are opposite units. The second
identity forces a common label $l_x$ at this sign. The last equation
then reduces to $-l_1-l_{-1}=0$, since
$\sum_w w(\kappa x+w)=-1$ and the omitted term vanishes. Hence
the equal-sign labels are $x l$ for one trit l.

These constraints leave at most $3^3=27$ choices of $(l,t_1,t_2)$.
For each omission trit the [replay](expected.txt) checks rank seven
on the ten unknowns and compares the survivors among all 59,049
assignments with this exact parametrization. The three grid allocations
and eight triple sign choices do not enter these conditions. The
[construction](../README.md) addresses sufficiency separately.

From this directory run

```sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
```
