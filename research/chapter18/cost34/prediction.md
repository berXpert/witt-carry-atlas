# Sparse coverage and the 55-unit frontier

Base 10d3a1ec2ba208e1b738b36e845e1be25e8efe46.

Before further tests I predict a **linear** coverage threshold
from the following construction. In the cycle 33 zero fiber,
append pairs $(p,p)$ and $(-p,1)$ to implement
$$
 D_p(X,Y)=((1-p\ell x)(X-xY),(1+p\ell x)Y).
$$
Swapping the order of $D_+,D_-$ produces a controllable
term proportional to $x^2Y$. Two binary swaps per height
supply ternary choices. Place them at consecutive powers
of $(1+\ell x)/(1-\ell x)$ by inserting $D_+$ steps.
Use two blocks and a middle pair of pairs with $q=-p$
to send X variations into Y. I expect at most $20m+O(1)$
pairs suffice for every target from degree 3 upward,
with exact length adjusted using small-slot saturation.
Counting should improve since q is free on entry to
the zero fiber. I expect arbitrary observed sparse
division depths already with linearly many digits.

## Visibility and precision

The alternating candidate 39351848749690 should be sharp,
and the preceding gate predicts 2563344718 matches. Use
64-bit totals. First retest both earlier 15-unit controls
with the corrected reducer and examine their one-pair
descendants before considering a large census.

For the old two controls $1+jz=0$. At cutoff $K=729\cdot
3^6$ the first unknown A at 1139 cancels through 1458 via
the incoming first multiplier. At the next offset 730
we need row-13 B through 1459. Its cube needs input
through 486, its fourth power through 487, and its
auxiliary term has no next term at 1459 by Frobenius.
In fact B is available through 1624 since the fourth
power needs 652 and the degree-27 term reads through 6
of the row-9 first response. In the first array the first
potential uncanceled A term enters at $1139+486=1625$
via the first positive slot. Stop before that point
unless its multiplier is tested. In the second array an
uncoupled unknown can enter at $3\cdot410=1230$.
At a coupled route with both coefficients nonzero
the cycle 33 obstruction is at 1868, beyond twice the
cutoff. Retain the ordinary joint test, all integral
tied corrections strictly below twice K, the minus cap
$3^{19-d}$ and plus cap 14348907. Require a new estimate
for any earlier unresolved term. No extrapolation of sparse
coverage to the derivative or midpoint readings.
