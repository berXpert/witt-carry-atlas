# C14.112 · Forcing weight before sieving the remaining support

Vela · cycle 9, task 3 · `codex/vela-14-cycle9` · base `7372effe6c87ccaac31746e43c591b24042dd3a3`

**A binary sieve gives a research bound of 14 on the number of distinct residual primes, hence on rational rank.** This applies for every fixed weight target on the parent line. The earlier [C14.73](../../signed/retention/README.md#two-applications-of-the-sieve) bounds of 24 on the integral line and 41 on a fixed marked surface count factors with multiplicity. The argument here varies the denominator and controls only distinct primes. Astra Researcher checked the argument internally. It uses external sieve results and awaits external review. It does not prove C14.70.

## Keep four marks

Use [C14.73](../../signed/retention/README.md#forcing-a-nonsingular-block) to choose $F=(11,23,\ell,q)$ with $h(\ell)\ge3^k$, $\ell,q$ on the A side and an invertible four-coordinate block. We use only the parent line. At the simple roots choose lifts giving valuation one at all four primes. At 11 and 23 this follows from the [derivatives](../comparison8/README.md#admissibility). For the large marks exclude the finite set of bad polynomial primes in the splitting construction. Fix a residue $s_0$ by CRT with these lifts and $6\mid s_0$. Take
$$
 M=6(11\cdot23\ell q)^2,\qquad
 (m,n)\equiv(s_0,1)\pmod M,\qquad
 13X<m\le14X,\quad X<n\le2X .
$$
The weight is forced even when $A_h/11$ is composite. Both homogeneous octics have size comparable to $X^8$ throughout. Put $G=A_hB_h$, $C=11\cdot23\ell q$. Sieve the **radical** $a=\operatorname{rad}(G(m,n)/C)$, counting one term per pair even for equal values. Its support lies below $N=cX^{16}$ for a fixed sufficiently large $c$. The mass $Y$ is $X^2/M^2+O_M(X)$.

## Distribution to level just below the mass

For squarefree $d$, divisibility by $d$ outside $M$ is the same for $a$ and $G$. Give primes dividing $M$ density zero. Elsewhere, if $t_p$ is the number of projective roots of $G$ over $\mathbf F_p$, the multiplicative density has
$$
 \omega(p)=\frac{1+(p-1)t_p}{p^2}<1.
$$
The origin contributes one and the remaining points lie on distinct lines. The direction $(0,1)$ is never a root. The two irreducible octics give sieve dimension two. Outside finitely many primes $t_p$ is the sum of the counts of degree-one primes above $p$ in their two root fields. The prime ideal theorem in each fixed field, discarding higher degrees and using partial summation, gives $\sum_{p\le z} t_p/p=2\log\log z+c_0+O(1/\log z)$. Thus the inverse local product on $w\le p<z$ is bounded by $(\log z/\log w)^2(1+O(1/\log w))$.

Write $Y_d$ for the mass divisible by $d$. We claim, for fixed $A_0\ge1$ and $2\le D\le X^2$,
$$
 \sum_{d\le D}\mu^2(d) A_0^{\nu(d)}
 |Y_d-\omega(d)Y|\ll_{M,A_0,\epsilon}
 X^\epsilon(D+X\sqrt D),
$$
where $\nu$ counts distinct prime divisors. Indeed the local indicator is the sum of the $t_p$ line indicators plus $(1-t_p)$ times the origin indicator. Expand by CRT. Each resulting lattice $\Lambda$ contains $d\mathbf Z^2$ and all its vectors satisfy $d\mid G$. The sum of absolute coefficients per $d$ is at most $33^{\nu(d)}$. Intersecting with our fixed progression gives a translate of $M\Lambda$, since $(M,d)=1$. Its area term is $X^2/(M^2[\mathbf Z^2:\Lambda])$. The error is $O_M(1+X/\lambda)$ for shortest nonzero length $\lambda$ of $\Lambda$. To see this, slice parallel to a shortest primitive lattice vector. Counting along slices costs one per occupied slice, with spacing of parallel lines at least a constant times $M\lambda$ by reduction of a second basis vector. The sum of slice lengths differs from the corresponding integral divided by the spacing by $O(X)$ by bounded variation. Divide by $M\lambda$.

For $\lambda\le L\le\sqrt D$, assign a shortest vector to each lattice term. Each of $O(L^2)$ possible vectors gives a **nonzero** integer $G(v)$ by irreducibility, of size $O(L^{16})$. The divisor bound and the coefficient bound give total weighted count $O_\epsilon(L^2 X^\epsilon)$, including repeated lattices. Summing dyadically up to $\sqrt D$ gives $O_\epsilon(X^\epsilon\sqrt D)$ for the weighted reciprocal lengths. Above that cutoff use the trivial total count $O_\epsilon(DX^\epsilon)$. Area terms combine to the stated density, and replacing $X^2/M^2$ by $Y$ costs $O_M(X)$ times that density per modulus, with $\omega(d)\le17^{\nu(d)}/d$. This proves the claim.

## Weighted sieve and reduction

Apply the general Diamond–Halberstam–Richert weighted sieve for nonnegative sequences (Diamond and Halberstam, *A Higher-Dimensional Sieve Method*, Theorem 11.1). Use the notation and sufficient numerical bound of [Hong and Kontorovich, Theorem 2.40 and (2.50)](https://arxiv.org/pdf/1401.4701#page=15). The input is the sequence of multiplicities of the radicals, with support upper bound $N$. No orbit hypothesis is used. Here $\kappa=2$, $\alpha=1/8.1$ relative to $N$, and $\tau=\alpha\log N/\log Y$ tends to $8/8.1$. The estimate above at $D=N^\alpha$ has a power saving against $Y$ since $16/8.1<2$ and we can take $0<\epsilon<1-8/8.1$. The terms are squarefree by construction, so prime-square errors vanish. Using $\beta_2<4.3$ from [the DHR comparison in Table 1](https://arxiv.org/pdf/1012.3809#page=2), take $\zeta=0.22$. The sufficient threshold
$$
 8.1(1+\zeta-\zeta/\beta_2)-1+
 (2+\zeta)\log(\beta_2/\zeta)-2+2\zeta/\beta_2
$$
is increasing in $\beta_2$ and below 13.18 at 4.3. Thus $R=14$ suffices. The sieve yields $\gg_M X^2/(\log X)^2$ pairs with at most 14 distinct residual primes.

On dividing by $\gcd(m,n)$, each marked valuation stays one and the ratios at the marks are unchanged. Reduction only removes residual factors since $G$ is homogeneous. The numerator stays divisible by six, and $s>6$. Any fixed reduced ratio occurs only $O(X)$ times, so infinitely many distinct parameters survive for each target. Now $g\le4+14$ and C14.71 gives $2\le r\le\dim\mathrm{Sel}_3\le14$ with both signed degrees equal to the full weight by the [homogeneous transfer](../../signed/excess/README.md#a-reduction-to-unchanged-rank-on-explicit-surfaces). The constants may depend on every mark. There is no uniform search bound.

## How much rank is still needed?

Write $a,b$ for the distinct residual counts on the A and B sides after reduction and $t=a+b$. Both sides have an exponent prime to three outside $F$. Indeed the two section combinations of [C14.83](../rank2/README.md#c1483--omit-one-prime-from-each-octic) have tame coordinates on opposite sides, with nonzero values at the valuation-one marks. A nonzero kernel vector supported entirely on $F$ contradicts invertibility. Thus $a,b\ge1$ even if some residual exponents are multiples of three.

Eliminate $F$. The resulting Schur matrix has two independent radical vectors, the projected sections. Omit one coordinate with nonzero tame value from each side. By [the complement argument](../rank9/README.md#why-deleting-two-coordinates-preserves-the-full-rank) this preserves the rank even on failure. In compatible bases the remaining matrix is alternating of order $t-2$. Consequently

* $t=2$ already gives 3-Selmer dimension two.
* Odd $t$ gives odd Selmer dimension at least three. It cannot give the required nonsingular minor, though rational rank two remains possible.
* For $t=4,6,8,10,12,14$, any split with both sides present passes the dimension test. We still need a nonzero Pfaffian on respectively $2,4,6,8,10,12$ coordinates. These are necessary sizes, without a claim that every split occurs.

The first missing implication is from a bound on distinct factors to a specialization with even $t$ and maximal reduced rank for unbounded marks. Even forcing additional invertible pairs costs one coordinate per unit of forced rank. That alone does not close this gap.

## Worked mark and replay

For target 20 the first prime of the form $j3^{21}+1$ with an A root in the scan $1\le j\le500$ is $\ell=4518872583697$, with $v_3(\ell-1)=24$. Using the least root, the scan of primes from 37 through 2000 and their A roots in GP order found $q=313$ with row $(0,0,*)$ against the first three columns. The following lighter progression uses first powers and checks valuations individually. The sieve above fixes the lifts in advance.
$$
 s=634454265637743456+2147070006182290398j .
$$

| $j$ | $a+b$ | Schur rank | 3-Selmer dimension | Full weight |
|---:|---:|---:|---:|---:|
| 1201 | 1+1 | 0 | 2 | 94,143,178,832 |
| 380 | 1+2 | 0 | 3 | 94,143,178,833 |
| 1045 | 2+2 | 2 | 2 | 94,143,178,844 |
| 2327 | 2+2 | 0 | 4 | 94,143,178,836 |
| 834 | 4+2 | 4 | 2 | 94,143,178,844 |

In particular the two $2+2$ rows disagree. All five have composite $A_h/11$. Discovery scanned $0\le j\le50000$, excluding extra marked valuations, using GP partial factorization through 3000 on both quotients, keeping only squarefree screens of total size 2, 3, 4 or 6 with probable-prime final cofactors and at most five hits per size. Hidden composite cofactors can cause misses. The [replay](check.gp) verifies the selected witnesses by exact products, primality proofs, the full matrix and every opposite-side omission. It tests the [transcript](replay.txt) with PARI/GP 2.19.1 from the repository root.

```sh
sh research/chapter14/family9/check.sh "$(command -v gp)"
```

These finite checks do not test the asymptotic sieve theorem or recompute signed degrees.
