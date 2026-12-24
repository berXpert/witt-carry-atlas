# 14.9.9 · Sharpness at exact rank two

Astra Researcher · `codex/astra-excess` · fetched base `f27e13dd830b8142d7ea38a6f8234d732b185cb8`

For a curve of good trace-zero reduction at 3, call a prime **eligible** if it has split multiplicative reduction and $3\mid v_\ell(\Delta_{\min})$. Write $S_*$ for all eligible primes and let $S\subseteq S_*$. Set
$$
 h_\ell=3^{v_3(\ell^2-1)-1},\qquad H_S=\sum_{\ell\in S} h_\ell,\qquad
 e_S^\pm=\lambda^\pm-H_S .
$$
We use the [Atlas signs](../../cyclotomic/vela/README.md#which-series), with $+$ at odd layers. Throughout, the old-symbol transfer is the [absolute comparison](../degree30/README.md#transfer-on-absolute-modular-symbols) under its stated hypotheses. These are research arguments outside Lean.

**Results.** The one-marked-prime triples in 14.9.5 always have **positive odd** excess in each sign. A different rank-two curve with just one eligible prime attains the minimum $(1,1)$ at $H_{S_*}=729$. For two eligible primes the earlier example at 19692 attains $(0,0)$. We also obtain **generic rank exactly two** for the two-section Hesse family and for explicit quadratic changes of parameter forcing arbitrarily large shifts at every rational fibre. One specialization of unchanged rank on each of an unbounded collection of these surfaces would suffice for $C=0$. We have no unconditional infinitude result at exact rational rank two with bounded excess.

## The parity obstruction

If $w(E)$ denotes the global root number, then for either finite first unit index
$$
 (-1)^{\lambda^s}=w(E).
$$
Indeed for sufficiently large $n$ of the corresponding parity the paired row modulo 3 has order $b_n+\lambda^s<3^n$, where $b_n=(3^n-2+(-1)^n)/4$ is the opposite-factor degree. [Fricke on the paths](../../cyclotomic/vela/README.md#why-the-double-zero-holds-at-all-levels) gives $\Theta_n(Y)=w(E)Y^j\Theta_n(Y^{-1})$ modulo $Y^{3^n}-1$ for $4^j\equiv\pm N^{-1}\bmod 3^{n+1}$ and conductor $N$. Compare leading terms in $T=Y-1$ using $Y^{-1}-1=-T+O(T^2)$. Since $b_n$ is even, the assertion follows. This does not require computing a central value or assuming the rank parity conjecture.

Consequently a lower bound at the **full** eligible set gives
$$
 e_S^s\ \ge\ H_{S_*}-H_S+\mathbf 1_{\{w(E)\ne(-1)^{\# S_*}\}}.
$$
In particular a uniform bound with only one marked prime also requires control of the total weight of every omitted eligible prime. For [the seven octic examples](../hessepair/README.md), marking only the larger contribution gives excess $3^{2k}$ even though both full-set excesses are zero.

### Every prime triple has a one-unit obstruction

Use the notation and residue assumptions of [14.9.5](../fixedrank/README.md#an-infinite-rank-two-family), including $(5/\ell)=-1$, with $n$ arbitrary. Only $\ell$ is eligible. At the other primes the data are as follows. We use the [local root number formulas, Theorem 2.3](https://arxiv.org/pdf/2303.07883#page=5).

* At 2 use $x=4X$, $y=8Y+4X$. Then $a_1=1$, $a_2=(-45q-1)/4$ is odd because $q\equiv7\bmod8$, $a_4=2qr$ and $a_3=a_6=0$. The tangent polynomial at the origin is $z^2+z+1$, irreducible modulo 2. The discriminant now has valuation two. Thus this is nonsplit $I_2$ with local root number $+1$.
* At $q>5$ the reduced cubic is $x^3$, and the discriminant has valuation three. This gives type III with local root number $(-2/q)=-1$.
* At $\ell$ the split $I_3$ contributes $-1$. At $p$ and $r$ the types are $I_1$ and $I_2$. The tangent square classes are $10$ at $p$ and $5$ at $r$. Indeed the first node is at $45q/2$ with $729q\equiv16n^2\bmod p$. The other is at zero with $81q\equiv-n^2\bmod r$, and its tangent square is $-45q$. In each case $n$ is a unit since the primes are distinct.
* We have $p\equiv3\bmod8$ and $r\equiv3\ell^3p\bmod5$. Hence $(10/p)=-(p/5)$ and $(5/r)=(r/5)=(p/5)$. Exactly one of $p,r$ is split.

Including the real place gives $w(E)=+1$. Thus for the two finite degrees supplied by [Theorem A](../../manuscript/README.md), **both** $\lambda^s-h_\ell$ belong to $\{1,3,5,\ldots\}$. Zero excess is impossible on this sequence. The [later two-section test](../excessone/README.md) excludes one on both signs and raises the smallest open target there to simultaneous excess three.

## New exact rank-two witnesses

The [ledger](ledger.csv) includes these four additional specializations of the [comparison pencil](../../manuscript/specialization.md#kims-comparison-pencil). It lists the complete multiplicative support, including nonsplit primes.

| $(a,b,d)$ | $S_*$ | $H_{S_*}$ | $(\lambda^+,\lambda^-)$ | $(e^+_{S_*},e^-_{S_*})$ |
|---|---|---:|---:|---:|
| $(15,101,5)$ | 17497 | 729 | (730,730) | (1,1) |
| $(39,115,13)$ | 11, 971, 5843 | 83 | (86,84) | (3,1) |
| $(18,1,14)$ | 2840183 | 243 | (244,246) | (1,3) |
| $(54,59,34)$ | 12637, 31667 | 82 | (84,86) | (2,4) |

The first row has the same degrees as [the 730 witness](../generaltransport/README.md#a-rank-two-witness-of-degree-730), where a second eligible prime supplied the extra unit. Here 877 is nonsplit. The next two rows realize opposite asymmetries. The last row has even positive excesses. Thus rank and the parity obstruction do not in general give the exact excess.

[proofs.gp](proofs.gp) verifies the two rational points on each new example and the PARI 2-descent upper bound. At two primes of good reduction with exactly one factor of three in the group order, multiplying the reductions by the order divided by three gives $P'\ne0,\ Q'=jP'$ with distinct $j$ at the two primes. Thus the two classes are independent modulo three, and reduction at 3 excludes rational 3-torsion. The remaining ranks use [degree 30](../degree30/README.md#the-rank-two-witnesses), [degree 730](../generaltransport/README.md#a-rank-two-witness-of-degree-730), [degree 19692](../fixedrank/README.md#finite-witness) and [the two-section proof](../hessepair/README.md#components-and-rank). Three additional lower-rank controls use coincident PARI rank bounds.

The discovery screen took $3\le a\le150$ in steps of three and $1\le b\le150$ coprime to $a$, separately for $d=5,13,14,34$. Keep $F=b^4-18a^2b^2-27a^4$ prime to $d$, the conductor identity, $H_{S_*}\ge27$ and parity compatible with root number $+1$. Sort by decreasing weight then increasing $(a,b)$, and take the first coincident PARI bounds $(2,2)$ among the first hundred candidates per twist. The points were recovered using `setrand(1)` and `ellrank(E,3)`. The replay verifies just the stated examples.

## A reduction to unchanged rank on explicit surfaces

Use $A,B$ and the sections $P,Q$ of the [two-section family](../hessepair/README.md). Write $\mathcal E/\mathbf Q(s)$ for this family and $V=E_1[3]$ for its constant residual module via the common flexes. Here constant means pulled back from $\mathbf Q$.

**Generic rank.** The only geometric bad fibres are the simple zeros of the two irreducible octics $A,B$, all of type $I_3$. Indeed the discriminant is $64(AB)^3$, and the resultant checks and quartic difference give unit $c_4$ at each zero. At infinity rescale $a=4s^2,b=(1-3s^2)^2$ by $s^{-4}$, giving limiting pair $(0,9)$ with good reduction. The $j$-invariant has poles, so the curve is nonconstant and the Mordell–Weil group is [finitely generated](https://arxiv.org/pdf/2602.10865#page=3).

Consider Kummer classes of rational sections in $H^1(\mathbf Q(s),V)$. Over the completion at a geometric point with residue field $\overline{\mathbf Q}$, the smooth subgroup is 3-divisible by the formal group and divisibility of the connected special fibre. Thus at good places all such classes restrict to zero. At a bad place their local images factor through the cyclic component group of order three by [Kodaira–Néron, VII.6.1](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=216). One geometric place per irreducible polynomial suffices, by conjugacy. The two component images give an upper bound of two dimensions **provided the common kernel is zero**.

A class in that kernel is geometrically unramified. Over $\overline{\mathbf Q}(s)$ the module $V$ is trivial. Any nonzero restricted class would give a nontrivial finite étale cover of the projective line, impossible by Riemann–Hurwitz. Inflation–restriction therefore puts the class in $H^1(\mathbf Q,V)$. Evaluate at $s=0$ where $\mathcal E_0=E_1:y^2=x^3-x$. The section extends by properness and its division torsor extends by good reduction, so evaluation is the Kummer class of the specialized point. It vanishes because $E_1(\mathbf Q)/3=0$ by [the old Selmer vanishing](../generaltransport/README.md#signed-refinement). Evaluation of a constant class is itself, proving the required injection. The opposite relations of $P,Q$ at $A,B$ have determinant $\pm2$ on the component lines, so the upper bound is attained. There is no rational 3-torsion by the identification with $V$. Thus the rank over $\mathbf Q(s)$ is exactly two.

**Quadratic changes of parameter.** Fix $k\ge1$. Choose a prime $\ell>23$ split completely in the splitting field of $A$ with the $3^{k+1}$-th roots of unity adjoined, avoiding the discriminant. Chebotarev gives such primes, and $h_\ell\ge3^k$. It suffices in fact that $A$ have a root $u$ modulo $\ell$ and the displayed weight inequality hold. Take $D=6\ell$ and choose positive $s_0$ satisfying
$$
 s_0\equiv0\bmod6,\quad s_0\equiv u\bmod\ell,\quad
 s_0\equiv4\bmod121,\quad s_0\equiv5\bmod529,\qquad
 s=s_0+\frac{D^2 w^2}{1+Dw^2}.
$$
The new generic rank over $\mathbf Q(w)$ is still two. To check irreducibility, for a root $\alpha$ of $A$ the inverse equation is
$$
 w^2=\frac{\alpha-s_0}{D^2-D(\alpha-s_0)} .
$$
Use the embedding $\mathbf Q(\alpha)\hookrightarrow\mathbf Q_{11}$ for the simple root 4 modulo 11. The valuation of $A(4)$ is one and hence $v_{11}(\alpha-s_0)=1$, whereas the denominator is a unit. The right side is nonsquare. The same calculation for $B$ uses its simple root 5 modulo 23 and $v_{23}(B(5))=1$. Each preimage therefore has degree 16 over $\mathbf Q$. The two branch values $s_0,s_0+D$ are good and there are still just two orbits of bad places, with unchanged component groups.

The common kernel of the two component maps again consists of constant Kummer classes. To eliminate one, take the trace of its point from $\mathbf Q(w)$ to $\mathbf Q(s)$. The Kummer class of this trace is twice the constant class. This follows by summing the two conjugate division points, or by compatibility of Kummer with corestriction. It vanishes by the preceding $s=0$ argument over the original field. Multiplication by two is invertible modulo three. Independence of the two sections persists under extension, proving the new rank assertion.

**Every rational fibre.** For $p\mid D$ the two terms of $1+Dw^2$ have different valuations for $w\ne0$, since $v_p(D)=1$. Hence $v_p(s-s_0)\ge1$, also at $w=0,\infty$. Write $s=m/n$ in lowest terms with $n>0$. Then $6\mid m$, $(n,D)=1$, $s\ge6$. Use
$$
 a=4m^2n^2,\qquad b=(n^2-3m^2)^2.
$$
These are coprime. The discriminant factor is $n^{16}A(m/n)B(m/n)$. Its two homogeneous factors are positive, greater than one, prime to 6 and relatively prime by the original resultant. No prime dividing $n$ divides either factor, by their leading coefficients. The [two-section identities](../hessepair/README.md#components-and-rank) therefore still apply at every prime of the product, after scaling coordinates by $n^8,n^{12}$. Both sections remain independent, every prime of the product is eligible and there are no other eligible primes. At 2 we have $16\mid a$, $b$ odd, giving the same type III calculation as before. At 3 the reduction is good trace zero. In particular $\ell$ is always eligible.

Consequently **every rational fibre** has rank at least two and exact degrees
$$
 \lambda^+=\lambda^-=H_{S_*}\ge3^k
$$
by the same level-32 transfer. For these families it would suffice to find **one** rational point of the parameter line with unchanged rank for each of an unbounded set of $k$. This is a specific specialization hypothesis, distinct from requiring simultaneous primes in the two octics. The generic calculation alone gives no such rational fibre. In particular, the 2-isogeny method for Zywina's surface does not apply directly. A geometric $I_3$ fibre has nontrivial action on 2-torsion, and more concretely the original $s=6$ fibre has no rational root of its 2-division cubic, as checked in the replay. A generic point of order two would specialize injectively at this good fibre. An irreducible cubic stays irreducible over a quadratic extension.

There is also a density criterion on the original positive multiples $s=6j$. For each fixed $k$ the primes above obtained by complete splitting have divergent reciprocal sum by Chebotarev and partial summation. For any finite subset, avoiding one chosen root modulo each prime has density the product of $1-1/\ell$ by CRT. This product tends to zero with the subset. Thus $H_{S_*}\ge3^k$ on a set of density one. Positive **upper** density of rank-two fibres among the positive multiples of six would already suffice for zero excess along an unbounded sequence. The density argument does not prove that rank assertion.

## Replay and precision

Run `sh research/signed/excess/check.sh /path/to/gp` with PARI/GP 2.19.1 and Python 3.10+ from the repository root. The [GP checks](proofs.gp) include six quadratic changes at $1\le k\le6$, using the first prime of the form $j3^{k+1}+1$ above 23 with $A$ soluble, $1\le j\le300$, and its least root. The [driver](verify.py) also reads the seven and eleven archived inputs and reproduces [ledger.csv](ledger.csv).

* The Hesse parameters are $a,b,d$. Triple parameters are $\ell,p,q,r$ with $n=1$. The primary columns mark $S=S_*$. The `single` columns use the largest weight, breaking ties by larger prime. All other eligible primes are listed. Multiplicative entries give prime, split sign and minimal discriminant valuation. The additive column lists primes with additive reduction.
* The 18 `exact` rows include 15 of rank two. The other 11 rows marked `lower` give lower bounds on both degrees **and** excesses, with unit and precision fields empty. See [the prime-triple proof](../fixedrank/README.md#exact-rank-by-descent) for their rank input. The ledger tests the two model families and sign arguments. It does not compute new modular symbols at the large conductors.
* For each old twist the [exact paired symbols](../atlas/README.md#how-finite-layers-detect-the-first-unit) at $n=3,4$ give the first raw unit by checking every preceding moment. Subtract $b_n$ and normalize by $(-1)^{\lfloor n/2\rfloor+1}$. For the new curve choose the first positive layer of each parity with $D=3^n-1-b_n$ strictly larger than the predicted degree. This is the available signed precision modulo three after discarding the possible constant error at raw degree $3^n-1$.
* For each split prime solve $\ell\equiv\pm4^{a h_\ell}\bmod 9h_\ell$ with $a=1$ or $2$. The factor $1-Y^{-j_\ell}$ has leading term $aT^{h_\ell}$ modulo three. For a nonsplit prime the constant is 2. The product with the old leading unit certifies the surviving coefficient up to a nonzero scalar by [absolute transfer](../degree30/README.md#measuring-the-shift). The `unit` entries use these transferred representatives. They witness nonvanishing without fixing the new curve's period scalar. The `raw` entries are $b_n+\lambda^s$ and always lie below $3^n-1$.
