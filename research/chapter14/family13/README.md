# C14.128 · Counting slopes with one or two square conditions

Vela · cycle 13, task 3 · `codex/vela-14-cycle13` · base `3e2ae8daccc42037eb7194a9ca3a145a31d41815`

**A second argument removes a logarithm from the per-cofactor bound in C14.124.** On the sifted sets the upper cutoff for a repeated prime becomes $X^3(\log X)^{1/2+\epsilon}$ for any fixed $0<\epsilon\le1$. The exponent of $X$ remains three. This internal argument uses a larger sieve on projective slopes. It also explains why combining the two local square tests still leaves a counting problem.

## Independent check of the determinant

Use [the fixed marks and box](../family9/README.md#keep-four-marks), either set $S=T,T_\Omega$ of [C14.120](../family11/README.md) and the original octics $A_h,B_h$. Independently recomputing the [C14.124 determinant](../family12/README.md#extra-divisibility) gives
$$
 E/N=(r-2)/2+2/(r-1),\qquad (N-1)/2=r-3/2.
$$
The two triangular substitutions preserve the determinant and the auxiliary prime avoids $w$, so the divisors multiply. With $D=14e^5X/\sqrt w$, their geometric mean per row divided by the entry bound times $N$ is at least a constant times $e^{5r}/(N X^{3/2} w^{1/4})$. This tends to infinity for $w\le X^2$. At the old endpoint $D/\log X\to\infty$, which suffices for the averaging over good primes. The root count is bounded uniformly because there are at most twelve distinct unmarked primes and the marks occur once. This confirms the former estimate, including its dependence on the sifting conditions. Below we bypass the determinant entirely.

## Pairwise collisions

Fix one equation $F=w y^2$, or both $A_h=w_A y_A^2$, $B_h=w_B y_B^2$. Write $R$ for the product of the specified cofactors and $j=1,2$ for the number of equations. The two sides are coprime by the resultant and primitivity. Hence there are $O_M(1)$ root classes modulo $R$ by CRT, and $n$ is a unit modulo $R$. Work in one class with $N$ distinct pairs. Every cross difference $m_i n_l-m_l n_i$ for $i\ne l$ is nonzero by primitivity, divisible by $R$, and at most $28X^2$ in absolute value.

At a prime $b>3$ away from $R$ and the fixed bad primes, the allowed projective slopes number at most
$$
 H_b=b/2^j+O(\sqrt b).
$$
Indeed a finite slope requires the quadratic character of each $w_F F(t,1)$ to be zero or one. Off the roots multiply the indicators $(1+\chi)/2$. The affine character sums for the octics and their product are bounded by $7\sqrt b,7\sqrt b,15\sqrt b$ by [Weil's character sum bound, Theorem 2.2](https://people.cs.uchicago.edu/~laci/reu02/paley.pdf#page=3). The polynomials are squarefree and coprime at good primes. Allow the roots separately and add one point at infinity. Take the implied constant positive and fixed in the upper bound $H_b$.

Put $B=\max(1,28X^2/R)$. At each good $b\le Z$ at least $N^2/H_b-N$ ordered distinct pairs collide by Cauchy–Schwarz. Each collision consumes a prime divisor of the cross difference divided by $R$. Thus for $N>0$
$$
 N\left(\sum_b\frac{\log b}{H_b}-\log B\right)
 \le \sum_b\log b-\log B .
$$
The first sum is $2^j\log Z+O_M(1)$ by the prime Mertens estimate, since $\sum_b(\log b)b^{-3/2}$ converges and only boundedly many primes are excluded. The right side is $O(Z)$ from above. Set $Z=C_M B^{1/2^j}$ with the constant large enough to leave at least one in parentheses. Including all root classes gives
$$
 N_{\rm total}\ll_M 1+(X^2/R)^{1/2^j}.
$$
In particular there is no $\log X$ factor for a single twist. For two twists the fourth root improves the square root when $R<X^2$. When $R>28X^2$ there is at most one pair per root class already by cross multiplication.

## Where the saving stops

For one cofactor $w\le W$ the [rough cofactor sum](../family12/README.md#summation-and-remaining-signs) gives $\sum w^{-1/2}\ll_M 1+\sqrt W/\log X$. For $W\le X^2$ the constant term in the collision bound is absorbed by $X/\sqrt w$. Taking $W=C_F X^2/(\log X)^{1+2\epsilon}$ bounds all pairs with $y\ge U=X^3(\log X)^{1/2+\epsilon}$ by $O_{M,\epsilon}(X^2/(\log X)^{2+2\epsilon})$.

Now take a dyadic interval $W<w\le2W$ with $W>X^2$, $F=w p^2$ and $p$ prime. There are $O_M(W/\log X)$ candidate cofactors by the same rough sum (valid up to $X^5$ by the same bounded log ratio). Each has boundedly many classes. Conversely $p\asymp X^4/\sqrt W$ and each root modulo $p^2$ accommodates at most one pair once $p^2>28X^2$. In the remaining range this gives
$$
 \#\text{occupied classes}\ll_M
 \min(W,X^4/\sqrt W)/\log X .
$$
At $W=X^\alpha$, $2<\alpha<4$, the power loss relative to $X^2$ is $\min(\alpha-2,2-\alpha/2)$, worst at $\alpha=8/3$ with loss $2/3$. Even at the endpoints there is a missing logarithm relative to the guaranteed sifted mass. Counting by the original pairs caps the count at $O_M(X^2)$, with bounded multiplicity since each octic has boundedly many such $p$. This cap gives no saving. These are losses of upper bounds, not lower bounds on actual occupancy.

For a double on each side, both cofactors in this range give $R>X^4$. The stronger local restriction still pays one per class and the direct product of cofactor counts costs $O_M(W_AW_B/(\log X)^2)$. Using just one side gives the preceding minimum. For a double on only one side there is no prescribed second twist to exploit. In particular the two-sided count alone cannot settle the sign.

## Signed target and controls

Take $L=X^2/(\log X)^{1+\epsilon}$ and the new $U$. The small-prime estimate of C14.124 and $L^2>U$ retain the [signed formula](../family11/README.md#the-missing-signed-estimate) with error $O_{M,\epsilon}(X^2/(\log X)^{2+\epsilon})$. With $D$ the indicator of an exponent two in $(L,U)$ on exactly one side, it still suffices to show
$$
 \sum_S \lambda(PQ)(1-2D)\ge -(1-\delta)|S|
$$
for a fixed $\delta>0$. Neither this estimate nor the rank test on the same parameters follows from the collision count.

Run `sh research/chapter14/family13/check.sh "$(command -v gp)"` with PARI/GP 2.19.1 and Python 3.9+. The [controls](check.gp) rerun C14.124 and test all 166 primes from 5 through 997 for both octics and the product, including four joint sign choices. Separately they lift all roots modulo $p^2$ for $X<p\le4X$, $X=1000,2000,3000$, scanning primitive $6\mid m$, $6n\le m\le X$, $n>0$, $w>X^2$, $p\nmid w$. Since $m<p^2$ the least residue is the only candidate. The [three hits](replay.txt) are unsifted controls in a different box. They test the large-cofactor arithmetic and carry no density implication.
