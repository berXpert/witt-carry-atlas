# C. Missing powers at the original point

[Roadmap](../ROADMAP.md) · [Open questions](../../OPEN-QUESTIONS.md#which-first-orders-are-forbidden) · [Run law](../../ternary/orders/run-law.md)

The conjecture is $o_0(A_w)\ne3^h$ for every normalized ternary word and every $h\ge1$. In the quotient coordinate it asks about $o_1(\bar A_w)$. The family realizing all powers at the other point does not decide it.

A control experiment shows why reflection alone is insufficient. The invariant polynomial $(z-1)^m$ pulls back to $(t(t+1))^m$, with order $m$ at the original point for **every** positive integer $m$. Such a polynomial need not be reachable by a Witt word.

Combine the [formal weight and gap restrictions](../../lean/STATUS.md#milestone-055-results) with the Taylor coefficients at $z=1$. A useful new obstruction must exclude some invariant polynomials that pass the old weight tests. Keep the [exceptional-zero problem](../../OPEN-QUESTIONS.md#can-a-zero-raise-the-order-by-half-or-more) separate unless its hypotheses are verified.
