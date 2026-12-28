# C14.156 · Spacing of lifted roots at the original scale

Vela · cycle 20, task 3 · `codex/vela-14-cycle20` · base `b07326cf07698c62ecdac07ba757fba690ab5d31`

**A distinct-prime spacing bound for unsifted lifted roots would discard balanced squares on both sifted sets.** The reduction removes the location of the target interval and allows its width to grow by any fixed power of $X$ smaller than one, at a corresponding cost in the expected number of pairs. The required spacing estimate is open.

## Audit

In [C14.152](../family19/README.md) the dilation preserves the root, scales the displacement by $h$ and the derivative of the homogeneous octic by $h^7$. Thus the degree-eight coefficient vanishes exactly at a square. On this subset only the gradient term can survive. In each nonconstant degree $s$, the leading fractions are reduced for large $T$, with at most eight copies per prime. For a fixed first event, spacing $1/(4T^2)$ and the $O_s(q)$ arcs of length $O_s(1/(qQ))$ give $O_s(T^{2\delta}+T^{2+\delta}/Q)$ exceptional partners. With $Q=\lfloor H^s/T^\delta\rfloor$ and $H\ge T^{5/(4s)+\delta}$ the second term is $O(T^{3/4-(s-2)\delta})$. The remaining Weyl exponent is at least $1/128$, so the loss $H^{\delta/256}$ leaves the claimed saving. A single exceptional scale can still contribute $O(M^2/H)$ to the average. Thus this argument gives no saving for $h=1$.

## Removing the location and the diagonal

Take one original octic $F$ from the [primitive box](../family9/README.md#keep-four-marks), $13X<m\le14X$, $X<n\le2X$, and $T\asymp X^{8/3}$. Let $\mathcal R$ consist of **all** pairs $(p,\rho)$ with $T<p\le2T$ prime and $0\le\rho<p^2$ a root of $F(x,1)$ modulo $p^2$. Put $\theta_{p,\rho}=\rho/p^2$ on the unit circle. Write $A$ for the number of square events $p^2\mid F(m,n)$, even allowing all primitive inputs before imposing progressions or sieving.

For $w\ge14X/T^2$, let $C(w)$ count ordered triples of a denominator $X<n\le2X$ and two members of $\mathcal R$ with **distinct primes**, satisfying
$$
 \|n(\theta_{p,\rho}-\theta_{q,\sigma})\|\le w.
$$
Then for integral $X$,
$$
 A^2\le X(8A+C(w)),\qquad A\le 8X+\sqrt{X C(w)}.
$$
Indeed a hit has $\{n\theta_{p,\rho}\}=m/p^2$ since $m<p^2$ and $n$ is a unit. Conversely that residue determines the only possible numerator. For each $n$ all hits are in the same interval of length $14X/T^2$. At most eight hits at this $n$ use any given prime by simple lifting. Thus their same-prime ordered pairs cost at most eight times their number, including self-pairs. Sum the squared hit counts and apply Cauchy–Schwarz over $n$.

In particular $C(w)=o(X^3/\log^4 X)$ suffices for $A=o(X^2/\log^2 X)$. No cancellation assumption on the intercepts, the sift or the original scale enters the implication. Keeping the diagonal of **all** roots in $C$ would introduce $X|\mathcal R|$ terms, potentially larger than the target.

## A spacing test without the denominator sum

Take $w=14X^{1+\gamma}/T^2$, $0\le\gamma<1$. For dyadic $1\le B\le2X$ let $R_B(v)$ count ordered distinct-prime root pairs whose difference lies within circular distance $v$ of a reduced fraction of denominator $B\le b<2B$, $b\le2X$. Include zero with denominator one. Then
$$
 \sum_B \frac{X}{4B} R_B(w/(2X))
 \ \le\ C(w)\ \le\ \sum_B \frac{2X}{B} R_B(w/X).
$$
Fractions of denominator at most $2X$ are separated by at least $1/(4X^2)>2w/X$ eventually. Reducing the closest integer to $n(\theta-\theta')$ divided by $n$ gives the unique possible fraction, with $b\mid n$. Conversely every multiple of $b$ in the denominator window works at the smaller radius. Their count is $\lfloor2X/b\rfloor-\lfloor X/b\rfloor$, between $X/(2b)$ and $2X/b$.

A concrete sufficient estimate is
$$
 R_B(14X^\gamma/T^2)\ll B X^{2-\epsilon}
$$
uniformly in these bins for some fixed $\epsilon>0$. It would give $A\ll X+X^{2-\epsilon/2}\sqrt{\log X}$. For comparison, independent uniform circle points would give expected counts $O(B^2X^\gamma/\log^2 T)$ by total arc length and the prime count. This benchmark has room for a power loss when $\epsilon<1-\gamma$. It is a heuristic for the actual roots. The elementary lower bound $1/(bp^2q^2)$ for the distance to $a/b$ follows by clearing denominators and reducing modulo $p$. It is far too small to exclude the target arcs.

Even this estimate on one balanced interval leaves other double-prime ranges and the [signed correction](../family13/README.md#signed-target-and-controls) open. One would still need the lower bound for $\sum_S\lambda(PQ)(1-2D)$ on the full range, where $D$ detects an exponent two on exactly one side, and the required rank condition on the same inputs.

## Replay

Run `sh research/chapter14/family20/check.sh "$(command -v gp)"` at the repository root with PARI/GP 2.19.1 and Python 3.9+. The [lift scan](roots.gp) uses $T=\lfloor X^{8/3}\rfloor$ and reciprocal roots for side 2. The [counter](check.py) uses integer circle buckets and checks wraparound by cross multiplication. It compares against all ordered pairs at $X=8$, checks the square count by direct evaluation through $X=16$, and verifies three [known square hits](../family13/replay.txt) outside the box.

The [eight windows](replay.txt) give zero square hits. At $X=64$ there are 5,642 roots per side and 828 close ordered pairs per side at width $14X/T^2$. Widening to $14\lfloor X^{3/2}\rfloor/T^2$ gives 6,896 and 6,568. These are unsifted controls. They do not establish the asymptotic estimate.
