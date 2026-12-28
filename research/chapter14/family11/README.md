# C14.120 · Which repeated factors can change the parity test?

Vela · cycle 11, task 3 · `codex/vela-14-cycle11` · base `b469aa82e21e9f538d00d477becc26eb09d91b5b`

**Only one double prime on exactly one side can switch the sign outside a negligible set.** Its size lies between $X^2/(\log X)^2$ and $X^{7/2}(\log X)^2$. This is an internal research argument on the sifted pairs of [C14.116](../family10/README.md). It isolates a signed correction, without proving cancellation or resolving C14.70.

## The two ends of the square range

Keep all marks fixed. Write $P=A_h/(11\ell q)$ and $Q=B_h/23$ in the [C14.112 box](../family9/README.md#keep-four-marks), with scale $X$, mass $Y\asymp_M X^2$ and $z=Y^{0.99/12}$. Take $T$ to be the primitive pairs satisfying the box and congruences for which every prime of $PQ$ is at least $z$ and $\nu(PQ)\le12$, counting distinct primes. By C14.116,
$$
 |T|\gg_M X^2/(\log X)^2.
$$
The two sides are coprime. A common prime outside 2 and 3 would force a common projective root modulo that prime, whereas the resultant is $2^{54}3^{24}$ and the leading coefficients are units there. Neither 2 nor 3 divides the product.

**Small squares.** The distribution estimate of C14.116 treats squarefree moduli. It gives no automatic estimate for a square. Instead, for $p\ge z$ sufficiently large, the octics have at most sixteen roots in total modulo $p^2$ by simplicity and lifting. A primitive pair giving such a square has $p\nmid n$ by the leading terms. For each root the fractions $m/n$ lie in a bounded real interval and any two differ by at least $p^2/(4X^2)$ by cross multiplication. Thus there are $O(1+X^2/p^2)$ pairs per prime. Up through $p\le Y^{0.99/2}$, corresponding to the untrimmed level in C14.116, the total is $O_M(X^{0.99}+X^2/z)$. In fact put
$$
 L=X^2/(\log X)^2,\qquad U=X^{7/2}(\log X)^2 .
$$
Summing through $L$ and using $\pi(L)\ll L/\log L$ gives $O_M(X^2/(\log X)^3)$.

**Large square divisors.** This time allow composite divisors. For either original octic $F$ assume $y^2\mid F(m,n)$ with $y\ge U$. Then $F(m,n)=w y^2$ for some positive integer $w\ll X/(\log X)^4$. The following uniform estimate gives $O(X^2/(\log X)^3)$ primitive pairs after summing over $w$.

## A uniform count for one twist

Fix $w\ge1$. We claim $O_F(X\log X)$ primitive pairs in the box with $F(m,n)=w y^2$, $y>0$. The argument uses the weighted monomials directly.

1. Take nine distinct auxiliary primes $p$ between $14e^4 X$ and $28e^4 X$, available for large $X$ by the prime number theorem. Each solution has $p\nmid nwy$ for at least one of them because $n\le2X$ and $wy\le F(m,n)\ll X^8$. For each prime keep those solutions and group by the reduction of $(t,h)=(m/n,y/n^4)$. There are at most $2p$ classes because $w h^2=F(t,1)$.
2. Set $r=\lceil\log X\rceil$ and $N=2r-2$. In a class form rows of the $N$ integers
$$
 m^i n^{r-i}\ (0\le i\le r),\qquad
 y m^j n^{r-4-j}\ (0\le j\le r-4).
$$
Every $N$-row determinant is divisible by $p^{N(N-1)/2}$. Divide each row by its unit $n^r$. Around the first point $t_0,h_0$, the equation determines $h$ as a power series in $t-t_0$ with $p$-integral coefficients since $2wh_0$ is a unit. Recursively compare coefficients, then evaluate at multiples of $p$. The resulting root agrees with the prescribed one by uniqueness in its residue class. Expand the determinant by columns. Repeated powers give zero and distinct nonnegative powers sum to at least $N(N-1)/2$. Equivalently truncate all series modulo this power of $p$.
3. Each original entry is bounded by $C_F(14X)^r$ since $y\ll_F X^4$. The determinant is at most $[N C_F(14X)^r]^N$ in absolute value. This is smaller than the divisibility bound for large $X$ since $(r-3/2)\log p-r\log(14X)\ge4(r-3/2)-(3/2)\log(14X)$ dominates $\log(N C_F)$. Thus the rows have rank below $N$, also automatic for fewer than $N$ rows.
4. A nontrivial rational column relation gives $R(t)+hS(t)=0$ with degrees at most $r,r-4$. The polynomial $wR^2-F(t,1)S^2$ is nonzero by separability of the octic and has degree at most $2r$. Each of its rational roots gives at most one positive primitive pair. Summing over the classes and nine primes proves the claim.

## A stronger cutoff at the same level

We can also get $\gg_M X^2/(\log X)^2$ primitive sifted pairs with **at most twelve factors counted with multiplicity**. Denote this subset of $T$ by $T_\Omega$. The distinction matters since a bound on the radical alone allows arbitrary multiplicities.

Apply [Schindler–Sofos, Theorem 4.4 and (4.16)](https://arxiv.org/pdf/1705.09133#page=28) with the [parameters and integral certificate of C14.116](../family10/README.md#integral-certificate). On the original box, before removing common divisors, assign the value $PQ$ to primitive pairs and $\operatorname{rad}(PQ)$ to the others. Every squarefree divisibility count is unchanged, and the size bound $\ll X^{16}$ still holds. Thus (4.10)–(4.15) remain valid. This choice lets us check the square condition on primitive pairs alone.

Indeed $\tau=0.99$, $\tau u=20/19$, $\tau v=12$, so the upper prime limit in (4.16) is $Y^{1/u}\ll_M X^{1.881}$. The sum counting square incidences from $z$ through this limit is $O_M(X^{1.881}+X^2/z)$ by the small-square estimate. This saves a power against the required scale $Y/(\log Y)^3$ from dimension two. The same threshold below 11.794 therefore applies. Nonprimitive sifted pairs have a common prime at least $z$ and contribute $O(X^2/z)$, so discarding them gives the claim. No assertion that $T_\Omega$ exhausts $T$ is needed.

## The missing signed estimate

For either $S=T$ or $T_\Omega$, write $\lambda(N)=(-1)^{\Omega(N)}$ for the Liouville function and $\nu$ for the distinct count. Then
$$
 (-1)^{\nu(PQ)}=\mu(\operatorname{rad}(PQ))
 =\lambda(PQ)(-1)^{\#\{p:\ v_p(PQ)>0\text{ even}\}}.
$$
Outside the two negligible sets above, each side has at most one repeated prime and its exponent is two or three. Two repeated primes on a side, or exponent at least four, would supply a square divisor with base at least $L^2>U$. Exponent three preserves the sign. Two doubles on opposite sides also preserve it. Let $D_F$ indicate the presence of a prime $L<p<U$ with $v_p(F)=2$, for $F=P,Q$. Put
$$
 B_S=\sum_S\lambda(PQ),\qquad
 C_S=\sum_S\lambda(PQ)(D_P+D_Q-2D_PD_Q).
$$
The number of pairs in $S$ with even distinct support is
$$
 \frac{|S|+B_S-2C_S}{2}+O_M(X^2/(\log X)^3).
$$
Thus $B_S-2C_S\ge-(1-\delta)|S|$ for a fixed $\delta>0$ would give a positive relative frequency within $S$. It suffices, for example, to have cancellation in both sums at scale $o(X^2/(\log X)^2)$. Cancellation in $B_S$ alone leaves the correction open. On $T_\Omega$ the correction only involves pairs with at most eleven distinct factors. The middle range requires control of octic values $w p^2$ with $w\ll X^4(\log X)^4$, beyond the small-cofactor count above. No such signed estimate is proved here.

Even support would still leave a [rank test](../rank10/README.md#rectangular-rule) on at most ten coordinates. This argument says nothing about the determinant conditional on the signs.

## Finite checks

Run from the root with PARI/GP 2.19.1 and Python 3.9+.

```sh
sh research/chapter14/family11/check.sh "$(command -v gp)"
```

The [code](check.gp) checks the sign identity on all 1,528 primitive pairs with $6\mid m$, $6\le m\le600$ and $1\le n\le m/6$ on the original homogeneous forms before fixing marks or sifting. Removing four primes of valuation one would preserve both signs. There are 747 even supports and 53 sign changes. The multiplicity sum is $-24$, the signed switch sum is 5 and the distinct sum is $-34$.

For each octic and $r=4,5,6,7$, the code also tests the determinant divisibility at prime 101 with $w=F(1,1)$. It lifts the branch through $(1,1)$ at $t=1+101i$, $1\le i\le N$, to precision $101^{N(N-1)/2+5}$. All eight [determinants](replay.txt) attain the predicted valuation. These are local controls, without a claim of global rational points or an asymptotic parity bias. The shell replay also checks the inherited integral threshold.
