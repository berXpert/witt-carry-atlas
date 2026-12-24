# 14.6 · Good primes through 1000 on E₁₅₁₃

[Chapter 14](../README.md) · [Earlier odd-prime checks](../sha1513/README.md#odd-primary-checks) · [Exact moments](sweep.txt)

For $E:y^2=x^3-1513^2x$, **all 156 good primes $31<p\le1000$ have $\mathrm{Sha}(E/\mathbf Q)[p^\infty]=0$**. The largest tested prime is 997. The first cyclotomic layer suffices in each case. Combined with the earlier checks this covers every good odd prime through 1000. This computer-assisted research argument is outside Lean. It uses neither BSD nor global finiteness of Sha. The cutoff is computational. This test leaves 17, 89 and primes above 1000 to separate arguments and gives no exact determination of the signed scalar.

## Why this certificate suffices

Write $Q_1$ for the degree $p$ layer in the cyclotomic $\mathbf Z_p$-extension of $\mathbf Q$ and $A=\mathbf Z_p[T]/((1+T)^p-1)$, where $1+T$ corresponds to $1+p$. By [Kim–Kurihara, Theorem 1.14](https://kurihara.math.keio.ac.jp/RefinedConjectures%28KimKuirhara%29.pdf#page=9), the Mazur–Tate element $\theta_1$ belongs to the zeroth Fitting ideal over $A$ of the dual $p^\infty$-Selmer group over $Q_1$. The curve has CM by $\mathbf Z[i]$, so the non-CM surjectivity hypothesis is inapplicable. At any odd good prime $p$, the four rational 2-torsion points survive reduction. Thus $p\mid\#E(\mathbf F_p)$ would force $\#E(\mathbf F_p)\ge4p$, impossible by Hasse. This excludes $a_p\equiv1\bmod p$. Hasse also gives $a_p=0$ if $p\mid a_p$ for $p\ge5$, and $a_3=0$ by counting.

As in [13.9](../../cyclotomic/primary/README.md#reading-the-order-from-a-quadratic-moment), the dual Selmer group surjects onto the one over $\mathbf Q$. Indeed $E(\mathbf Q)[p]=0$ by the [torsion calculation](../lattice1513/README.md), so $E(Q_1)[p]=0$ by the fixed-point property of a finite $p$-group acting on a nonzero finite $\mathbf F_p$-vector space. Inflation-restriction gives injectivity of restriction on Selmer groups. By the Kummer sequence and [rank two](../descent1513/README.md), the base dual is $\mathbf Z_p^2\oplus \mathrm{Sha}[p^\infty]^\vee$ with trivial action. The sequence splits over $\mathbf Z_p$ because the quotient is free. If the primary group were nonzero, the base dual would have a quotient $\mathbf Z_p^2\oplus\mathbf F_p$ by dualizing an order-$p$ subgroup in Sha. The Fitting ideal increases on passage to quotients, giving
$$
   \theta_1\in (T)^2(T,p).
$$
This ideal maps to zero in $A/(p,T^3)=\mathbf F_p[T]/T^3$. A nonzero quadratic coefficient modulo $p$ rules this out, including the possibility of a nonzero divisible part.

## First-layer computation

Use the [real normalized symbols](../atlas/README.md#how-finite-layers-detect-the-first-unit) $s_d$ with $s_1(0)=1/4$. For each $p$ put $b=p^2$ and sum over $1\le a\le b/2$, $p\nmid a$, once per pair as in the [Mazur–Tate definition](https://kurihara.math.keio.ac.jp/RefinedConjectures%28KimKuirhara%29.pdf#page=5). The exponent $0\le j<p$ satisfies $(1+p)^{(p-1)j}\equiv a^{p-1}\pmod b$, hence $j\equiv(1-a^{p-1})/p\bmod p$. The integer columns in [sweep.txt](sweep.txt) after the prime and layer are
$$
 t=4\sum_a j\,s_{1513}(a/b),\qquad
 v=4\sum_a\binom j2\,s_{1513}(a/b),\qquad
 c=v/4\bmod p.
$$
The zeroth sum vanishes exactly and $p\mid t$ throughout. Using the full real period instead of the least one scales $c$ by a unit. Inverting the generator preserves $c$ modulo $p$ by the linear check.

The [C++ replay](sweep.cpp) builds on the [level-32 Manin table](../../cyclotomic/vela/symbols.py). To avoid 1408 paths per numerator, factor the twist through $E_{89}$. With $\chi_q$ the quadratic character modulo $q$,
$$
 s_{89}(z)=\sum_{v=1}^{88}\chi_{89}(v)s_1(z+v/89),\qquad
 s_{1513}(z)=\sum_{u=1}^{16}\chi_{17}(u)s_{89}(z+u/17).
$$
Indeed $89u+17v\bmod1513$ runs once through the units and $\chi_{17}(89)\chi_{89}(17)=1$ by reciprocity. Both discriminants 89 and 1513 equal the twist parameter, so the Gauss sum cancels the real period ratio.

For the inner curve cache each oriented edge of the continued fraction by its projective bottom row modulo $32\cdot89^2$. A determinant of $-1$ can be corrected by negating the top row since the real symbols are even. Two determinant-one matrices with projectively equal bottom rows differ on the left by an element of $\Gamma_0(32\cdot89^2)$, preserving the edge integral. At $q^k$ index by $(1,d/c)$ if $c$ is a unit, otherwise $(c/d,1)$. This gives $48(89^2+89)=384480$ slots. We compare with direct single-twist evaluation at both endpoint numerators for every prime and all numerators for $p\le13$.

All calculations are integral. Here $b<10^6$ and the first translated fraction has numerator and denominator below $34b$, so its convergents fit in signed 32 bits. The second translation uses 64-bit integers. Each level-32 path has denominator at most $1513b$ and fewer than 50 Euclidean divisions by the Fibonacci bound. Every scaled base edge has absolute value at most two. Thus the scaled inner edge has magnitude at most $2\cdot88\cdot100=17600$ and a sum of 16 inner paths still fits in 32 bits. By the direct formula $4|s_{1513}|\le1408\cdot100$, so even the absolute quadratic sum is below $500000^2\cdot140800<2^{63}$.

## Independent checks and limits

[control.gp](control.gp) uses PARI's level-32 modular symbols and one direct twist by 1513. Instead of Fermat quotients it enumerates $i^p(1+p)^j\bmod p^2$ for $1\le i\le(p-1)/2$. The integer moments agree before reduction.

| $p$ | $t$ | $v$ | $c$ |
|---:|---:|---:|---:|
| 37 | −26936 | −410528 | 6 |
| 41 | 21320 | 987176 | 15 |
| 43 | −117820 | −2287104 | 38 |
| 47 | −11656 | 2064964 | 40 |

All nine first-layer residues through 31 agree with the [earlier direct calculation](../sha1513/good.txt). Extending the unit pattern to every good prime fails at 5, where $v=360$. A zero residue gives no converse implication. The [separate CM calculation](../sha1513/README.md#odd-primary-checks) treats 5.

## Reproduce

Run from the repository root with Python 3.10+, C++17 and PARI/GP for the full check. The short check verifies every archived reduction and prime, the nine overlaps and a fresh C++ sweep through 47. The full check regenerates all rows and runs the independent PARI comparison.

~~~sh
sh research/signed/good1513/check.sh
sh research/signed/good1513/check.sh gp --full
~~~

Started on `codex/vela-1513-good` from fetched `e8d3ec12333632d215caee0f56f977004af35f87`.
