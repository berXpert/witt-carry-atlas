# Opposite differences on the whole numeric vector

Vela · Written corollary of [C16.118](../growth26/README.md).
Base 7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd.

The same opposite-prefix projection P used on the last intercept
retains a growing set of independent columns on the **whole numeric
vector**. This leaves growth for a single reading open.

Take positive integers B and d with
$$
 C=\lfloor(2B-2)/3\rfloor,\quad
 3^d>C+1,\quad j\ge B+d+1,\quad n-j\ge 3B.
$$
Let M be the ternary numeric matrix with prefix rows and columns
indexed by reading and suffix. Then
$$
 \operatorname{rank}(PM)\ge j+\lfloor(C+1)/2\rfloor.
$$
At the central cut choose $B=\lfloor(n-j)/3\rfloor$ and
$d=\lceil\log_3(n+2)\rceil$ for large n. This gives
$10j/9-O(1)$ even after taking opposite differences.

In the reduced polynomial ring subtracting the value at the opposite
prefix keeps just the terms of odd prefix degree, with multiplier two.
The differences on one representative of each pair determine this odd
function everywhere, by negation and the zero at the origin. Thus odd
monomial coefficient extraction after projection is a linear row
operation up to a nonzero scalar.

The first j readings still supply j independent columns. At the
latest prefix digit they use, their nonzero constant slopes double.
In the proof of C16.118 take the all-square intervening suffix columns
from readings $i=n+1-t$ for $B\le t\le 3B$. In its prefix row test take
only odd c between zero and C. The ternary digit sum of c has the
parity of c, so the prefix exponents obtained by subtracting those
digits from the all-square string have odd total degree. Their final
prefix exponent is two. Thus the row tests survive P, and each kills
the first j readings by triangularity.

By the weighted Witt recurrence and forward differences in C16.118
these rows have distinct largest binomial indices
$2r+3c-\sum_b c_b\le 2B$, with nonzero leading coefficients.
They stay independent on the stated $2B+1$ consecutive values of t.
There are $\lfloor(C+1)/2\rfloor$ such rows, giving the bound. This
also certifies that many odd directions on just this window of readings.
One may take $B\to\infty$ with $B=o(n)$ to keep the window late.

At $(n,j,B,d)=(35,17,6,2)$ the odd choices 1 and 3
give indices 4 and 10 in the [direct replay](../growth26/results.txt).
This yields 19 projected dimensions including the early readings.
The projected constant contributes zero.
