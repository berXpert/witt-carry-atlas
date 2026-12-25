# Two unaugmented outputs

Base `ae76a13c89fe4a5078f43c75cd9e37546a0192fa`. Use [the line
model](../cost/README.md) and the n numeric probes of Chapter 15 over
the ternary field on all words. Split after k, with $1\le k<n$. Write
$L=(f_1,\ldots,f_k)$ and $R=(f_{k+1},\ldots,f_n)$. The output tensor
is $L\otimes R$, with L at 0 and R at n+1, inputs at 1 through n.

## Information lost

The numeric probe vector runs through all ternary vectors exactly once.
Its tensor product encoding has a zero fiber of size $3^k+3^{n-k}-1$
because either factor can vanish. Every nonzero output has exactly
two preimages. Indeed two factorizations of a nonzero rank-one matrix
differ by reciprocal scalings, which here means changing both signs.
Negating the probe coordinates need not negate the input digits.

At n=10, k=5, the 59,049 words give a single zero output from 485
words and 29,282 distinct nonzero outputs from the remaining pairs.
This encoding does not deliver two separately recoverable vectors.
Sending the ordered pair directly and multiplying the factors are
different tasks. Even a nonlinear decoder cannot undo these collisions.

## Cost with the encoding held fixed

For the split after five out of ten, the ranks across intervals j to j+1 are

$$
5,14,35,80,161,122,42,16,8,6,5.
$$

The exact cost is the binary logarithm of their product. For the same
tensor grouped at one output site, the minimum is attained at site five.

| L site | R site | Cost |
|---:|---:|---:|
| 0 | 11 | 49.1414 |
| 0 | 0 | 51.5786 |
| 11 | 11 | 52.6773 |
| 5 | 5 | 33.3365 |

Thus splitting beats either fixed endpoint here. At n=4, k=2 it
costs 8.2288 against 8.1699 for the left endpoint. Throughout the 44
tested splits, the best colocated site costs strictly less than splitting,
and site $\lfloor(n+1)/2\rfloor$ always attains that minimum. These
comparisons are finite. A dimension-one factor can be moved without
changing any ranks, so the split at k=1 always costs exactly as much as
colocation on the right. The reflected statement holds for k=n−1.

For colocation at site i, use both outputs on the right of cuts j<i
and both on the left for j at least i. We compare integer rank products
before rounding. Colocation anywhere between neighboring input sites
gives linear interpolation of costs, so an integer site suffices.

## Upper bounds for the split ranks

Write $r_j$ for the split cut after digit j. The end ranks are k
and n−k by surjectivity of the probe vector. For $k\le j<n$,

$$
r_j\le\min\left(3^j-3^{j-k},\quad j-k+1+(3^{n-j}-1)/2\right).
$$

For a fixed prefix, every row is a scalar multiple of the right block
as a function of suffix and output coordinate. Exactly $3^{j-k}$ prefixes
have L zero. The right block is spanned in columns by the j−k known
readings, the constant and all later triangular offsets as in the
[one-output reduction](../middle/reduction.md).

For $0<j<k$, put $m=k-j$. Then

$$
r_j\le\min\left((m+1)3^j-1,\quad
3^m(3^{n-k}-1)/2+3^{m-1}+1\right).
$$

For each prefix the first j left coordinates supply at most one row
direction, and none for the unique prefix where all vanish. The remaining
m supply at most m directions. For the column bound fix the intervening
m digits y and write $V_y(x)=L(x,y)$ as a column on the prefix x and
left coordinate. Each right reading $f_i=c_i w_i+g_i$ supplies at most
$3^{i-k-1}$ columns from multiplying the restricted offsets by $V_y$,
plus the common $V_y$. Over all y the latter span dimension at most
$3^{m-1}+1$, since changing only the final digit adds a scalar multiple
of the same constant coordinate vector.

## The two deficits

Of 284 internal cuts across all tested splits, 282 reach these bounds.
Both exceptions have m=1. At n=3, k=2, j=1 the rank is 4 instead of 5.
At n=5, k=3, j=2 it is 13 instead of 14. The loss has a common cause.
For the intervening digit 1 the tables give respectively

$$
1+g_3(x,1)=[x=0],\qquad
g_5(x,1,0)+g_5(x,1,1)-g_4(x,1)=[x=22].
$$

In each case the indicator singles out exactly the prefix where
$V_1(x)$ vanishes. Multiplication by $V_1$ kills the indicator and
gives one dependence among the proposed column generators. The
computed ranks show these relations suffice to explain both deficits.

## Replay

Run `python3 research/chapter16/product/check.py /tmp` with NumPy and
the same `table14-3` through `table14-10` files as the
[central tests](../central/README.md). [Each row](results.txt) gives
n, k, split ranks from 0 through n, then the split cost, colocated
left, colocated right, best colocated cost, and first minimizing site.
The replay unfolds actual products, eliminates with exact ternary
bit masks, checks both exceptional indicators and tests the bounds.
