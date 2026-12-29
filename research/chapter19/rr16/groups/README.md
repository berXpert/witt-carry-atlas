# RR16 · Ten residual groups and all 72 label patterns

Base `935933accc65f414e0e78d185564e4c640705f20`, [forecast](../forecast.md)
`f95e2b9`. Use the [RR12 moment equations](../../rr12/bounds/README.md)
and [RR13 equality on R](../../rr13/bounds/README.md). This argument
and [check](check.py) are external to Lean.

## The necessary labels

Normalize the three tests to 100, 010, 001 in the coordinates A,B,C.
Write $x=U_{-2187}$, $s=V_{-2187}$, $w=V_0$, $u=U_{27}$.
The two exceptional groups at depth 32814 have zero u moment.
In the other twelve groups $(x,s,w)$ each scalar combination $(A,B,C)$
has zero mass and first u moment
$$
m=\begin{cases}
kx+Cw & s=x,\\
-Bx-Cw & s=-x.
\end{cases}
$$
Here k is linear in the combination since it can be read at $(1,1,0)$.

For 100, the RR13 proof forces three sites in at least one group
from each opposite-sign pair indexed by $h=w/x$. Indeed, for each h
$$
1=\sum_{s=-x,\ w=h x} x\lambda_p u^2
$$
where $\lambda_p$ is the A weight. The first moment and mass vanish
separately in each group. A nonzero second moment therefore needs
all three u values. Since A uses exactly nine sites on R, each h
has one triple at a sign $x=\varepsilon_h$. Its three A weights
are equal by the two vanishing moments and equal to $-x$ by the
displayed identity. No other group carries A.

For 010, the six opposite-sign moments are nonzero, consuming all
twelve B sites. Thus k vanishes on both A and B, giving $k=\kappa C$.
For 001, four equal-sign groups with $w\ne-\kappa x$ have nonzero
moments. Hence the joint union needs at least two sites in each of
ten groups, plus a third in the three specified triples. This uses
all 23 sites. Both exceptional groups and the two remaining equal-sign
groups are empty.

The seven pairs have opposite weight columns of rank one, with
distinct u values by the nonzero vector first moment. The triples
have column rank two. Their columns sum to zero and their nonzero
first moment has zero A component, so it is independent of any
one column.

## Realizing every choice

For each [RR14 allocation](../../rr14/README.md) all three values of
$\kappa$ and all eight assignments of $(\varepsilon_0,\varepsilon_1,
\varepsilon_2)$ occur independently. These classify the occupied
group labels and sizes. They need not determine individual sites.

The function `build(index,k,signs)` uses the three [RR14 triples](../../rr14/rows.txt)
in order, indexed from zero. Start with $\kappa=0$ and all signs
positive. Keep B unchanged. On C at equal signs in R translate
$w$ to $w-\kappa x$ and keep $U_0=-w$ in the new coordinates.
For A, each desired negative sign negates the corresponding full
line of sites and its weights. If the number of such flips modulo
three is nonzero, also negate the grid A line with that weight.
This balances the flipped line weights because the original
residual lines have weight $-1$ each. For a cubic the sum along
a full line in the fixed direction is affine in its base point.
Negating sites and weights preserves the linear part and the
balance cancels the change of constant part.

The [replay](expected.txt) checks all 72 constructions against the
RR8 image, their group sizes and first moments, and all thirteen grid
support sizes against the seed allocation. It verifies the pairings
and all 5,456 monomials through degree three for each distinct test
row, caching repeated rows. From this directory run

```sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
```
