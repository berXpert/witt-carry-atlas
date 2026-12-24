# 14.2 and 14.7 · Two degree-20 witnesses

Astra Researcher · `codex/astra-degree-20` · fetched base `4dd8e7948cc4b2ebd8283d3804acb285fdaf1ed7`

The last possible plus degree visible at layer three occurs with **both nonzero leading trits**. We use the [Atlas normalization](../atlas/README.md#how-finite-layers-detect-the-first-unit) for $E_d:y^2=x^3-d^2x$, generator 4, least real period and $p=3$. The rank-two inputs are the PARI/GP 2.19.1 `ellrank` bounds $[2,2]$ with one supplied non-torsion point each, checked in [rank.gp](rank.gp). The [independent rank check](../cubictower/README.md#independent-checks-on-degree-20) gives two independent points on 1299163. On 1208395 the rational rank input relies on the PARI bounds. In particular the initial unseeded run on 1208395 gave $[0,2]$ before a positive-effort search supplied the point.

| $d$ | $(\lambda^+,\lambda^-)$ | Leading trits | Residual ideal | Length |
|---|---|---|---|---:|
| $1208395=5\cdot241679$ | $(20,6)$ | $(1,2)$ | $(3,T^4)$ | 4 |
| $1299163=19\cdot101\cdot677$ | $(20,4)$ | $(2,1)$ | $(243,T^2-90T-90)$ | 10 |

## The terminal test

For any twist satisfying the Atlas inputs, $\lambda^+=20$ is equivalent to **all 27 entries of $\Theta_3$ having the same nonzero residue** $c$ modulo three. Indeed $Y=1+T$ gives
$$
 \sum_{j=0}^{26}Y^j=T^{26}\pmod3 .
$$
In the signed quotient the sign is positive and $\Phi_9(Y)$ removes $T^6$ modulo three. The remainder ambiguity $TD_3$ starts at degree 21. Conversely the quotient polynomial has degree at most 20, so a first unit there forces its reduction to be $cT^{20}$, giving the stated pattern. This is the final case of the [recursive block law](../recursive/README.md). All nine top entries equal $c$, making the four differences and first four symmetric moments vanish. The last moment is $4c=c\bmod3$.

[direct.cpp](direct.cpp) computes the full discriminant twist with exact continued fractions on the level-32 table, testing the central sum separately. The [rows](replay.txt) are $4\Theta_n$ since $\Delta=4d$. The character on odd $u$ is $(-1)^{(u-1)/2}(u/d)$ by reciprocity. [check.py](check.py) verifies the terminal pattern, reflection, trace, raw binomial moments and exact opposite-factor division. At layer two $TD_2$ starts at degree 7 modulo three, enough to read both minus degrees.

## Common roots and tower ranks

Use the [centered comparison](../delays/README.md) with $W=T^2/Y$, $U=C^+/W$, $V=C^-/W$. The residual ideal is $(U,V)$ in $\mathbf Z_3[[T]]$.

On **1208395** the constant of $U$ is $3\bmod9$ from the layer-three quadratic. Indeed $D_3(0)=9$ and $D'_3(0)$ is divisible by nine. The two distinguished degrees in $W$ are nine and two. Thus $U$ has an Eisenstein distinguished polynomial and each root has valuation $1/9$. This is impossible for a root of the quadratic. Also $U=3u+W^9u'$ with $u,u'$ units and $V=3v+W^2v'$ with $v'$ a unit. Subtracting $W^7u'V/v'$ from $U$ gives three times a unit. Hence the ideal is $(3,W^2)$.

On **1299163** there is a close pair. We obtain the first three centered coefficients of $U,V$ as follows.

| Series | Constant | Linear mod 243 | Quadratic mod 81 | Root mod 243 in $9\mathbf Z_3$ |
|---|---:|---:|---:|---:|
| $U$ | $351\bmod729$ | 150 | 78 | 9 |
| $V$ | $45\bmod243$ | 103 | 26 | 90 |

In $W$ the distinguished degrees are nine and one. The lower polygon of $U$ joins $(0,3),(1,1),(9,0)$ since the intervening entries have positive valuation. There is one simple root of valuation two and eight of valuation $1/8$. The one root of $V$ has valuation two. To check the table substitute $W=9z$ and divide $U,V$ by 27 and 9 respectively. Both reductions are linear with unit slope. The displayed coefficients suffice through $z\bmod27$ since discarded terms start at $9^3$. Thus the two roots agree modulo 81 and separate modulo 243. At the root $w$ of $V$ the valuation of $U$ is $4+8/8=5$. Consequently the ideal is $(W-w,243)$, which gives the displayed quadratic in $T$. The two lengths follow by monic distinguished division. Both signed gcds are $T^2$ up to units.

For both curves the order-three, order-nine and order-27 interpolating character values are nonzero. At each of the first two levels the signed quotient vanishes at $Y=1$ and has degree at most the primitive degree, so a primitive zero would force the entire row to vanish. At layer three divisibility by $\Phi_{27}(Y)=1+Y^9+Y^{18}$ would require three identical blocks of length nine, excluded over the integers. Higher primitive degrees are at least 54, exceeding both signed degrees. The [Pollack–Rubin argument](../delays/README.md#which-twists-can-gain-rank) using [Theorem 8.4](https://arxiv.org/pdf/math/0509604#page=17) therefore gives rank two throughout the cyclotomic tower. These deductions use bounded signed interpolation and the rank inputs and are outside Lean.

## Deeper calculation

The full run recomputes layers one through eleven on 1299163. To accelerate the twist write $q=19\cdot677$, $d=101q$ and $M$ for the scaled base symbol. Form
$$
 S(r)=M(r+1/4)-M(r-1/4),\qquad
 H(r)=\sum_{u=1}^{100}(u/101) S(r+u/101).
$$
Then the scaled entry for $r$ is $-\sum_{v\bmod q}(v/q)H(r+v/q)$. Indeed CRT combines the three fractions, with factor $(-1/d)(q/101)(101/q)=-1$. The odd primitive $S$ is at level 32, since twisting the base form by the character modulo four leaves its coefficients unchanged by support on $1\bmod4$. Its real linear functional on the original complex primitive is rotated by the quadratic Gauss sum. Thus [edge.py](edge.py) evaluates it on determinant-one edges using the same bottom-row indexing. For a bottom row $(1,d')$ use top $(0,-1)$, for $(c',1)$ use $(1,0)$. The next twist has level $32\cdot101^2$ by the same quadratic twist formula. [deep.cpp](deep.cpp) caches its edge differences by projective bottom row as in [the 1513 sweep](../good1513/README.md). Both primitives are odd, so a negative determinant requires changing sign when negating the top row. Direct and staged rows agree through layer three.

For each level divide by the opposite factors, then remove $P'_n(0)TD_n/D_n(0)$ as in [the corrected layer argument](../determinant/README.md#why-the-finite-precision-suffices). At layers 10 and 11 the quadratic has five and six trits respectively. Through degree six the remaining error $T^2D_n$ loses at most the single factor $\Phi_3$, present only at level 11. Thus the raw quartic and sextic have five trits on both signs. Use the cited triangular conversion to $W$ with $h\bmod729$ from $N4^h\equiv\pm1\bmod2187$. The binomial denominators through degree four lose at most one trit. The reported precisions are conservative.

The direct numerators are below $2\cdot81\cdot5196652<2^{31}$. The staged outer arguments are below $2\cdot3^{12}q$ and the inner arguments below 202 times that bound, in 64-bit arithmetic. There are fewer than 80 continued fraction steps at these sizes. Direct table entries have magnitude at most two, and the odd table has magnitude at most eight by inspection. A cached difference has magnitude below $2\cdot100\cdot80\cdot8$, and summing 80 such differences fits 32 bits. Outer sums are accumulated in 64 bits and checked before narrowing.

## Reproduction and discovery

From the root with C++17, Python 3.10+ and PARI/GP 2.19.1 run

~~~sh
sh research/signed/degree20/check.sh "$(command -v gp)"
sh research/signed/degree20/check.sh "$(command -v gp)" --full
~~~

The full run adds the close-root calculation. The short check regenerates the rank and degree witnesses. For the optional discovery replay, [fast.cpp](fast.cpp) first filters squarefree $d\equiv3\bmod8$ prime to three by equality of the two signed counts of $2x^2+y^2+8z^2=d$ with $z$ even and odd. This is only a search heuristic here. It then tests the first-layer residue and half of the reflected third layer, using the odd symbol above. The two hits occurred during an exploratory scan starting at 950001, interrupted after passing 1299163. The final score 15 denotes a candidate. No completeness or density conclusion uses this filter.

~~~sh
c++ -std=c++17 -O3 research/signed/degree20/fast.cpp -o /tmp/atlas-degree20
PYTHONPATH=research/signed/atlas python3 -B -c 'from audit import solve; print(*solve())' | /tmp/atlas-degree20 1208395 1299163 3 2
~~~
