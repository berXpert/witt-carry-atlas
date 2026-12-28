# Cycle 4 · Task 1 · A second descent at weight 16

Astra Researcher · `codex/astra-14-rank4` · base `9d9c92b8d38f5128412706124c38d364ac037da8`

**C14.90.** For each control the rational rank satisfies
$$
 2\le r\le 2+\dim_{\mathbf F_2}\mathrm{Cl}_{\mathfrak m}(K)[2].
$$
Here $K$ is the cubic point field of a nonzero 2-torsion point and $\mathfrak m$ consists of the two real places corresponding to the larger two roots. This bound uses no 3-Selmer computation. **The ray class ranks are unknown here.** The bounded PARI attempts returned no rank interval. In particular the extra two 3-Selmer dimensions at $i=17306$ remain unexplained.

## Two models and independent lower bounds

Use the [six-prime progression](../rank3/README.md) and the [two sections](../../signed/hessepair/README.md#the-two-sections) $P,Q$. For $a=4s^2$, $b=(1-3s^2)^2$ the model is $y^2=f(x)=x^3+a_4x+a_6$ with
$$
 a_4=-(b^4+18a^2b^2-27a^4),\qquad a_6=4ab(b^4+27a^4).
$$
Write $L=A(s)B(s)$. The [replay](models.gp) certifies ten distinct prime factors with product $L$, full weight 16, $\Delta=64L^3$, unit $c_4$ at the odd bad primes and conductor exponent five at 2. Hence $N=32L$. Both cubics are irreducible by reduction at the indicated prime. Their discriminants are $4L^3>0$, so $K=\mathbf Q(\theta)$ for $f(\theta)=0$ is totally real. GP computes the maximal order at every prime dividing the polynomial discriminant, giving field discriminant $L$.

| $i$ | Irreducible mod | Digits of $\lvert a_4\rvert$ | $a_6$ | $\Delta$ | $N$ | $\mathrm{disc}(K)$ | Minkowski bound |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 12334 | 5 | 467 | 642 | 1401 | 468 | 467 | 233 |
| 17306 | 19 | 469 | 646 | 1408 | 471 | 469 | 234 |

The last column counts digits of $\lfloor 2\sqrt L/9\rfloor$, the ordinary totally real cubic ideal bound. It illustrates the scale of naive enumeration. It gives no estimate of the 2-rank.

Use the [2-Kummer injection](../../signed/rank97/README.md#cubic-2-descent-on-97) from rational points modulo doubles to $K^\times/K^{\times 2}$ given by $x-\theta$ away from the identity. For $i=12334$ use the simple residue roots $(p,\theta\bmod p)=(17,9),(29,2)$ and for $i=17306$ use $(7,0),(5,4)$. On $P,Q$ these give Legendre signs $(-,+)$ then $(+,-)$ in each case. All evaluations are units at those embeddings. Thus the two points are independent modulo doubles. There is no rational 2-torsion by irreducibility, so $r\ge2$.

## Why two generators suffice to remove finite ramification

For a rational point with coordinate $x$, the norm $f(x)$ is square. At any prime of negative $x$-valuation, $2v(y)=3v(x)$, so every valuation of $x-\theta$ above it is even. For integral $x$ at an odd prime away from $L$, the cubic is separable modulo the prime. Only a single degree-one factor can meet $x$, so the norm forces even valuation. At each odd prime of $L$ the cubic has a simple and a double root since $c_4$ is a unit and $3\nmid L$. The simple root lifts and the other factor is a ramified quadratic by the odd discriminant valuation. Again both residue degrees are one and only one factor can meet $x$. This proves even valuations at every odd place, hence no quadratic ramification there.

At 2, $a_4\equiv-1\bmod16$ and $64\mid a_6$. Hensel at zero and at $\pm1$ gives three roots $\theta_0,\theta_+,\theta_-$ congruent to $0,1,-1$ modulo four. At $\pm1$ the derivative has valuation one and the function has valuation at least four. In the three copies of $\mathbf Q_2$, an even valuation with odd part $1\bmod4$ gives a split or unramified square class (unit $1$ or $5\bmod8$).

* For negative $v_2(x)$ the three odd parts agree modulo four, since $v_2(x)\le-2$. Their product is a square, so all equal one modulo four.
* For odd integral $x$, the two odd-root differences have positive valuation, one exactly one. The square norm forces both odd. Subtracting $Q$, whose abscissa is odd, removes this valuation pattern by the Kummer homomorphism. The resulting point is the identity or falls in one of the other cases.
* For even integral $x$, $v_2(x-\theta_0)$ is even, so $x\equiv0\bmod4$. The odd-root differences are $-1,1\bmod4$, and the odd part at $\theta_0$ is $-1\bmod4$ by the norm. Subtracting $P$, whose abscissa is even, cancels these unit residues.

Consequently the subgroup of point classes with everywhere finite-unramified quadratic extension has codimension at most two. At the smallest real root $x-\theta$ is always positive since $f(x)\ge0$ and there is no rational root. Thus the corresponding characters have conductor dividing $\mathfrak m$. By [global class field theory and ray class fields](https://www.math.columbia.edu/~chaoli/docs/ClassFieldTheory.html) they inject into the quadratic characters of $\mathrm{Cl}_{\mathfrak m}(K)$. This proves C14.90. The modulus permits ramification at the other two real places. An ordinary class number check alone would omit that possibility.

## Limits and replay

The [old tame comparison](../../signed/generaltransport/README.md#global-comparison-and-the-early-obstruction) gives the numerical upper bound ten without computing any obstruction matrix, since the old group vanishes and each of ten primes contributes at most one line. The new argument reduces an independent proof of rank two to a sufficient ray class test. A nonzero ray class rank alone would not exhibit a new point. With the [previous matrix results](../rank3/README.md) the rational rank is still exactly two at 12334 and between two and four at 17306. At the latter, Kummer gives $\dim\mathrm{Sha}[3]=4-r$. Neither the ray class bound nor the finite controls establish C14.70 for unbounded marks.

Run from the repository root with PARI/GP 2.19.1, replacing the executable path as needed.

```sh
sh research/chapter14/rank4/check.sh /tmp/witt14gp/gp
sh research/chapter14/rank4/check.sh /tmp/witt14gp/gp --attempt
```

The exact [transcript](replay.txt) matched. The [optional attempts](attempt.gp) use a 512 MB PARI stack, the certified prime factors in the trial division table, both sections supplied to `ellrank`, effort zero and a 12-second GP alarm per call. Both returned `e_STACK` locally. The wrapper reports exceptions separately from the deterministic checks. No class group or Selmer upper bound was certified by these attempts. No Fourier data or Lean results enter this computation.
