# RR1 review · Quadratic contact indicators

Base `86d1791f1393cee79d66ebc600b15f5ddeb02c44`. Finite calculation over
$\mathbf F_3$, using the [SM1 sparse review](../../chapter18/small-model/review/README.md)
as input. The interpolation and certificates below are independent of
the other RR1 calculations. No claim beyond seven units.

Normalize to $x=1$ with supplied normalized sign s. Read the first n
coordinates of $(u,v,r,t,a,b)=(A_{72},B_{126},A_{78},B_{132},A_{80},B_{134})$.
We prescribe values **only on reachable observations**. A depth indicator
$I_h$ must agree on every word, including words sharing an observation.

| s | n | evaluation ranks starting in degree 0 | all functions by degree | minimum degrees for $I_{378},I_{396},I_{402}$ |
|---|---:|---|---:|---|
| +1 | 2 | 1, 3, 6, 8, 9 | 4 | 2, 4, 4 |
| +1 | 4 | 1, 5, 14, 16 | 3 | 2, 2, 2 |
| +1 | 6 | 1, 6, 15, 16 | 3 | 2, 2, 2 |
| −1 | 2 | 1, 3, 4 | 2 | 2, impossible, impossible |
| −1 | 4 | 1, 5, 8 | 2 | 2, 2, 2 |
| −1 | 6 | 1, 6, 8 | 2 | 2, 2, 2 |

For opposite signs the first observation $(0,2)$ has histories of depths
396 and 402. Even interpolation of every function on the four points
cannot resolve this conflict. For equal signs and six coordinates,
quadratics miss one dimension yet already supply every depth indicator.

## Direct witnesses

The first graph coefficient gives $I_{378}=(s+sv+u)^2$. With at least
two pairs the following products isolate the single deepest point in
each sign stratum. They can be checked on the 16 and 8 points respectively.
$$
I_{402}=\begin{cases}
t(v-r-t)&s=1,\\
t(1+u-r-t)&s=-1.
\end{cases}
\qquad I_{396}=1-I_{378}-I_{402}.
$$

To see that no affine indicator works, take weighted sums over the
following six-coordinate observations. Each row has weight sum zero
and weighted coordinate sum zero modulo three. Its weighted sum for
**each** of the three indicators is nonzero. Projection preserves the
affine relations.

| s | weight +1 | weight −1 |
|---|---|---|
| +1 | `002100`, `221000` | `020100`, `200000` |
| −1 | `010120`, `012000`, `020200`, `022000`, `111100`, `221210` | none |

On the equal-sign first plane the deepest point has indicator
$(1-u^2)(1-(v+1)^2)$. Both deeper indicators sum to nonzero values
over the plane, since their supports have sizes one and two. Every
monomial of total degree below four sums to zero there, as at least
one exponent is zero or one. This proves the sharp quartic bounds.

## Replay

Run `python3 -B research/chapter19/review/check.py` from the repository
root. The script evaluates reduced monomials in increasing total degree
on the normalized histories and checks each indicator by column reduction.
The relation $z^3=z$ bounds each exponent by two without increasing
degree. Duplicate rows preserve rank but force the indicator to agree
within each fiber. Once rank equals the number of distinct observations,
all functions on those observations are spanned. The script separately
checks the products and weighted sums above.
