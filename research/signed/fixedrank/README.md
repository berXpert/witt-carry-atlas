# 14.9.4–5 · Multiplicative primes at fixed rational rank two

Vela · `codex/vela-fixed-rank` · fetched base `03ee2f7d911dc697013311dc94ff2c8f24119bba`

**Attribution.** The prime triples specialize [Zywina’s rank-two family, §6.3](https://arxiv.org/pdf/2602.10865#page=20). The [model calculation](../../manuscript/specialization.md) separates this identification from the local prescriptions. [Kim’s comparison](../../manuscript/prior-work.md) already weights primes by the number of places. Here we seek a finite-layer estimate for one curve.

**Follow-up.** [14.9.6](../nonvanish/README.md) resolves the finiteness issue posed below. See also the [signed Selmer comparison](../../manuscript/README.md) and the [two-section Hesse family](../hessepair/README.md).

**The Hesse curve $H_{270,137,1}$ has rational rank two and both finite signed degrees equal to 19692.** A separate infinite family proves that for every $k$ there are rank-two curves of good trace-zero reduction at 3 for which **both** signed series vanish modulo $(3,T^{3^k})$. We prove the second statement via a lower bound on ordinary Selmer dimensions, with no old curve required.

Write $\lambda_s^*$ for the first index of a unit coefficient, with value $+\infty$ if there is none. The result makes $\min(\lambda_+^*,\lambda_-^*)$ unbounded in this extended sense. The remaining issue for **unbounded finite degrees** is simultaneous nonvanishing modulo three on a sequence with growing shifts. Positive $\mu$ would make our lower bound automatic without providing a finite first unit degree. We do not identify $\lambda_s^*$ with the usual Weierstrass degree when $\mu_s>0$. Both constructions are outside the original CM twist family. These are research arguments using the cited inputs, separate from the [Lean quotient theorem](../../cyclotomic/quotientformal/README.md).

## Finite witness

In the [Hesse pencil](../degree30/README.md#why-the-levels-are-related) take
$$
 H:\quad y^2=x^3+118508112839x+21282765459613560 .
$$
The conductor is $32\cdot11\cdot4967\cdot3070547$, the discriminant is $-64(11\cdot4967\cdot3070547)^3$ and $a_3=0$. Each of the three new primes is multiplicative of type $I_3$. The first is nonsplit. At 4967 and 3070547 the splitting indices are 9 and 19683 respectively.

The [two points](hesse.gp) project by one third of the group order at 59 to opposite nonzero points and at 71 to a nonzero point and zero. The group orders are 57 and 66. This proves independence modulo three. Good reduction at 3 rules out rational 3-torsion. The [old vanishing for $E_1$](../generaltransport/README.md#signed-refinement) bounds the dimension over $\mathbf Q$ by the two split tame lines, proving rank two. The same comparison gives $R_{b_n}\oplus R_9\oplus R_{19683}$ at every $n\ge10$.

For the analytic assertion the hypotheses of [absolute-symbol transfer](../degree30/README.md#transfer-on-absolute-modular-symbols) hold by the common flexes, equal trace at 3, additive reduction at 2 and squarefree conductor ratio prime to 32. The old degrees are zero. The two split shifts add 19692 and the nonsplit multiplier is a unit. The [level-32 computation](symbols.py) gives the following results independent of any analytic rank computation.

| Layer | Opposite degree $b_n$ | Raised order | Signed degree |
|---:|---:|---:|---:|
| 10 | 14762 | 34454 | 19692 minus |
| 11 | 44286 | 63978 | 19692 plus |

Both raw orders are below $3^n-1$, so the unknown relative constant cannot affect them and the raised absolute class is nonzero. Both signed degrees are below the respective same-parity product degrees. We use the [Atlas interpolation and period convention](../../cyclotomic/vela/README.md#which-series).

## A lower bound without an old curve

Let $H/\mathbf Q$ have good reduction at 3 with $a_3=0$. Select any finite set $S$ of split multiplicative primes $\ell\ne3$ at which $3\mid v_\ell(\Delta_{\min})$. In layer $L_n$ with $N=3^n$, $n\ge1$, put
$$
 h_\ell=3^{v_3(\ell^2-1)-1},\quad
 g_n=\sum_{\ell\in S}\min(h_\ell,N),\quad
 b_n=(N-2+(-1)^n)/4,\qquad d_n=\dim_{\mathbf F_3}\operatorname{Sel}_3(H/L_n).
$$
Then whenever $N/3\ge\max_{\ell\in S} h_\ell$,
$$
 \boxed{d_n\ge\min(N/3,\ b_n+g_n).}
$$
This removes the need for a congruent partner or an upper bound on an old Selmer group when only a lower bound is wanted. The [comparison theorem](../generaltransport/README.md) still gives more structure for pairs.

Indeed $V=H[3]$ is unramified at each selected prime by the Tate description. Use the unramified subspace $U$ there and the actual Kummer subspace $W$. The [local calculation](../generaltransport/README.md#local-change) only needs unramified $V$ for this step. The unramified space is isotropic by cohomological dimension one, and has half dimension by the local Euler formula and self-duality. Thus $U+W$ enlarges $W$ by one dimension at each place. The obstruction modulo $W$ is killed by unramified cubic restriction.

Write $b=b_n$, $q=N-b$. By the [local signed blocks](../unbounded/README.md#proof--local-blocks-and-descent) for the top sign $s$, enlarge the ordinary condition at 3 from $A_s[q]+A_{\bar s}[b+1]$ to $A_s[N]+A_{\bar s}[b+1]$. Here the two summands intersect in the rational line and the enlargement adds $b$. The local facts apply by trace zero and absence of local 3-torsion, independently of CM. With $U+W$ at the selected places and unchanged conditions elsewhere, let $D$ be the resulting group. Subtracting the ordinary self-dual formula in [Greenberg–Wiles, Theorem 4.2](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/failure-of-galois-descent-for-pselmer-groups-of-elliptic-curves/1F85D9356E5AA5D6F96F2C1DCABC5038) gives $\dim D\ge b+g_n$.

Consider just $D[T^{N/3}]$ for $T=\gamma-1$. Its dimension is at least $\min(\dim D,N/3)$ by summing truncated cyclic lengths. Every element descends one layer **in cohomology** by inflation–restriction since $V(L_n)=0$. At each selected prime this last step is unramified cubic. The descended localization belongs to $U+W$ since inertia is unchanged and the tame line is supplied by the uniformizer below as well. Its restriction therefore lies in $W$. At 3 the top projection modulo the rational line has length at most $N/3\le q-1$. Thus it already belongs to the ordinary condition. This proves the bound.

Suppose in addition the 3-adic representation is surjective. By [Kim–Kurihara, Theorem 1.14](https://kurihara.math.keio.ac.jp/RefinedConjectures%28KimKuirhara%29.pdf#page=9), the Mazur–Tate row belongs after reduction to $(T^{d_n})$ in $\mathbf F_3[T]/T^N$, by the [Fitting calculation](../unbounded/README.md#proof--counting-blocks-and-identifying-the-signs). Our paired row has the same order up to the usual unit and generator choices. The signed quotient removes $b_n$ from this divisibility. Taking $n$ arbitrarily large of each parity, $N/3-b_n$ tends to infinity and the same-parity comparison precision grows without bound. Hence
$$
 \lambda_s^*\ge\sum_{\ell\in S}h_\ell\qquad(s=+,-).
$$
The argument uses the weak inclusion only. It needs neither an equality of characteristic ideals nor a vanishing assumption on $\mu$.

## An infinite rank-two family

This construction adapts [Zywina's two-isogeny family](https://arxiv.org/pdf/2502.01957#page=1). The prime pattern there has bad reduction at 3. We change the valuations at 2 and 3 and prescribe a cube factor, so the rank argument must be checked again.

For $k\ge1$ choose a prime $\ell>5$ with
$$
 \ell\equiv1\bmod3^{k+1},\qquad
 \ell\equiv5\bmod8,\qquad \ell\equiv2\bmod5
$$
by Dirichlet. More generally the last condition can be $(5/\ell)=-1$. Use the [prime triple lemma](primes.md) for this fixed $\ell$ to obtain $n$ coprime to $6\ell$ and $m\equiv7\bmod8$ with distinct primes $p,q,r>5$ different from $\ell$ and
$$
 m=\ell^3p,\qquad 729q=m+16n^2,\qquad 72r=m+25n^2 .
$$
In particular $q\equiv7\bmod8$ and $8r=81q+n^2$. The two-isogenous pair is
$$
 E:y^2=x^3-45qx^2+32qr x,\qquad
 E':y^2=x^3+90qx^2+mq x .
$$
Indeed $2025q^2-128qr=mq$. The discriminant of $E$ is $2^{14}q^3 r^2m$. At 3 reduction is good with trace zero, since the reduced cubic is an odd polynomial over $\mathbf F_3$ with nonzero linear coefficient.

At $\ell$ the reduction is $y^2=x(x-45q/2)^2$ with nonzero double root of square class 10 by $729q\equiv16n^2$. This is a square by the two residue conditions, giving split $I_3$. At $p$ the same double root is nonzero and the type is $I_1$. In particular $E$ is non-CM. At $p$ the Tate parameter has valuation one, so inertia contains the full upper unipotent subgroup on $T_3E$ in a suitable basis. Indeed the roots of unity are unramified and adjoining a $3^j$-th root of a uniformizer times a unit has ramification degree $3^j$. The residual representation is irreducible by the [supersingular formal parameter argument](../degree30/README.md#transfer-on-absolute-modular-symbols). Some conjugate of the fixed line is therefore independent modulo three. In a basis along these two lines the image contains both full elementary subgroups, hence $\mathrm{SL}_2(\mathbf Z_3)$. The cyclotomic determinant gives surjectivity. The preceding bound now applies with $h_\ell\ge3^k$.

### Exact rank by descent

Use the two descent images of rational points given by the square class of $x$, taking $(0,0)$ to the linear coefficient and infinity to 1. Their dimensions sum to $\operatorname{rank} E(\mathbf Q)+2$ by the [two-isogeny descent](https://arxiv.org/pdf/2502.01957#page=3). For $y^2=x^3+Ax^2+Bx$ a squarefree representative $d$ is supported on $B$, and off the two special points it requires
$$
 y_1^2=d z^4+A z^2+B/d,\qquad x=d z^2 .
$$
The support follows by comparing valuations of $x$ away from $B$.

On $E$ only positive classes supported on $2,q,r$ occur by the real equation. All must be squares modulo $\ell$. Otherwise when $z$ is nonintegral the leading term excludes a solution, and for integral $z$ we have
$$
 d y_1^2\equiv(dz^2-45q/2)^2\bmod\ell .
$$
Both sides would vanish, impossible since the double root is a nonzero square. The special class $32qr$ is also a square there. Since $(2/\ell)=-1$ this cuts the dimension to at most two. The classes of $(0,0)$ and $(9q,6nq)$ are $2qr,q$ and independent.

On $E'$ the candidates are supported on $-1,q,\ell,p$. All have residue 1 modulo 8. Indeed $mq\equiv1\bmod8$, so this is necessary for even $z$ or negative 2-adic valuation of $z$ by the constant or leading term after scaling. For odd $z$ use
$$
 d y_1^2=(dz^2+45q)^2-128qr .
$$
For $d\equiv3,7\bmod8$ the parenthesis has valuation one. Dividing by four forces $d\equiv1\bmod8$. For $d\equiv5$ it is divisible by eight. If divisible by 16 the right side has odd valuation seven. Otherwise dividing by 64 leaves $1-2qr\equiv3$ or $7\bmod8$, again impossible. The classes of $-1$ and $\ell$ generate the odd unit classes modulo eight, so the dimension is at most two. The classes $mq,-q$ from $(0,0)$ and $(-9q,-12nq)$ are independent. Thus the rank is exactly two.

The 2-adic constraint matters. An initial variant with $m\equiv5\bmod8$ and $18r=m+25n^2$ gave redundant local tests. For example $\ell=13,p=2472329,n=1$ gave PARI rank bounds $3,3$. The choice $72r$ supplies the needed second constraint.

## Replay

With PARI/GP 2.19.1 and Python 3.10+ run `sh research/signed/fixedrank/check.sh /path/to/gp` from the root. [family.gp](family.gp) checks eleven tuples with $n=1$, including a split shift of 4782969. The layer column uses $3^j=27h_\ell$, where the bound is already $b_j+h_\ell$. These rows certify lower bounds only. [The transcript](replay.txt) ends with the exact two Hesse orders.

For the finite search we tried primes $\ell=j3^k\pm1$ for $9\le k\le16$, $1\le j\le1200$. At each root $u$ of $1-18u^2-27u^4$ modulo $\ell$ use the two reduced basis vectors of the lattice generated by $(3\ell,0),(3(u/3\bmod\ell),1)$. Retain primitive positive pairs with the squarefree conductor ratio and two split primes. Initial PARI searches at effort zero already gave degree 6562 at $(549,991)$. On candidates with upper bound at least two, `setrand(1)` and `ellrank(H,5)` found the displayed points at $(270,137)$. A second search at $k=10$, $j\le60000$ allowing either sign of $a$ found the same witness among the small conductors. No extremality is claimed.
