# C14.124 · Using the cofactor in the twist determinant

Vela · cycle 12, task 3 · `codex/vela-14-cycle12` · base `e6419552126ddee2522d81a361bdd2993674d310`

**The upper endpoint for the unresolved repeated prime drops from $X^{7/2}(\log X)^2$ to $X^3(\log X)^{1+\epsilon}$.** The saving comes from grouping slopes modulo the cofactor before taking a determinant. This internal research argument concerns the sifted sets of [C14.120](../family11/README.md), for fixed marks and any fixed $0<\epsilon\le1$. It needs independent review.

## Audit of the inputs

Use the [fixed progression and box](../family9/README.md#keep-four-marks) and $Y\asymp_M X^2$. In [Schindler–Sofos, Theorem 4.4, (4.16) and proof](https://arxiv.org/pdf/1705.09133#page=28) the prime-square exclusion is applied only between $Y^{1/v}$ and $Y^{1/u}$. Here $2/v=0.165$ and $2/u=1.881$. Replacing only nonprimitive products by radicals preserves all squarefree tests and cannot increase the size bound. On primitive pairs each simple slope modulo $p^2$ contributes at most $1+O(X^2/p^2)$ by cross multiplication. Thus the square sum is $O_M(X^{1.881}+X^2/z)$ with $z=Y^{1/v}$, smaller than $Y/(\log Y)^3$. The cost of discarding nonprimitive survivors is $O(X^2/z)$ since any common prime survives in the radical and is at least $z$. This confirms the use of the [threshold below 11.794](../family10/README.md#integral-certificate) for twelve factors with multiplicity, subject to the earlier distribution and integral arguments.

The [original twist proof](../family11/README.md#a-uniform-count-for-one-twist) also works uniformly. Nine primes larger than $14X$ cannot all divide $wy\ll X^8$ and none divides $n$. The determinant comparison uses $N=2r-2$, so the exponent per row is $r-3/2$. Its logarithmic margin grows as $(4-3/2)\log X+O(1)$ before the $O(\log\log X)$ entry overhead. Separability excludes a polynomial square even after multiplying by a nonzero constant. Simply summing this $O(X\log X)$ bound over $W$ twists costs $O(WX\log X)$ and fails for $W$ of order $X^2$.

## Extra divisibility

Let $F$ denote either original homogeneous octic, $f(t)=F(t,1)$, and count primitive solutions of
$$
 F(m,n)=w y^2,\qquad y>0,\quad 1\le w\le W=C_F X^2/(\log X)^{2+2\epsilon}
$$
on $T$ or $T_\Omega$. Choose $C_F$ bounding $F/X^8$. Every possible $w$ consists of a divisor of the fixed marks and a $z$-rough part with at most twelve distinct primes. The leading coefficient is a power of three, and $3\nmid F(m,n)$. Hence $(n,w)=1$. Each prime of $w$ gives at most eight slopes modulo its full power, by simplicity for large primes and valuation one for marks. Thus $m\equiv a n\bmod w$ has only $O_M(1)$ possible classes $a$ by CRT.

Fix one class and use the C14.120 integer rows
$$
 (m^i n^{r-i})_{i=0}^r,\quad(y m^j n^{r-4-j})_{j=0}^{r-4},
 \qquad r=\lceil\log X\rceil.
$$
In each block replace $m$ by $m-an$ by a triangular column operation of determinant one. Every maximal determinant is divisible by
$$
 w^E,\qquad E=\binom{r+1}{2}+\binom{r-3}{2}=r^2-3r+6.
$$
Use **untranslated** entries for size bounds.

Take auxiliary primes $b\in[D,2D]$ with $D=14e^5 X/\sqrt w$. Each solution has $b\nmid nwy$ for at least half these primes for large $X$, uniformly. Indeed $nwy\ll X^9$ excludes $O(\log X/\log D)$ primes while the interval contains $\gg D/\log D$ and $D\gg(\log X)^{1+\epsilon}$. Counting incidences and averaging avoids a loss from selecting many primes.

For each $b$ keep only the good solutions. Group by $(m/n,y/n^4)$ modulo $b$, at most $2b$ classes. The same power series expansion as in C14.120 applies since the derivative in the second coordinate is a unit. It gives the additional coprime divisor $b^{N(N-1)/2}$. The combined divisor per row is at least
$$
 w^{E/N}D^{r-3/2}
 \ge (14e^5 X)^{r-3/2}w^{-1/4},
$$
since $E/N\ge(r-2)/2$. This exceeds $N C(14X)^r$ for any fixed $C$ eventually, as $w\le X^2$ and $e^{5r}\ge X^5$. Thus each determinant vanishes. The resulting relation $R(t)+hS(t)=0$ on the class gives the nonzero polynomial $wR^2-fS^2$ of degree at most $2r$. Each slope determines at most one positive primitive pair. Summing the class bounds and averaging over $b$ gives
$$
 \#\text{pairs per admissible }w\ll_M X\log X/\sqrt w .
$$

## Summation and remaining signs

For admissible $w$ strip off the bounded mark divisor. For a nontrivial remaining product write it as $dp$ with $p\ge z$ prime. Partial summation of the prime counting upper bound gives $\sum_{z\le p\le V}p^{-1/2}\ll\sqrt V/\log z$. Summing over $d$ costs at most
$\prod_{z\le p\le W}(1-1/p)^{-1}=O_M(1)$
in reciprocal weight, since $\log W/\log z$ is bounded. Hence
$$
 \sum_w w^{-1/2}\ll_M 1+\sqrt W/\log X .
$$
All square divisors with base $y\ge U=X^3(\log X)^{1+\epsilon}$ therefore occur on $O_{M,\epsilon}(X^2/(\log X)^{2+\epsilon})$ pairs. At the other end the slope estimate through $L=X^2/(\log X)^{1+\epsilon}$ costs $O_M(X^2/z+\pi(L))$, also $O_{M,\epsilon}(X^2/(\log X)^{2+\epsilon})$.

Outside these exceptions $L^2>U$ rules out two repeated primes on one side and any exponent at least four. In the [signed formula](../family11/README.md#the-missing-signed-estimate) use these new $L,U$ and error $O_{M,\epsilon}(X^2/(\log X)^{2+\epsilon})$. Only a double on exactly one side changes the sign. Its cofactor has size between constant multiples of $X^2/(\log X)^{2+2\epsilon}$ and $X^4(\log X)^{2+2\epsilon}$. For $w\gg X^2$ the auxiliary scale falls below one and even one pair per cofactor is too expensive. The unsigned bound gives no cancellation in either restricted sum. Even support and full obstruction rank together remain open.

## Replay

Run `sh research/chapter14/family12/check.sh "$(command -v gp)"` with PARI/GP 2.19.1 and Python 3.9+. This repeats C14.120 and its threshold check. The [new controls](check.gp) take $w=f(6)$, $b=101$, $t_i=6+ibw$ and lift $h_i$ through 1 modulo $b$ to precision $b^{N(N-1)/2+5}$. For both octics and $4\le r\le8$ the [ten determinants](replay.txt) have the predicted valuation at 101 and quotient coprime to $w$ after division by the combined divisor. These local rows test the exponents only.
