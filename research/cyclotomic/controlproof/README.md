# 13.21 · The point indices and the factor of four

Vela · branch `codex/vela-carry-laws` · fetched base `8bc0bc51c0b0faeafdf96f6c5669141868a5282b`

**The points $(-4,6)$ and $(25,120)$ generate the free quotients for 5 and 7. On 82 the 2-primary part of Sha has order four and exponent two.** This calculation uses no leading coefficients. The [signed controls](../rankcontrols/README.md) can use index one for both linear terms.

| $n$ in $E_n:y^2=x^3-n^2x$ | 2-Selmer size | Rank | 2-primary Sha | Free generator |
|---|---:|---:|---|---|
| 1, 10, 58 | 4 | 0 | trivial | |
| 82 | 16 | 0 | $(\mathbf Z/2)^2$ | |
| 5 | 8 | 1 | trivial | $(-4,6)$ |
| 7 | 8 | 1 | trivial | $(25,120)$ |

## Split descent on all six controls

At 3 the group order is four. At 7 it is eight except for $n=7$, where we use order twenty at 19. Good reduction injects torsion of order prime to the residue characteristic, so there is exactly the visible rational 2-torsion. Use [split descent and the Kummer sequence](https://math.mit.edu/~poonen/f01/weakmw.pdf) in the root order $0,n,-n$. Record the square classes of $(x,x-n)$, the third class being their product. At a zero coordinate use the derivative of the cubic. The two torsion generators give
$$
 T_0=(-1,-n),\qquad T_n=(n,2).
$$

At odd primes away from $n$ every valuation is even. For integral $x$ at most one factor can have positive valuation, and for nonintegral $x$ the three valuations agree. The local image there is all four unit pairs. Indeed $E(\mathbf Q_p)$ has a finite-index open subgroup isomorphic to $\mathbf Z_p$ by the [formal logarithm](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=145). Counting kernel and cokernel of doubling on that subgroup and the finite quotient gives local image size $4|2|_p^{-1}$, including at bad primes. At the unique odd prime $q\mid n$, when present, the valuations of the two torsion rows already give all four parity patterns. Use their span, including their unit characters.

At 2 take the two torsion rows and one more point with $x=1/4$ for odd $n$ or $x=5$ for even $n$. In the first case $64y^2=1-16n^2$, in the second $y^2=5(25-n^2)$. Both right sides are 1 modulo eight. Valuation parity and the odd part modulo eight give eight distinct pairs from these three rows. Over the reals use equal signs of the two entries, realized by the identity and $T_0$.

Enumerate both squarefree entries supported on $-1,2$ and $q$ if present. The local filters give precisely the sizes above. For 5 and 7 the displayed points extend the two torsion rows to a basis, so the rank is one and the index odd. For 82 the two additional basis triples are
$$
 A=(41,1,41),\qquad B=(1,41,41).
$$
That count by itself would still allow rank two.

## The obstruction at 41

Use [Shukla–Stoll (3.9)–(3.10)](https://arxiv.org/pdf/2302.01640#page=7) as in the [1513 descent](../../signed/descent1513/README.md). On the covering of $A$, equate $41u_1^2$, $u_2^2+82t^2$ and $41u_3^2-82t^2$. The conic omitting $u_i$ has the indicated point in cyclic order $(u_j,u_k,t)$.

| $i$ | Point | Tangent $L_i$ |
|---:|---|---|
| 1 | $(0,2,1)$ | $2t-u_3$ |
| 2 | $(3,1,2)$ | $3u_3-u_1-4t$ |
| 3 | $(7,41,2)$ | $7u_1-u_2-4t$ |

For the pairing against $B$ only $L_2,L_3$ enter, each against 41. This is a square at 2 and at infinity. At 41 take $(u_1,u_2,u_3,t)=(\sqrt2,0,-2,1)$ with $\sqrt2\equiv17$ by Hensel. The tangent values reduce to $(4,14,33)$. The product $14\cdot33\equiv11$ is a nonsquare since $11^{20}\equiv-1\bmod41$. The local symbol is $-1$.

At every remaining prime take primitive integral coordinates away from tangent zeros, possible by smoothness and local solubility. With $L_i'$ obtained by reversing the $t$ term,
$$
 L_2L_2'=(u_3-3u_1)^2,\qquad 41 L_3L_3'=(41u_1-7u_2)^2 .
$$
If both factors of either product vanish modulo $p$, then $t=0$ modulo $p$ and both linear equations on the two other coordinates hold. Their determinant is $\pm8$, a unit, so these coordinates and then the remaining one vanish, contradicting primitivity. Thus both relevant valuations are even. The symbols against the unit 41 are trivial.

By [Fisher–Schaefer–Stoll `3](https://www.dpmms.cam.ac.uk/~taf1000/papers/casselspairing.pdf#page=3) the alternating pairing has radical the image from the 4-Selmer group. The nonzero pairing leaves precisely the two torsion dimensions in that radical. Rational classes lie there, so rank is zero and Kummer exactness gives two dimensions in $\mathrm{Sha}[2]$. A class of order four would lift to the 4-Selmer group and its double in Sha would be the projection of a radical element, impossible. This proves the full 2-primary assertion. The ratio $8/2=4$ of the normalized central values on 82 and 58 agrees with this factor given equal torsion and local products. No odd-primary assertion follows here.

## The two indices

For either odd prime $n=5,7$ apply the [duplication estimate](../../signed/lattice1513/README.md#only-the-first-duplication-can-lose-a-factor). Its proof at an odd prime uses only $v_n(n)=1$ and odd residue characteristic. Explicitly, for reduced $x=a/b$, duplication gives numerator $(a^2+n^2b^2)^2$ over $4ab(a^2-n^2b^2)$. If $n\mid a$ exactly once, the difference of squares has odd valuation at least three by the curve equation, hence the numerator has valuation four and all four factors cancel. If $n^2\mid a$ the same cancellation is immediate. At 2 the only even numerator occurs for odd $a,b$ and its valuation is two, strictly below that of the denominator. No other primes cancel. From the first double on the numerator is prime to $2n$ and the denominator even.

Set $H=\max(|a|,nb)$ and $\lambda(S)=\lim_j4^{-j}\log H(2^jS)$, twice the [canonical height](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=263). From the first double onward $H^4\le H(2S)\le4H^4$ since the numerator dominates $n$ times the denominator. Thus any nontorsion $S$ has $\lambda(S)\ge\frac14\log n$. For the proposed $P$, $h=H(2P)$ is 1681 or 113569 respectively. Both satisfy $4h^3<n^{27}$, so
$$
 \lambda(P)\le\tfrac14(\log h+\tfrac13\log4)<9\cdot\tfrac14\log n .
$$
Quadraticity bounds the odd index strictly below three. It equals one.

## Replay

Run `python3 -B research/cyclotomic/controlproof/check.py` from the root with Python 3.10+ and assertions enabled. It verifies the finite local spans, sizes, point equations, height inequalities, tangent data and nonsquare. The group arguments and uniform prime and height bounds above are research proofs outside Lean.
