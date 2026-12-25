# Independent rank check

Base `827903f1cd2607597cbd700fb732919ec91930ea`. Run
`python3 research/chapter16/review/check.py` from the repository root.
The script uses the standard library and no Atlas tables. It solves the
integral ghost equations by repeated polynomial cubing before reduction
modulo 3, following the Chapter 15 baseline. It includes all words with
leading zeros and keeps all coefficients through degree $3^{n+1}-1$.

Rows are length-$j$ prefixes $u$. Columns are suffixes $v$ of length $n-j$
paired with degrees $0\le k<N$ and, for indicators, a value $c$.
For $x=[t^k]U(uv)$ the numeric entry is $x$ and the indicator is $[x=c]$.
The pairs give the first precision $N$ attaining rank $3^j$ over
$\mathbb F_3$ (numeric, indicator). Column elimination proceeds in degree
order. Once full rank is reached it persists to full precision.

| Interior length | Cut 0 | Cut 1 | Cut 2 | Cut 3 | Cut 4 |
|---|---|---|---|---|---|
| 1 | 2,1 | 5,3 | | | |
| 2 | 2,1 | 5,3 | 14,9 | | |
| 3 | 2,1 | 5,3 | 7,7 | 29,17 | |
| 4 | 2,1 | 5,3 | 7,7 | 14,12 | 83,43 |

These are finite checks. A strict advantage for indicators fails at cut 2
of length 3. In general their span contains the numeric columns since
$x=[x=1]-[x=2]$. For each fixed suffix and degree the three indicators
span exactly the columns $1,x,x^2$, by interpolation over $\mathbb F_3$.

## Summing over suffixes (research argument)

Write $A=U(w)$ and $B=U(w0)-A$. The Atlas one-digit rule gives
$U(w1)=B-A^2$ and $U(w2)=B+A^2$. Hence

$$
U(w0)+U(w1)+U(w2)=A+3B=U(w).
$$

At fixed prefix length and precision each numeric column is a sum of
three columns after appending one suffix digit. Its column space can
only grow. Iteration recovers the original response by summing all
suffix extensions of any fixed length. This does not directly recover
the squared columns. These statements concern linear ranks over the
ternary field and establish no geometric wire bound.
