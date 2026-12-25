# Reading four unit digits from the prefix

Base `5729b70248c4d470b10b837ca3eef96d3420d136`. Research argument
with a finite replay. The calculation extends the [two-digit test](../predict/README.md)
to any number of unit pairs, with decreasing relative precision.

## A recurrence that includes both directions at a tie

Use [the transfer notation](../transfer/README.md). At a prefix v take
$d=\operatorname{ord} A>0$ and assume

$$
\operatorname{ord} B\ge2d,\qquad W_0\ge6d,\quad W_1\ge9d,\quad W_2\ge18d.
$$

For signs p,q put $X=B-pA^2$. The same conditions hold at vpq with
$d'=3d$. In particular **either** p works, even when X vanishes
through degree $2d$. The coordinate update is

$$
\begin{aligned}
 A' &= A^3+pA^4+A^5-qX^2+O(6d),\\
 B' &= X^3+qX^4+O(9d).
\end{aligned}
$$

Here $O(n)$ denotes order at least n. Ghost two gives
$C=A^3+O(6d)$ since its reduction cutoff is at least $6d$.
The [unit identity](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
then gives $B(vp)=A^3+pA^4+A^5+O(6d)$ of order $3d$.
At vp the window $W_0$ and the ghost-two cutoff both reach $9d$,
since $A(vp)=X$ has order at least $2d$. Hence $C(vp)=X^3+O(9d)$,
giving both updates. The new windows satisfy
$W'_0\ge\min(18,21,18)d$ and $W'_1\ge\min(27,27,42)d$
using $W_3\ge3W_1$. Finally $W'_2\ge3W'_0$.

## How many coefficients survive

Suppose A and B are supplied below $d+h$ and $2d+h$ respectively,
where $d/2\le h\le2d$. The same formulas give the new coordinates
below $d'+h'$ and $2d'+h'$ with

$$
h'=d+h.
$$

Indeed X is known below $2d+h$. Cubes triple the input error
order in characteristic three, so the relative gain there is $3h$.
The fourth power of A and square of X each give at least $d+h$
relative to the new A order. The fourth power of X gives $2d+h$
relative to $2d'$. Taking the minimum with the two remainder bounds
yields the claim. This precision suffices for both signed children
below $2d'+h'$. After k pairs, $h_k=d_k/2+(h_0-d_0/2)$.
Thus the excess of precision above half the current depth is conserved.

For four digits start with $h=2d$. The two updates give
$(d',h')=(3d,3d)$ then $(9d,6d)$. The two signed readings at the
endpoint are determined below $24d$ by A and B below $3d,4d$ at
the prefix. A zero through this window certifies only a lower bound.

## Finite comparison across eight states

The [length-17 panel](../cover/frozen.txt) has 246 words. Four have a
zero in the last four positions. Ten more fail the window test.
The remaining 232 descend from 76 representative length-13 prefixes.
Classify by the state of [cover A](../language/cover.dfa.txt) at
length 13. Alerts are the union of A and B, so state 1 can still
have B alerts. The comparison concerns failure **at the endpoint**.
First failure also needs a check of the earlier path.

| State | Alerts | Failing alerts | Controls | Failing controls |
|---|---:|---:|---:|---:|
| 1 | 12 | 10 | 12 | 0 |
| 4 | 38 | 30 | 34 | 0 |
| 6 | 16 | 12 | 16 | 0 |
| 12 | 12 | 12 | 12 | 0 |
| 13 | 12 | 12 | 12 | 0 |
| 16 | 14 | 12 | 14 | 0 |
| 21 | 4 | 4 | 4 | 0 |
| 24 | 10 | 10 | 10 | 0 |

All 928 signed readings match after censoring at the cutoff. Only two
reach it, both at 34992 opposite a delay of 34263. The archive gives
34993 for both. The strict inequality is sufficient to certify a
failure. All 232 endpoint decisions are therefore determined.
Of the 102 failures, 98 are marked first in the archive.

From the repository root, use the [prefix tables](../predict/README.md)
`atlas1` through `atlas13` in the directory supplied as the first argument.

```sh
g++ -O3 -std=c++17 research/chapter16/unitstates/replay.cpp -lgmp -o /tmp/unitreplay
python3 research/chapter16/unitstates/check.py /tmp /tmp/unitreplay
```

The [driver](check.py) uses the prefixes for windows and the
[engine](replay.cpp) uses truncated ghost arithmetic at the prefix
only. The measurements enter after the calculation. This is a
retrospective comparison on the same selected panel.
