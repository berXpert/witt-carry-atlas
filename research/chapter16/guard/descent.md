# Which repeated sign makes the orders descend?

Take a unit-ending ternary stem s with orders $(m,2m)$. Its delayed
sign is $\\beta=[t^{2m}]B(s)$, either 1 or −1. Under the
[window hypotheses](../revisit/README.md) there is **exactly one**
descent among s011 and s022. It is the one with the **opposite**
sign to the delayed sign at s. For example the positive child of 1
is delayed, and 1022 has orders (13,12) while 1011 has (12,12).

Thus a single cancellation predicts a specific later descent in
this family, without decoding the stem. The proof below defines
a map from qualifying stems to descending words. It does not assume
the converse.

## Proof

Write $a=A(s), f=B(s)$, and at $z=s0$ put $x=A(z), j=B(z), u=C(z)$.
Write $O(>k)$ for order strictly above $km$. The
[cube comparisons](../revisit/README.md) give
$$
x=a+f,\\qquad j=C(s)-afx,\\qquad C(s)=a^3+O(>4),\\qquad
u=f^3+O(>6).
$$
Consequently $x^3-j=afx+O(>4)$ in characteristic three.
For either sign b, substitute $T=j-bx^2$ into the
[one-digit formula for J](../../../exploration/descending.md).
In $A(zbb)=J-bT^2$ the quartics cancel, leaving
$$
A(zbb)=u+x^2(x^3-j)-bj^2+O(>6).
$$
There is no term below $6m$. At degree $6m$ the three contributions
are $\\beta$, $\\beta$ and $-b$, since the leading coefficient
of a is a unit whose square is one. Their sum is $-\\beta-b$.
The second order at zbb is $6m$ by the same block calculation.
Therefore b equal to $-\\beta$ gives strict descent, while the
other choice gives equal orders. The two signs encode different
outcomes even if only the initial cancellation flag was known.

## How far the converse is checked

[Replay](signs.py) checks both continuations of 9,122 unit-ending
ties through length nine. [Counts](signs.txt) compare qualifying
stems of each length with **all** descents three digits later.
Every observed descent through length twelve is obtained exactly
once. The [separate census](early.py) verifies the suffix and stem
on each descent directly. This is finite evidence for the converse,
which remains open at unbounded length. The written forward proof
uses the explicit window hypotheses. The first-exception and
zero-free cases are detailed in the companion study. No Lean proof
of the new implication is claimed.
