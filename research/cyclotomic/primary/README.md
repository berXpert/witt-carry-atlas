# 13.9 · Good primes through 1000

[Chapter 13](../README.md) · [All-prime CM descent and the bad prime 17](../five/README.md) · [Exact sweep](sweep.txt)

**Result.** For every prime $5\le p\le1000$ except 17 we find $\mathrm{Sha}(E_{34}/\mathbf Q)[p^\infty]=0$. There are 165 such primes. Together with [13.8](../precision/README.md) this leaves only 17 below 1000. This is a computer-assisted research argument using the finite-layer Fitting theorem. It assumes neither BSD nor finiteness of the whole of Sha. The upper cutoff is computational. No extrapolation above it is intended.

## Reading the order from a quadratic moment

Write $E=E_{34}$ and $Q_n$ for the degree $p^n$ layer of the cyclotomic $\mathbf Z_p$-extension. Set $T=\gamma-1$ for generator $1+p$ and
$$
 D=p^n,\quad A=\mathbf Z_p[T]/((1+T)^D-1),\quad
 X_n=\operatorname{Sel}_{p^\infty}(E/Q_n)^\vee.
$$
Use [Kim–Kurihara, Theorem 1.14](https://kurihara.math.keio.ac.jp/RefinedConjectures%28KimKuirhara%29.pdf#page=9). Its first inclusion gives $\theta_n\in\mathrm{Fitt}_{A,0}(X_n)$ for the Mazur–Tate element. Here are the hypotheses.

* Good reduction holds outside 2 and 17. The automorphism $(x,y)\mapsto(-x,iy)$ gives CM by $\mathbf Z[i]$, so the non-CM surjectivity requirement does not apply. Residual irreducibility also follows from the [CM inertia argument](../five/README.md#the-common-descent). In the split case the two distinct inertia lines are exchanged by complex conjugation. In the inert case the full nonsplit Cartan acts irreducibly.
* At $p\ge5$ Hasse gives $|a_p|<p$, so supersingular implies $a_p=0$. In the ordinary case $a_p\equiv1\bmod p$ would imply $p\mid\#E(\mathbf F_p)$. The rational 2-torsion would then force $\#E(\mathbf F_p)\ge4p$, impossible by Hasse.

Restriction injects the base Selmer group into the layer Selmer group. Indeed $E(Q_n)[p]=0$ because a nonzero such group would have nonzero invariants for the finite $p$-group (count orbits), contrary to $E(\mathbf Q)[p]=0$. Inflation-restriction now gives injectivity, and the local Kummer conditions are preserved by restriction. The dual surjection $X_n\to X_0$ is $A$-linear with trivial action on $X_0$. Fitting ideals increase under quotients by the minors presentation, so $\theta_n\in\mathrm{Fitt}_{A,0}(X_0)$.

The [rank-two basis](../scalar/README.md) and Kummer sequence give
$$
 X_0\simeq\mathbf Z_p^2\oplus \mathrm{Sha}[p^\infty]^\vee,\qquad
 \mathrm{Sha}[p^\infty]^\vee\simeq\mathbf Z_p^h\oplus\bigoplus_i\mathbf Z_p/(p^{e_i}).
$$
The first sequence splits over $\mathbf Z_p$ since its quotient is free, and $T$ acts trivially throughout. Finite generation follows from finiteness of the $p$-Selmer group. Presenting each cyclic summand by its relations gives
$$
 \theta_n\in (T)^{2+h}\prod_i(T,p^{e_i}).
$$
Modulo $T^3$ the ring relation is $DT+\binom D2T^2$, and $\binom D2$ is divisible by $D$. Consequently both positive-degree coefficients are well defined modulo $D$. If $c=[T^2]\theta_n$ is nonzero modulo $D$, then $h=0$ and
$$
 \sum_i e_i\le v_p(c)<n.
$$
At $n=1$ this already gives vanishing. At $n=2$ it allows order $p$ at most. The [Cassels–Tate pairing](https://arxiv.org/pdf/math/9911267#page=2) on an elliptic curve is alternating and nondegenerate modulo the maximal divisible subgroup. A finite $p$-primary part has zero intersection with that subgroup, and pairs trivially with other primary parts. Its order is a square, ruling out $p$.

## Finite computation

Use the [definition on p. 5](https://kurihara.math.keio.ac.jp/RefinedConjectures%28KimKuirhara%29.pdf#page=5), summing once per pair $\{\pm a\}$ of units modulo $b=p^{n+1}$. With the [least real period and twist formula](../vela/README.md#exact-arithmetic-input) the coefficient we compute is
$$
 c=\sum_{1\le a\le b/2,\ p\nmid a}\binom{j(a)}2 s(a/b)\pmod D,\qquad
 (1+p)^{(p-1)j(a)}=a^{p-1}\pmod b.
$$
Here $j$ is taken in $[0,D)$ and $s$ is the real normalized modular symbol. The full real period would give half the result, a unit change. Reversing the generator leaves the quadratic coefficient unchanged modulo $D$ because the linear moment vanishes there. Each $8s$ is computed as a sum of 64 signed level-32 paths. The [C++ replay](sweep.cpp) caches edges by projective bottom row modulo $18496=64\cdot289$. The chart at $q^k$ uses $(1,d/c)$ if $c$ is a unit, otherwise $(c/d,1)$. The first chart has $q^k$ entries and the second $q^{k-1}$. A negative determinant is corrected by reflecting the top row, which preserves real symbols by conjugation. We verify the cache against direct twist evaluation for every numerator when $p\le31$, both boundary numerators otherwise and every numerator in both second layers.

At level one, $j=(1-a^{p-1})/p\bmod p$. At level two let $w=(a^{p-1}-1)/p\bmod p^2$. Then $(p-1)j=w-p\binom w2\bmod p^2$ by binomial expansion. The code checks each level-two exponent by powering. Signed 64-bit moments suffice. Each direct path uses fewer than 50 Euclidean divisions for these denominators below $136\cdot10^6$ (consecutive Fibonacci numbers give the slowest case), each edge has absolute value at most two in the base table, and $8|s|\le6400$. There are fewer than $500000$ summands per layer with $j\le3720$, so even the absolute quadratic sum is below $2.3\cdot10^{16}$.

All zeroth moments are zero. All linear moments vanish modulo $D$. Of the 165 first layers, 163 have nonzero quadratic moment modulo $p$. The remaining cases are

| $p$ | $8[T^2]\theta_1$ as a representative | $8[T^2]\theta_2$ as a representative | $c\bmod p^2$ |
|---:|---:|---:|---:|
| 19 | −9,576 | 19,840,104 | 304 |
| 61 | −32,208 | 415,915,080 | 3,294 |

Both last entries have valuation one. [exceptional.gp](exceptional.gp) independently recomputes both second layers by PARI level-32 modular symbols and indexing with tame lifts $i^{p^2}(1+p)^j$, $1\le i\le(p-1)/2$. It matches the integer moments before reduction. At 5 we additionally have the [independent point-field descent](../five/README.md).

## Why the sweep stops at 17 in the bad-reduction case

At 17, $E_{34}$ is the quadratic twist of the good ordinary $E_2:y^2=x^3-4x$ by 17. As an auxiliary test [check.py](check.py) uses the discriminant-8 twist of the base form for $E_2$, then weights each numerator at conductor $17^2$ by $(a/17)$. This gives $8$ times the constant, linear and quadratic terms $(0,0,3)\bmod17$. A Fitting inclusion for this quadratic tame component together with the base twisted Selmer comparison would be promising. The cited theorem uses the trivial tame component of a good-reduction curve. We make no vanishing inference from this auxiliary computation. The separate [bound at 17](../five/README.md#the-ramified-prime-17) details what is known here.

## Reproduce

Run from the root with Python 3.10+, C++17 and optionally PARI/GP 2.19.1. The [combined replay](../independent/check.sh) checks exit status, GP errors and transcripts.

```sh
python3 -B research/cyclotomic/primary/check.py
gp -fq -s 128M research/cyclotomic/primary/exceptional.gp
```

Started on `codex/vela-13-9` from published `090bb26da61645a82955aaa117df5be81a965ad0`.
