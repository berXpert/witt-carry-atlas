# RR8 · Exact degrees on the joint image

Base `ecfaf9316319dca86c21c05302c0503b7379ed51` ·
[Forecast](../forecast.md) `508f6d3` · [Image](../image/rows.txt) ·
[Replay](check.py) · [Pairings](expected.txt)

Take the 56 silent histories at fifteen units, both orientations and
the common substitutions at the RR6 joint cut. Minimize total polynomial
degree over $\mathbf F_3$ on reachable observations only. With supplied
signs each sector has its own polynomial. Without signs use one
polynomial, counting both sign coordinates as degree one. L always
means the leading coefficient in the **observed** parameter.

| Signs | 32805 | 32808 | 32814 | 32832 | 32856 | L |
|---|---:|---:|---:|---:|---:|---:|
| Fixed equal, either sector | 2 | 1 | 1 | 3 | 3 | 3 |
| Fixed opposite, either sector | 1 | zero | zero | 2 | 2 | 2 |
| No supplied signs | 2 | 2 | 2 | 4 | 4 | 4 |

The two zero entries denote identically absent depths. The RR8 forecast
overestimated the maximum indicator degrees but got both maximum trit
degrees right. These are finite certificates, conditional on the image
calculation. Polynomial degree and number of linear readings are different
costs.

## Explicit upper bounds

Use the [RR6 notation](../../rr6/README.md) $U=A(f), V=B(f)$.
Write
$$
x=U_{4374},\quad s=V_{8748},\quad M=U_{6534},\quad N=V_{10908},
\quad u=U_{6588},\quad v=V_{10962},\quad w=V_{10935}.
$$
Set $E=M^2, F=MN, o=w^2, r=xs, d=xv-su$. Write $I_j$ for the indicator
of depth $32800+j$. These formulas use no supplied signs.
$$
\begin{aligned}
 I_5&=o, & I_8&=U_{5832}^2, & I_{14}&=U_{6480}^2,\\
 I_{32}&=E(u^2+v^2)+Fuv-o(sv-xu), &&
 I_{56}=E-o-I_{32},\\
 L&=1-E-xw+Mv-Nu-F+F(u^2+v^2)+Euv+o(d+r).
\end{aligned}
$$

Indeed the special depths 32808 and 32814 have $M=N=w=0$.
Otherwise $(M,N)=(x,s)$. At the two deepest levels $w=0$, so
$I_{32}=d^2$ and $L=d-r+rd^2$. At 32805 the census gives
$d\in\{0,1\}$ at equal signs and $d=-1$ at opposite signs. Hence
$d^2=rd=sv-xu$ in both cases. The correction terms cancel the
spurious deep contributions, leaving $I_{32}=0$ and $L=-xw$.

Substitute the following identities to obtain the sharp lower-degree
formulas when signs are supplied.

| Fixed sector | E | F | o | $I_8$ | $I_{14}$ |
|---|---|---|---|---|---|
| Equal | $xM$ | $sM$ | $w^2$ | $-xU_{5832}$ | $xU_{6480}$ |
| Opposite | 1 | $-1$ | $-xU_{6570}$ | 0 | 0 |

## Matching lower bounds

Write $P(x,s,u,v,w)$ for the point with the following coefficient
lists, using the RR6 offsets $-2187,-729,-243,-81,-27,0,3,\ldots,27$
first on U and then on V.
$$
(x,0,x,0,x,-w,0^8,u),\qquad(s,-x,0,x,s,w,0^8,v).
$$
Here $0^8$ means eight zeros. Every point used below occurs in the
image. The check verifies membership and all moments directly.

**Equal signs.** Compare the two parallel lines $P(x,x,0,xj,w)$ for
$j=0,1$, each with w taking all three values. For quadratics the sum
along a line depends only on its direction. The first sum minus the
second pairs with $(I_{32},I_{56},L)$ as $(2,1,1)$, excluding degree
two for each. The first line alone kills affine functions and pairs
to 2 with $I_5$. This last bound also holds without supplied signs.
Both remaining indicators vary, excluding constants.

**Opposite signs.** Sum on the line $P(x,-x,0,v,0)$ over v. This
kills affine functions and pairs with $(I_{32},I_{56},L)$ as $(2,1,1)$.
The odd indicator varies.

**No supplied signs.** The following two weights on points with $w=0$
kill every cubic.

| Domain | Weight | Pairings with $(I_{32},I_{56},L)$ |
|---|---|---|
| x,s,u,v independently nonzero | $xsuv$ | $(1,2,0)$ |
| x,s nonzero, u arbitrary, v zero | $xs$ | $(0,0,2)$ |

All 30 coordinates on these sets are linear in the displayed variables.
In the first sum a contributing monomial must use all four variables,
since omitting any leaves its sign summing to zero. In the second it
must use x and s and at least the second power of u. Thus degree four
is necessary for the three targets.

For each of the two special depths take a pair $p,-p$ on that depth
and subtract the pair $q,-q$ at $q=P(1,1,0,0,0)$. The weight kills
affine functions and pairs to 2 with the selected indicator. The
[output](expected.txt) gives both p in the 30-coordinate order.

## Replay

From this directory with Python 3 run

~~~sh
python3 -B check.py ../image/rows.txt | diff -u expected.txt -
~~~

The replay compares both formulas with all 26,376 distinct observations
from 734,832 trials. Multiplicities do not enter interpolation. It checks
every lower witness against all lower-degree monomials by streaming
them over at most 16 points at once. No full evaluation matrix is needed.
Output pairings follow the column order of the first table.
