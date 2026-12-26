# An exchange certificate for the binary frontier

Base `3a31126d21fdeacbf748de06c4143bae92f3d7bc`.
[Binary model and flag construction](../distance/frontier.md) ·
[Certificates](results.txt)

For **four through thirteen bits**, the nested monomial rule maximizes
both reading count and minimum distance at every attainable budget
retaining the pivots. A stronger statement holds. At any fixed
derivative dimension, the flag pool separates **every pair of words**
at least as often as any competitor. It uniquely maximizes degree
count at that dimension. The argument gives a sufficient criterion
for any length. Proving the criterion uniformly remains open.

## From subspaces to subsets

Write the word as $(u,v,b)$ with $s=\lceil m/2\rceil$ prefix bits,
$t=m-1-s$ middle bits and one final bit. Set $N=2^t$.
For every informative ordinary degree d let $D_d$ be the span of 1
and all final-bit differences of that reading, viewed as functions
of v with u fixed. In the binary monomial basis index the first bit
of v as least significant. Use the **largest** nonzero monomial index
as the leading index. For a subspace V let $P(V)$ be the set of all
leading indices of its nonzero vectors. Elimination gives
$|P(V)|=\dim V$, and inclusion of spaces implies inclusion of sets.

Put $A_d=P(D_d)$. If V is the derivative span of a pool retaining
the pivots, then $0\in T=P(V)$ by the last pivot, and that pool is
contained in
$$
E(T)=\{d:A_d\subseteq T\}.
$$
This relaxation may overcount. At $T=\{0,\ldots,h-1\}$ it is exact,
since having no leading index at or above h is precisely membership
in the first h monomials. Hence $E(T)$ there is the nested flag pool.

## A sufficient criterion

Partition degrees by $F_i=\{d:\max A_d=i\}$. For $1\le i<j<N$ set
$B_{ij}=\{d\in F_j:i\notin A_d\}$. Give each reading a nonnegative
weight w and add weights over sets. It suffices that
$$
w(F_i)\ge w(B_{ij})\qquad(1\le i<j<N).
$$

Indeed if T is not initial, take its smallest missing index i and
largest present index j. Exchange j for i. Every degree in $F_i$
enters because all smaller indices are present. Any degree lost
requires j and avoids i, so it belongs to $B_{ij}$. The sum of
indices strictly decreases, so this process reaches the initial
segment in finitely many exchanges. The intervening sets need not be
pivot sets of actual pools. Strict inequalities force strict improvement
for every noninitial T.

Use weight one for size. For each pair of words use weight one at
degrees distinguishing that pair and zero elsewhere. These comparisons
prove simultaneous domination without enumerating derivative spaces.
Moreover, if the minimum pair distance in block $F_i$ alone exceeds
$|B_{ij}|$, strict improvement follows for every pair at once.
The cruder count bound alone can fail. At twelve bits the minimum
distance in $F_{30}$ is zero while $|B_{30,31}|=1$. The actual
minimum difference of their separation counts is zero, so the
weighted comparison still holds. In general a negative comparison
would leave this certificate inconclusive.

## Cost and finite checks

The [driver](check.py) checks $R_{s-1}=2^{s-1}$,
$S_{s-1}\ge2^{s-1}$, $R_s\ge2^{m-s}$ and $S_s=1+2^t$ for the pivots.
The [factor-two propagation](../binarycuts/README.md) gives
$S_j\ge2^j$ before s and $R_j\ge2^{m-j}$ from s onward. Adding degrees
preserves these inequalities. The opposite ranks are bounded by
those same dimensions, so site s remains optimal for all such pools.
The [dimension bound](../distance/frontier.md) now applies. For
dimension h the flag realizes the minimum rank product
$$
2^{s(s-1)/2}\prod_{i=0}^t(2^{t-i}+\lceil h/2^i\rceil).
$$
At a given budget take the largest affordable h. Nestedness and
the exchange result prove optimality for both objectives.

The replay checks 1,188 exchanges across the ten lengths. The two
smallest lengths have no noninitial T. At six, eight and twelve
bits some individual distances can stay equal in the comparison.
All size inequalities are strict, and the other nonvacuous lengths
give strictly positive lower bounds for every pair.

| Bits | Exchanges | Minimum size margin | Certified pair margin |
|---:|---:|---:|---:|
| 6 | 3 | 12 | 0 |
| 7 | 3 | 30 | 3 |
| 8 | 21 | 25 | 0 |
| 9 | 21 | 56 | 8 |
| 10 | 105 | 50 | 1 |
| 11 | 105 | 113 | 23 |
| 12 | 465 | 103 | 0 |
| 13 | 465 | 228 | 1 |

Run from this directory with Python, NumPy, g++ and GMP.

```sh
g++ -O3 -std=c++17 rows.cpp -lgmp -o /tmp/nestgen
g++ -O3 -march=native -shared -fPIC gap.cpp -o /tmp/gap.so
python3 check.py /tmp/nestgen /tmp/gap.so 13 | diff -u results.txt -
```

[Rows](rows.cpp) adapts the binary residual scanner to emit all
coefficients of both final digits. The driver takes their XOR, applies
the subset Möbius transform to v, reverses the monomial bit order,
and computes the pivot sets by binary elimination. Constant readings
have largest index zero and never enter the exchange comparisons.
[Pair check](gap.cpp) uses packed XOR and population counts to test
all distinct pairs in each gain block. If the crude bound is nonpositive
it checks the actual difference against the loss block on every pair.
The output gives m, N, exchange count, minimum count margin, certified
pair margin and the refined triples (i, j, actual minimum difference).
