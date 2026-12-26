# Why the last digit moves 972 and 990 together

In the twelve-digit census, change only the last digit of the
**gap-zero endpoint** of a vulnerable pair. Its flag stays fixed.
At most two coefficients change through degree 990. One of them is
always 972, and a residue computed from the digits decides whether
990 also changes. The same calculation works at every even length
in the two seed families.

## Digit rule

Use the [seed family and notation](../ancestry/README.md). Start with
120 or 210 and a unit b in the fourth position. Let $s$ be the first
digit. Work in the ternary field. Start with $\beta=b$ and $h=0$.
For each pair $p,q$ of units **except the last pair**, update in order

$$
\beta\gets\beta-p,\qquad
h\gets h-b\beta(p-q\beta^2).
$$

Write d for the order before the final pair. If its first digit equals
the current $\beta$, the completed word has gap zero. The response
with last digit 1 minus the response with last digit 2 is

$$
t^{9d/2}+s h\,t^{55d/12}
\quad\text{through degree }55d/12.
$$

Omit the second term when its exponent is nonintegral. At length six
this happens with $h=0$. At lengths 12 and 14 the two degrees are
(972,990) and (2916,2970), respectively. At length 12 the digit test
predicts one changed position on 72 of the 160 eligible sibling pairs.
It predicts two positions on the other 88. These are same-label pairs.
The connection to protection comes from comparing both siblings to
a third word of opposite flag.

## Research proof

The leading coefficient of A is $-b$. For the residual $Z=B-\beta A^2$,
the stronger invariant is

$$
Z=-s\,t^{9d/4}+h\,t^{7d/3}
+\text{terms of degree strictly above }7d/3.
$$

The seed orders and signs follow by integer ghost arithmetic through
degree 18. The second exponent at the seed is 56/3, so h starts at zero.
Append a unit pair and set $\gamma=\beta-p$, $X=B-pA^2=Z+\gamma A^2$.
The [two-unit expansion](../../chapter16/states/README.md) with the
[seed window bounds](../ancestry/README.md) gives

$$
A'=A^3+L+O(9d/2),\qquad L=pA^4-qX^2,\qquad B'=X^3+O(8d).
$$

Here $O(m)$ starts at degree m or later. The leading coefficient
of A is preserved. The coefficient of L at degree $4d$ is
$p-q\gamma^2$, possibly zero. Subtract $\gamma(A')^2$ from $B'$.
Through degree $7d$ this leaves $Z^3+\gamma A^3 L$, since $-2=1$.
The new depth is $3d$, so cubing transports both residual terms to
the required degrees. The product changes only the second coefficient
and adds $-b\gamma(p-q\gamma^2)$. This is the stated update.

Finally if $p=\beta$ then $X=Z$. The exact signed child formula gives
the difference $-2X^2=Z^2$. Squaring the invariant gives precisely the
two terms claimed.

## Effect on vulnerable pairs

The rows count how the old distance changes when we flip the gap-zero
endpoint and keep the other endpoint fixed. The calculation uses the
two-term rule, then independently compares with the family rows.

| Old distance | New 1 | New 2 | New 3 | New 4 | New 5 |
|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 12 | 4 | 0 | 0 |
| 2 | 12 | 2 | 5 | 2 | 0 |
| 3 | 4 | 5 | 14 | 15 | 3 |

Thus all 16 distance-one pairs generate another vulnerable pair.
All 37 pairs of distance one or two have nonzero h. The latter is a
finite observation. The law explains the two outer degrees without
assuming it explains the interior degrees 984 and 988.

Run `python3 flip.py FAMILY_DIRECTORY WITNESSES_TSV` and compare with
[results.txt](results.txt). Use f6 through f14 from the even-length
[family run](../scale/README.md) and the [witnesses](../twelve/witnesses.tsv).
The cutoffs for lengths 8 and 10 extend beyond their first flag
endpoints to test the specified boundary. Python 3.10+ suffices.
