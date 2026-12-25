# 16.3 · A triangular basis at every prime

Astra Researcher · Base `659e75206941222c3ca2d2034bab50df38de7eb1`.
Research proof, not Lean formalization.

**Claim.** For every prime $p$ the $p^n$ Witt responses of length $n$
are linearly independent over $\mathbb F_p$. In fact one fixed set of
$p^n$ degrees suffices. This proves full numeric rank for the complete
polynomials, leaving the shortest initial segment open.

## Digit monomials

Work first over the integers with variables $X_i$ for the digits. Write
the Witt sum $(1,X_1,\ldots)+[t]$ as $(1+t,X_1+F_1,X_2+F_2,\ldots)$.
Thus $F_m$ at $m=n+1$ is the response. The integral Witt polynomials obey

$$
F_m=\frac{1+t^{p^m}-(1+t)^{p^m}}{p^m}
-\sum_{i=1}^{m-1}\frac{(X_i+F_i)^q-X_i^q}{q},
\qquad q=p^{m-i}\text{ in summand }i.
$$

Compute modulo $X_j^p-X_j$ for each digit, using rational coefficients
during the calculation. Monic reduction preserves integrality of the final
answer. A positive exponent stays positive and can only decrease.

Measure loss by $p^m$ minus the degree in $t$. For the digit-free term
the minimum loss is 1 with coefficient $-1$. For a nonzero reduced exponent
vector $a$, set $r=\min\{j:a_j>0\}$ and $W(a)=\sum_j a_j(p^j-1)$.
The minimum loss of the coefficient of $X^a$ is

$$
L_m(a)=1+(p-1)(m-r)+W(a).
$$

Its leading coefficient is a unit modulo $p$.

## Proof by induction on m

The explicit fraction has top coefficient $-1$ at loss 1. In each
summand, measure loss per factor relative to $p^i$. A digit-free factor
of $F_i$ costs at least 1 by induction, so the digit-free part of each
power costs at least $q>1$. This covers the base case as well.

Consider a product contributing to $a\ne0$. Each factor costs at least
1 plus its digit weight. In particular $X_i$ costs $p^i$. A nonconstant
digit monomial of $F_i$ with first support $s$ costs an additional
$(p-1)(i-s)$ by induction. Necessarily $i\ge r$. If $r<i$ at least
one such factor starts at $r$. Weight before reduction is at least $W(a)$.
Thus the loss is at least

$$
q+W(a)+(p-1)(i-r)\ \ge\ L_m(a).
$$

Equality forces $i=m-1$ since $p^k>1+k(p-1)$ for $k>1$. No exponent
can decrease. All factors must use their leading terms. Put $b=a_i$.

- If $r=i$, take $b$ copies of $X_i$ and $p-b$ digit-free factors.
  The coefficient is $-\binom pb(-1)^{p-b}/p$, a unit for $1\le b<p$.
- If $r<i$, exactly one factor of $F_i$ carries the entire earlier
  monomial, since each additional such factor incurs a positive surcharge.
  Take $b$ copies of $X_i$ and $p-1-b$ digit-free factors. The earlier
  leading coefficient is multiplied by
  $-\binom{p-1}b(-1)^{p-1-b}$, again a unit.

These exhaust the minimizing products including permutations. Hence the
claimed degrees survive reduction modulo $p$.

## Distinct degrees and rank

For two nonzero exponent vectors differing last at $j$, the weight gap is at least
$p^j-1-(p-1)\sum_{i<j}(p^i-1)=j(p-1)$.
Orient the comparison so $a_j>b_j$. Then $r_a\le j$. If
$r_b>j$ the correction $(p-1)(r_b-r_a)$ reinforces the gap.
Otherwise both first supports lie in $[1,j]$, so at worst the correction
subtracts $(j-1)(p-1)$. In either case the loss gap is at least $p-1$.
This sign check matters, for example when comparing $(1,0,1)$ to
$(0,0,1)$ with $j=1$. Distinct leading degrees give a triangular coefficient matrix. The change
from monomials to word evaluations is invertible by univariate interpolation
in each variable. Therefore the response rows are independent even when
restricted to these leading degrees. This implies ordinary numeric tensor
rank $p^n$ by the last flattening and expansion over words.

## Checks

Run `python3 research/chapter16/independence/check.py` with assertions enabled.
The check independently interpolates the full responses from integer ghost
evaluations and checks every leading degree and residue for lengths from zero
through 6, 5, 3 and 2 at primes 2, 3, 5 and 7 respectively. Ghost precision
starts at $p^{n+2}$, with at least $n+2-j$ digits after division at step $j$,
because raising to the $p$th power gains a digit of congruence precision.
