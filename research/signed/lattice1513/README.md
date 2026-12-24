# 14.6 · Full saturation of the two points on $E_{1513}$

Astra Researcher · `codex/astra-lattice-1513` · fetched base `91a9ee126f16b72e66a891d3548e9e6d184257b2`

Let $n=1513=17\cdot89$, $E:y^2=f(x)=x^3-n^2x$. The two points from the [second interval](../unit-tests/replay.txt) are
$$
 P=(-1088,34680),\qquad Q=(-1225,-31080).
$$
**Their images span a saturated rank-two lattice in $E(\mathbf Q)$ modulo torsion.** Thus once the separate rank upper bound of two is used, they are a full free basis. There is no point-index square in the regulator comparison. The saturation proof uses only the curve and these points. It works inside their rational span without an upper bound on the rank.

## Independence and the prime two

At the good primes 3 and 7 the group orders are 4 and 8. [Prime-to-residue-characteristic torsion injects at good reduction](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=210), so the rational torsion consists of $O$ and the three points with $y=0$. For [split 2-descent](https://math.mit.edu/~poonen/f01/weakmw.pdf#page=9) take the square classes of $(x,x-n)$, replacing a zero entry at $x=e$ by $f'(e)$.

| Point | First class | Second class |
|---|---:|---:|
| $(0,0)$ | $-1$ | $-1513$ |
| $(1513,0)$ | $1513$ | $2$ |
| $P$ | $-17$ | $-1$ |
| $Q$ | $-1$ | $-2$ |

In any product representing two squares, valuations at 89 force the first two exponents to be even. Valuations at 17 and 2 then remove the last two. Hence $P,Q$ are independent modulo torsion and doubles. In particular they are independent over the integers modulo torsion, since one could divide a nontrivial relation in the free quotient by common powers of two.

Write $L=\langle P,Q\rangle$ in that quotient, $M$ for its saturation, and $I=[M:L]$. The independence modulo two excludes $2\mid I$. Below are two ways to finish the computation, sharing the same duplication estimate.

## Only the first duplication can lose a factor

Use the [13.8 height argument](../../cyclotomic/scalar/README.md#removing-the-odd-index-by-a-height-bound) with a refined gcd bound. For nontorsion $S$ write $x(S)=a/b$ in lowest terms with $b>0$, and put
$$
 H(S)=\max(|a|,nb),\qquad
 \lambda(S)=\lim_{j\to\infty}4^{-j}\log H(2^jS).
$$
The logarithmic height used here differs from the ordinary $x$-height by at most $\log n$. Hence $\lambda$ is twice the canonical height in [Silverman VIII.9, Theorem 9.3 and Proposition 9.6](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=263), a positive definite quadratic form on the real free space.

Duplication gives $x(2S)=B/D$ with
$$
 B=(a^2+n^2b^2)^2,\qquad D=4ab(a^2-n^2b^2).
$$
We have $H^4\le B\le4H^4$ and $B-n|D|=(|a^2-n^2b^2|-2n|ab|)^2$, so $H(2S)=B/\gcd(B,D)$.

* Outside $2n$ a common prime would force both the sum and difference of the two squares to vanish modulo that prime, or divide $ab$ and the sum. Either contradicts coprimality.
* At $p=17,89$ the numerator is a unit if $p\nmid a$. Otherwise $b$ is a unit. If $v_p(a)>1$ then $v_p(B)=4$ and $v_p(D)\ge4$. If $v_p(a)=1$, the valuation of $a^2-n^2b^2$ is at least two and must be odd because $y^2=a(a^2-n^2b^2)/b^3$. Thus it is at least three. After dividing both squares by $p^2$ their residues agree and are nonzero, so their sum is a unit. Again $v_p(B)=4$ and $v_p(D)\ge4$. The reduced numerator of $x(2S)$ is always prime to $n$.
* At 2 the only case of even $B$ is when $a,b$ are odd. Then $v_2(B)=2$ and $v_2(D)\ge5$ by odd squares modulo eight. In all cases the reduced numerator of $x(2S)$ is odd and its denominator is even.

It follows that $\gcd(B,D)\mid G=4n^4$ and **every subsequent gcd equals one**. Charging $G$ at each step would weaken the lower bound. Summing the log inequalities gives
$$
 \log H(S)-\tfrac14\log G\le\lambda(S)\le\log H(S)+\tfrac13\log4,
 \qquad \lambda(S)=\tfrac14\lambda(2S)\ge\tfrac14\log H(2S)\ge c=\tfrac14\log n .
$$

## Short proof by area and reduction

For $h_P=H(2P)=144408289$ and $h_Q=H(2Q)=3590634640609$ the integer tests $4h_P^3<n^9$ and $4h_Q^3<n^{15}$ give $\lambda(P)<3c$ and $\lambda(Q)<5c$ by the upper bound at $2P,2Q$.

Use $\lambda$ as squared Euclidean length. A shortest nonzero $U\in M$ is primitive, so complete it to a basis $U,V$ and subtract a multiple of $U$ from $V$ to make $|\langle U,V\rangle|\le\lambda(U)/2$. As $\lambda(V)\ge\lambda(U)\ge c$, the squared covolume of $M$ is at least $3c^2/4$. The squared covolume of $L$ is bounded by $\lambda(P)\lambda(Q)<15c^2$. Thus $I^2<20$. With $I$ odd, only 1 and 3 remain.

| Good prime | Group order | Multiplier | Image of $P$ | Image of $Q$ |
|---:|---:|---:|---|---|
| 23 | 24 | 8 | $O$ | $(13,3)$ |
| 59 | 60 | 20 | $(28,20)$ | $O$ |

Reduce and multiply by one third of the group order. The maps kill triples and rational torsion. The two rows exclude any nonzero relation modulo three in the free group. Hence $I=1$.

## Second proof by exhaustive enumeration

Each coset of $M/L$ has a representative with coordinates in $[-1/2,1/2]^2$ in the $P,Q$ basis. By convexity, its $\lambda$ is at most $\max(\lambda(P+Q),\lambda(P-Q))/4$. The upper bound applied to the doubles uses
$$
 h=\max(H(2(P+Q)),H(2(P-Q)))=47516902787742981160894561 .
$$
For any nontorsion representative $S$ the lower bound then gives
$$
 H(S)^{48}\le 4h^3 G^{12}<88655^{48}.
$$
A negative valuation of $x$ must be even since then $2v_p(y)=3v_p(x)$. Write $x=a/d^2$, $\gcd(a,d)=1$. The box is $|a|\le88654$ and $1\le d\le7$. Testing $a(a^2-n^2d^4)$ for a nonnegative square finds exactly
$$
 -1513,\quad-1225,\quad-1088,\quad-2225/9,\quad0,\quad1513.
$$
Besides the torsion abscissas and those of $P,Q$, the only entry is $x(P+(1513,0))=-2225/9$. Both signs belong to the proposed subgroup modulo torsion. This proves saturation again without the area estimate or the two reduction tests at 23 and 59.

## Replay

From the repository root run `python3 -B research/signed/lattice1513/check.py` with assertions enabled. The [verifier](check.py) uses the Python standard library and exact integer and rational arithmetic. It checks the four point counts, square classes, duplication heights, projected points, cutoff inequalities and full enumeration. The general height and reduction theorems, the gcd argument and the geometric deductions are external to the finite checks. No analytic series, Sha estimate, or Lean certificate is used.
