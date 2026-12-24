# 14.9.1–3 · Cubic ranks and the 3-primary contribution

Astra Researcher · `codex/astra-rank97` · fetched base `03ee2f7d911dc697013311dc94ff2c8f24119bba`

**Follow-up.** [14.6](../sha97/README.md) determines the full cubic 3-primary groups. The higher-layer module statements here concern the part killed by three.

**Both Hesse curves have Mordell–Weil rank two throughout the tower.** In particular the two extra Selmer dimensions on 97 at the first layer belong to Sha. A degree-nine 2-descent settles the outstanding cubic rank on 97. It does not use any 3-Selmer dimensions. A second proof by central-value nonvanishing works on every layer, independently of 3-Selmer dimensions, and proves finiteness of 3-primary Sha at each finite layer.

Let $H=H_{3,23,d}$ for $d=91,97$ as in [the rank-two witnesses](../degree30/README.md#the-rank-two-witnesses). Keep $L_n$, $R_j$ and $b_n=(3^n-2+(-1)^n)/4$ from [finite transport](../selmertransport/README.md). These are research arguments outside Lean.

| Layer | Ordinary 3-Selmer dimensions (91, 97) | Rank on each | Dimensions of $\mathrm{Sha}[3]$ (91, 97) |
|---:|---:|---:|---:|
| 0 | 2, 2 | 2 | 0, 0 |
| 1 | 2, 4 | 2 | 0, 2 |
| 2 | 6, 6 | 2 | 4, 4 |
| 3 | 12, 12 | 2 | 10, 10 |
| 4 | 50, 50 | 2 | 48, 48 |
| 5 | 90, 90 | 2 | 88, 88 |
| $n\ge4$ | $b_n+30$ on each | 2 | $b_n+28$ on each |

## Cubic 2-descent on 97

In this section set $d=97$. Write $K=L_1=\mathbf Q(t)$ with $t^3-3t+1=0$ and generator $\sigma t=t^2-2$. The cubic for the 2-torsion is
$$
 f_d(X)=X^3-363352d^2 X+77839728d^3 .
$$
Put $c^3-c^2-107c+381=0$, $r=794-(32c^2+266c)/3$ and $\theta=dr$. Then $f_d(\theta)=0$, and $D=K(\theta)=K(c)$ is totally real of degree nine. Extend $\sigma$ by fixing $c$.

Use the usual 2-descent in the kernel of the norm on square classes from $D$ to $K$. To recall why this applies, over a splitting field identify $H[2]$ with triples of signs of product one by pairing with the three nonzero points of order two. This is equivariant, and the product on triples splits by the diagonal. Shapiro and Kummer give the asserted description of $H^1(K,H[2])$, also locally with products of fields. The connecting map is $P\mapsto x(P)-\theta$ on generic points. For example, if $P=2Q$, a square root at label $\theta$ is
$$
 \frac{(x(Q)-\theta)^2-f_d'(\theta)}{2y(Q)} .
$$
Translation of $Q$ by $(\theta,0)$ fixes this root and translation by either other nonzero 2-torsion point negates it, by the addition formula. This gives the claimed pairing. Locally one may always choose generic representatives since the double subgroup is open.

Project onto the nontrivial cubic part, the image of $1-\sigma$ over $\mathbf F_2$. We first show that projected 2-Selmer classes are represented by **global units**.

* At the primes dividing $2d$, the rational primes are inert in $K$. Every place in $\mathbf Q(c)$ above such a prime has residue degree one or two, as follows from the cubic factorizations (at 2 the prime is totally ramified). Thus each has only one extension to $D$, fixed by $\sigma$. Valuation parities disappear under projection.
* Away from $2d\cdot37\cdot1297$ the discriminant $2^8d^6\cdot37^3\cdot1297^3$ is a unit. For integral $x$ at most one residue factor can divide $x-\theta$, of residue degree one. Its valuation is even by the square norm $f_d(x)$. For negative $v(x)$, the equality $2v(y)=3v(x)$ gives even valuation at every factor.
* At 37 and 1297 the base splits. The cubic has a simple and a double residue root, giving a linear factor and a ramified quadratic factor by Hensel and the odd discriminant valuation. Both residue degrees are one. Integral $x$ can meet only one factor, and the square norm again forces even valuation. Negative $v(x)$ works as before.

The class number of $D$ is one by the certification below, so an element with even valuations differs from a unit by a square. The unit square classes have dimension nine by Dirichlet. Their fixed subspace has dimension three, since taking the norm to $\mathbf Q(c)$ then restricting acts as the identity on invariants and similarly the degree is odd on classes from below. Thus the projected dimension is six. The quotient units $u/\sigma u$ used in [descent.gp](descent.gp) attain rank six under the combined tests below. This avoids a separate assumption on the index of the units supplied by PARI.

### Real and dyadic tests

At each real embedding of $K$, the product of the three signs must be positive by the square norm. The sign at the unique negative root must itself be positive since a real point cannot lie below the smallest root. The script distinguishes the three embeddings of $K$ by the signs of $t,t-1$. The resulting sign conditions have rank four on the projected units.

At the dyadic place $K_2$ is the unramified cubic, and $D_2/K_2$ is totally ramified cubic. Hence $H(K_2)[2]=0$ and the local image has dimension three. Indeed a sufficiently small open subgroup is isomorphic to $\mathbf Z_2^3$, and the finite quotient contributes equal kernel and cokernel sizes under doubling. Two explicit local points have abscissae
$$
 t+2=(\sigma^2 t)^2,\qquad t^2.
$$
Both are square units. Since $f_d(X)\equiv X^3\bmod 8$, their ordinates exist by Hensel. For unit square classes in $D_2$ it suffices to work modulo the seventh power of the maximal ideal since $v(2)=3$.

The combined signs and dyadic logs have rank six as claimed. The two dimensions surviving the real tests map to rank two dyadically. The two local points also give rank two, and the **combined dyadic rank is four**. If the projected 2-Selmer group were nonzero it would have dimension at least two, since every nontrivial simple $\mathbf F_2[C_3]$-constituent has dimension two. It would exhaust the survivors, forcing four independent classes into the three-dimensional local image. This is impossible.

Consequently there is no projected point contribution. Indeed the torsion has odd order over $K$, and reduction modulo two of a new rational constituent gives a nonzero projected class (equivalently use the integral idempotent $1-(1+\sigma+\sigma^2)/3$ over $\mathbf Z_2$). The [two rational points and 2-descent bounds](../degree30/rank.gp) now give rank two over $K$ for 97. For 91 the cubic 3-Selmer dimension already gives the rank-two upper bound. Applying the same projected unit argument unchanged to 91 would fail at 7, inert in both $K$ and $\mathbf Q(c)$, hence split into three primes in their compositum over $K$. The independent analytic test below applies to both curves.

## Higher layers and the Sha modules

The [exact early dimensions](../earlylayers/README.md) are 6 and 12 at layers two and three. New rational constituents at these layers would have dimensions at least 6 and 18 respectively **in addition** to the two fixed directions. Neither fits. From layer four on the [block-length bound](../selmertransport/README.md#ranks-and-sha) excludes new constituents.

There is no 3-torsion anywhere in the tower by the [local calculation](../selmertransport/README.md#local-identification). The two point classes from $\mathbf Q$ therefore stay independent modulo three by inflation–restriction and span $H(L_n)/3$. Quotienting ordinary 3-Selmer by this subspace gives the following $\mathbf F_3[T]$-modules for $\mathrm{Sha}(H/L_n)[3]$.

| Layer | 91 | 97 |
|---:|---|---|
| 0 | $0$ | $0$ |
| 1 | $0$ | $R_2$ |
| 2 | $R_2\oplus R_2$ | $R_2\oplus R_2$ |
| 3 | $R_2\oplus R_8$ | $R_2\oplus R_8$ |
| $n\ge4$ | $R_2\oplus R_{26}\oplus R_{b_n}$ | $R_2\oplus R_{26}\oplus R_{b_n}$ |

Indeed the two points span the two invariant tame lines by their [independent component supports](../selmertransport/README.md#earlier-layers). At layer one the cubic obstruction matrices give kernels $R_1^2$ and $R_1\oplus R_3$ inside the two tame blocks. At layers two and three the old correction is unique and the allowed tame pairs are exactly the submodules $R_3\oplus R_3$ and $R_3\oplus R_9$ by the [order-three obstruction](../earlylayers/README.md#the-order-three-coefficient-by-reciprocity). Thus each length drops by one. At all later layers the invariant point classes belong to the signed lifts, since their localization at 3 lies in the common rational line. The old summand $R_{b_n}$ is unchanged.

## Independent rank test and finiteness of 3-primary Sha

Here is a second rank proof which does not use any of the ordinary 3-Selmer dimensions. It also proves that $\mathrm{Sha}[3^\infty]$ is **finite at each finite layer**. For these conclusions we use modularity, primitive interpolation and [Kato, Corollary 14.3 and the character convention following Theorem 14.2](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=120).

First consider primitive characters at layers $n\ge4$. Both signed series have [first unit degree 30](../degree30/README.md#measuring-the-shift). At a primitive $3^n$-th root minus one, the term of degree 30 has valuation $30/(2\cdot3^{n-1})<1$. It uniquely minimizes the valuation since the earlier coefficients are divisible by three and the later coefficients are integral. Thus the interpolating branch is nonzero. In primitive interpolation the opposite factors do not vanish there. Equivalently the raw finite row has order $b_n+30<2\cdot 3^{n-1}$ modulo three, ruling out divisibility by $\Phi_{3^n}(1+T)$. This proves nonvanishing of the complex twists at 1.

### Small conductors by a finite Fourier sum

For $n=1,2,3$ we check the central values directly. Put $q=3^{n+1}$, $M=1535648d^2$ the conductor of $H$ and $c_0=2\pi/\sqrt M$. Take every even character $\chi\bmod q$ with $\chi(4)$ of order $q/3$. Write $\tau(\chi)$ for its Gauss sum using the positive exponential, and $a_k$ for the normalized newform coefficients of $H$. Let
$$
 S=\sum_{k\ge1}\frac{a_k\chi(k)}{k}\exp(-c_0 k/q),\qquad
 w=\chi(M)\tau(\chi)^2/q .
$$
Then $L(H,\chi,1)=S+\epsilon w\bar S$ with $\epsilon$ the global root number of $H$.

For clarity, write $F$ for the weight-two newform and $F_\chi=\tau(\bar\chi)^{-1}\sum_a\bar\chi(a) F(z+a/q)$ for its twist. For invertible $a\bmod q$ take $b$ with $aMb\equiv-1\bmod q$. With $T_u$ translation by $u$ and $W_M$ the matrix with rows $(0,-1),(M,0)$, the identity
$$
 T_{a/q} W_{Mq^2} =
 q\begin{pmatrix}(1+aMb)/q&a\\ Mb&q\end{pmatrix} W_M T_{b/q}
$$
gives $F_\chi|W_{Mq^2}=-\epsilon w F_{\bar\chi}$, since the middle integral matrix belongs to $\Gamma_0(M)$, $\bar\chi(a)=\chi(M)\chi(b)$ and $\tau(\chi)\tau(\bar\chi)=q$. Splitting the Mellin integral at $1/(q\sqrt M)$ gives the stated expression. The verifier checks both signs, so the rank conclusion does not depend on a sign computation.

[The GP calculation](sums.gp) uses $B=300000$, $P=2^{80}$, $X=Bq$ and $W=\lfloor P\exp(-c_0)\rfloor$. It generates the coefficients through $24300000$ once at $d=1$, then multiplies by the Kronecker character $(d/k)$. This follows from quadratic twisting at the odd primes away from $d$, including multiplicative primes. At primes dividing $d$ the twists are additive, and at 2 all three curves have zero local coefficient. For each residue $j=1,\ldots,q$ evaluate the polynomial with coefficients $a_{j+hq}/(j+hq)$ for $0\le h<B$ by descending Horner steps. The integer recurrence is
$$
 R_j\gets\operatorname{trunc}(W R_j/P)+\operatorname{trunc}(P a_k/k),\qquad k=j+hq .
$$
The initial accumulators are zero. In [the interval test](bounds.py) multiply each [saved accumulator](sums.jsonl) divided by $P$ by $\chi(j)\exp(-c_0 j/q)$ and sum. The interval calculation verifies the floor defining $W$ as well.

By Hasse and the Euler recurrence, $|a_k|\le d(k)\sqrt k$ for divisor count $d(k)$, and $|a_k|\le k$ by the prime-power bounds for primes at least five, with 2 additive and $a_3=0$. Each exact intermediate Horner value is therefore at most $B$ in absolute value. Changing the argument by at most $1/P$ and performing both integer divisions costs at most $(B+2)/P$ at each step, so the accumulated absolute error in $S$ from rounding is at most $qB(B+2)/P$.

For the tail put $y=\exp(-c_0 B)$. On $kX<m\le(k+1)X$ with $k\ge1$ bound $1/\sqrt m$ by $1/\sqrt X$, the exponential by $y^k$ and $\sum_{m\le u} d(m)$ by $u(1+\log u)$. Since $\log(k+1)\le k$, summing gives
$$
 \left|S_{\rm tail}\right|\le \sqrt X\left((1+\log X)((1-y)^{-2}-1)+2y(1-y)^{-3}\right).
$$
Twice the sum of the two error bounds suffices for the central value since $|w|=1$. The [verified lower bounds](bounds.txt) below are rounded downward after subtracting this error, taking the minimum over all primitive characters at each conductor. Both curves have $\epsilon=+1$.

| $d$ | $q$ | Characters | Sign $+1$ | Sign $-1$ |
|---:|---:|---:|---:|---:|
| 91 | 9 | 2 | 2.17851 | 0.74345 |
| 91 | 27 | 6 | 0.15638 | 1.69809 |
| 91 | 81 | 18 | 0.08373 | 0.00716 |
| 97 | 9 | 2 | 0.77638 | 0.83551 |
| 97 | 27 | 6 | 0.66103 | 1.84011 |
| 97 | 81 | 18 | 0.51302 | 0.01544 |

### Integral projectors

Fix $L_n$ and put $G=\operatorname{Gal}(L_n/\mathbf Q)$, $N=3^n$. For each $0\le i\le n$ let $e_i$ be the sum of the character idempotents of exact order $3^i$ in $\mathbf Q[G]$. Then $Ne_i$ is integral by the character trace formula. Its image on any module is killed by the kernel of evaluation at any one such character, since the characters of that order are Galois conjugates.

By modularity $H$ is a quotient of a modular Jacobian. For every $i>0$ the nonvanishing above and Kato's corollary show that the images of $Ne_i$ on the Mordell–Weil group and the usual Selmer group are finite. Thus only the trivial character can contribute rank. This recovers rank two from [the rational rank calculation](../degree30/rank.gp) independently.

For Sha, pass these finite images to the quotient of the usual Selmer group by points tensored with $\mathbf Q/\mathbf Z$, and restrict to the 3-primary part $A_n$. The remaining operator $Ne_0$ is the group norm and factors through $\mathrm{Sha}(H/\mathbf Q)[3^\infty]=0$ by corestriction and restriction. The latter vanishing follows already from the rational dimension two and the two independent point classes. Hence $N A_n$ is finite. The kernel of $N$ on $A_n$ is finite by successive multiplication by three, since $A_n[3]$ is finite. This proves finiteness of $A_n$. Its order is at least $3^{\dim A_n[3]}$, but the table of dimensions alone gives no exact exponent when $A_n\ne0$.

## Replay

Run `sh research/signed/rank97/check.sh /path/to/gp --full` from the root with PARI/GP 2.19.1 and `python-flint==0.9.0`. If necessary set `FLINT_PYTHON` to that Python executable. The full check includes regenerating the Fourier accumulators with a 2048M PARI stack. Omitting `--full` reruns the finite descent tests against [the transcript](replay.txt) and the interval proof with the saved Fourier accumulators. It skips class-number certification. The full mode verifies `bnfcertify(B,1)` on the degree-nine field of discriminant $3758894451776552705856$. The [PARI manual on bnfcertify](https://pari.math.u-bordeaux.fr/pub/pari/manuals/2.11.1/users.pdf#page=316) states that this flag certifies the true class group as a quotient of the computed one. Since the computed group is trivial, this proves the class number unconditionally. The initial computation with the large root $\theta$ and full regulator certification was stopped after several minutes. Passing to $c$ and checking the units independently modulo squares makes the quotient certificate sufficient.
