# 14.9.7 · A single-curve comparison and an excess formula

Astra Researcher · `codex/astra-bounds-review` · fetched base `f27e13dd830b8142d7ea38a6f8234d732b185cb8`

**Audit result.** Both [C14.51](../fixedrank/README.md#a-lower-bound-without-an-old-curve) and [C14.57](../../manuscript/README.md#3-fixed-rank-and-a-second-proof-via-signed-selmer-groups) pass at the hypotheses below. The first cutoff concerns a **step** in the tower. The signed comparison must pair the analytic sign with the correct trace condition. We give direct proofs, then strengthen them. In particular the [prime triples](../fixedrank/README.md#an-infinite-rank-two-family) have **positive** excess on both signs.

## Statements

Suppose $E/\mathbf Q$ has good reduction at 3 with $a_3=0$. Put $V=E[3]$, $A=E[3^\infty]$, $L_n=\mathbf Q(\zeta_{3^{n+1}})^+$ and $L_\infty=\bigcup L_n$. Write $\Gamma=\operatorname{Gal}(L_\infty/\mathbf Q)$, $T=\gamma-1$ for a generator, $N=3^n$, $b=b_n=(N-2+(-1)^n)/4$, $q=N-b$. All dimensions are over $\mathbf F_3$. Define
$$
 d_n=\dim\operatorname{Sel}_3(E/L_n),\qquad
 P=\{\ell\ne3:3\mid c_\ell(E)\},\quad
 h_\ell=3^{v_3(\ell^2-1)-1},\quad H_S=\sum_{\ell\in S} h_\ell .
$$
Here $c_\ell$ is the rational Tamagawa number. The set $P$ includes the marked split multiplicative primes in the paper and may also contain additive primes. Set $\max\varnothing=0$.

Index the signed Selmer group $S_s$ of $A$ over $L_\infty$ by the parity $s$ of the positive layers admitted at 3. Write $\kappa_s=\dim S_s[3]$, allowing infinity. Let $K_s$ consist of the classes of $S_s[3]$, viewed in $H^1(L_\infty,V)$, unramified away from 3. Let $U_0$ be the rational Selmer group of $V$ with ordinary Kummer at 3 and **unramified** conditions at all other finite primes.

* For **any** $S\subseteq P$, $n\ge1$ with $N/3\ge\max_{\ell\in S}h_\ell$ gives
  $$
   d_n\ge\min(N/3,b+H_S).
  $$
  This extends C14.51 to the additive case.
* The signed dimension satisfies
  $$
   \boxed{\kappa_s= H_P+\dim K_s,\qquad K_s^\Gamma\simeq U_0.}
  $$
  In particular $\kappa_s\ge H_P+\dim U_0\ge H_P+\max(0,d_0-\#P)$. Equality $\kappa_s=H_P$ for either sign is equivalent to $U_0=0$ and gives equality for both.
* If $N/3\ge\max_{\ell\in P}h_\ell$ and $s$ admits layer $n\ge1$, then
  $$
    \boxed{\min(N/3,b+\kappa_s)\le d_n\le b+\kappa_s.}
  $$
  Thus $d_n-b_n$ tends to $\kappa_s$ along that parity, eventually equalling it when finite.
* For the non-CM prime triples the analytic comparison gives
  $$
     h_\ell+1\le\kappa_s\le\lambda^s<\infty .
  $$
  The upper inequality in C14.57 uses external results. The three preceding comparisons require neither a global image hypothesis nor an analytic input. The formula for $\kappa_s$ alone does **not** give an upper bound on analytic excess.

## Away from three

At any finite completion $F$ away from 3 write $W$ for the Kummer image in $H^1(F,V)$ and $U$ for its unramified subspace. The two have equal dimension. Indeed $E(F)$ is an extension of a finite group by a pro-$\ell$ group, and $U=V^I/(\mathrm{Fr}-1)V^I$, where $I$ is inertia. Both dimensions are $\dim V^{G_F}$. Each is its own annihilator in local Tate duality. For $W$ use Kummer self-duality, for $U$ use the cohomological dimension of the residue field and equality of dimensions.

### Split multiplicative case checked directly

Write $E(\overline F)=\overline F^\times/Q^{\mathbf Z}$ by [Tate uniformization](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=456), with $3\mid v(Q)$. Then $V$ is unramified since over the maximal unramified extension every unit has a cube root. With first line $C=\mu_3$, arithmetic Frobenius acts by
$$
   F_0=\begin{pmatrix}d&a\\0&1\end{pmatrix},\qquad d=\#k_F\bmod3 .
$$
The image of $W$ on inertia is exactly the tame line with values in $C$. Cube roots of representatives give the containment and a uniformizer gives equality. Hence $U+W$ consists exactly of classes whose inertia restriction lies on that line. In unramified cubic restriction the Frobenius value of an unramified cocycle changes by $1+F_0+F_0^2$ modulo $(F_0^3-1)V$.

| Frobenius | $\dim U=\dim W$ | $\dim(U\cap W)$ | After unramified cubic restriction |
|---|---:|---:|---|
| $d=1$, identity | 2 | 1 | $U$ restricts to zero |
| $d=1$, nonidentity unipotent | 1 | 0 | $F_0^3=1$ and $1+F_0+F_0^2=(F_0-1)^2=0$ |
| $d=-1$ | 1 | 0 | In an eigenbasis the norm vanishes on the $1$-line and the other line dies in coinvariants |

Thus the restriction of $U+W$ lies in $W$ upstairs in all cases. Conversely if a class restricts into $U+W$, it already belonged to $U+W$ below since inertia is unchanged and the same uniformizer supplies the tame line. In particular the jump from unipotent to identity upstairs causes no problem. Counting only primes of trivial residual Frobenius would miss two cases.

### All reduction types

Here is a proof that also handles additive primes. Over $F^{\rm ur}$ the quotient $E(F^{\rm ur})/3$ identifies with $\Phi/3\Phi$ for the geometric component group $\Phi$. Indeed the group reducing to the identity component is 3-divisible by smooth reduction over the algebraically closed residue field and Hensel lifting. Every component lifts. Thus the image of $W$ on inertia identifies with the image of $\Phi^{\mathrm{Fr}}$ in $\Phi/3\Phi$, using surjectivity onto rational components over the finite residue field by Lang's theorem.

By the [Kodaira–Néron table](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=459), the only possible geometric 3-parts are cyclic of order $3^{v_3(m)}$ for multiplicative type $I_m$, or order three in types IV and IV*. Frobenius acts by $+1$ or $-1$ on these parts, by the splitting character in the multiplicative case. This action is unchanged by unramified extensions of odd degree. It follows that the image has dimension one at the primes over $P$ and zero elsewhere. Thus $(U+W)/W$ has the same dimensions.

In fact $U+W$ is precisely the preimage of the unramified subgroup of $H^1(F,E)[3]$ in the Kummer sequence. It is contained in that preimage. The unramified group in $H^1(F,E)$ identifies by reduction with $\Phi/(\mathrm{Fr}-1)\Phi$ by [Biswas, proof of Theorem 2.2](https://arxiv.org/pdf/1311.6833#page=6). Its subgroup killed by 3 has exactly the dimensions just found. Under unramified cubic restriction this subgroup dies, since restriction on component cocycles multiplies the Frobenius value by $1+\mathrm{Fr}+\mathrm{Fr}^2$, acting by three on the relevant trivial 3-part. This proves the two restriction assertions above in general. It is essential here to apply the norm to a class killed by three.

The decomposition index is $h_\ell$ by the order of $\pm\ell$ in the principal units modulo powers of 3. Thus $\min(h_\ell,N)$ places occur in $L_n$. The step from $L_{n-1}$ to $L_n$ is unramified cubic over every such place precisely when $N/3\ge h_\ell$. If $N=h_\ell>1$ the count has reached its final value but the preceding step was split.

## The local condition at three

Over the local tower there is no 3-torsion. Reduction has order four and the formal multiplication polynomial starts with $3X$ and has first unit coefficient in degree nine. Every nonzero formal 3-torsion parameter has valuation $1/8$ by the Newton polygon, impossible in 3-power degree. This gives global vanishing too. Thus at 3 and globally, restriction identifies finite $H^1(V)$ with the corresponding invariants at infinity by inflation–restriction. Also $H^1(V)\simeq H^1(A)[3]$ there. Away from 3 the Kummer classes for $V$ map to zero in $H^1(A)$ and are exactly the kernel, since $E(F)\otimes\mathbf Q_3/\mathbf Z_3=0$.

The local signed point subgroups are 3-saturated. If a triple satisfies a trace descent equation, the difference of any relevant conjugate of the trace and the trace itself is killed by 3 and hence zero. The same argument gives saturation on passage up the tower. Thus their mod-3 images are the 3-torsion of the signed tensor conditions. Denote their increasing unions in local $H^1(V)$ by $A_s$, and the common rational Kummer line by $A_0$.

We check cyclicity without a CM hypothesis using [Kitajima–Otsuki, Propositions 3.4 and 3.16 and Lemma 3.15](https://arxiv.org/pdf/1607.03612#page=13). Take unramified base degree one and project to the trivial character of the tame group of order two. This exact projection amounts to taking our local layers. The formal group suffices since the residue order is prime to 3. In their notation the extra generator $d_{-1}$ belongs to the group generated by $d_j$ at every $j\ge0$. Successive traces give $-d_{j-2}$, and the last trace from $0$ gives $-2d_{-1}$. The trace requirements on the projected points are exactly the two parity conditions. Consequently each signed group modulo 3 is cyclic, and their sum is the ordinary Kummer group. Rationalizing the formal logarithm retains the trivial character and precisely the admitted primitive characters. This follows by decomposing the local field, a regular representation by the normal basis theorem, and testing the traces on each character. Thus at level $n\ge1$ the images have lengths $q$ for the top sign and $b+1$ for the other. Their dimensions sum to $N+1$, so their intersection is $A_0$ at every level and in the union.

A union of these nested cyclic nilpotent modules of unbounded lengths has a unique subgroup killed by $T^j$ of dimension $j$, denoted $A_s[j]$. In particular $A_s[N]$ is a local condition at level $n$, generally larger than the actual finite signed image. The ordinary local condition is
$$
 A_s[q]+A_{\bar s}[b+1].
$$
Modulo $A_0$ it is $J_s[q-1]\oplus J_{\bar s}[b]$ for $J_s=A_s/A_0$ with the same length notation.

## Direct audit of the two lower bounds

At $n\ge1$ enlarge the ordinary conditions to $U+W$ over $S$ and $A_s[N]+A_{\bar s}[b+1]$ at 3 for the top sign. Call the global group $D$. By [Greenberg–Wiles, Theorem 4.2](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/failure-of-galois-descent-for-pselmer-groups-of-elliptic-curves/1F85D9356E5AA5D6F96F2C1DCABC5038), subtracting the ordinary self-dual formula gives
$$
 \dim D-\dim D^\perp=b+\sum_{\ell\in S}\min(h_\ell,N)
$$
where $D^\perp$ denotes the global group with orthogonal local conditions. Only the dimensions of the changes enter. No surjectivity of localization has been assumed.

For C14.51 take $N/3\ge\max_S h_\ell$. On each cyclic block of length $u$, the kernel of $T^{N/3}$ has length $\min(u,N/3)$. Summing gives at least $\min(\dim D,N/3)$. Every class in that kernel descends in cohomology one step since $\gamma^{N/3}-1=T^{N/3}$. At the marked primes its predecessor lies in $U+W$, so restriction puts it in $W$. At 3 its top projection modulo $A_0$ is killed by $T^{N/3}$ and $N/3\le q-1$. The other projection already meets the required bound. This proves the first assertion including $n=1$.

For C14.57 impose $A_s[N]$ alone at 3, for either sign, and $U+W$ over $P$. Write $D_{s,n}$ for this group. Now the difference of dimensions is $g_n=\sum_{\ell\in P}\min(h_\ell,N)$. Restriction embeds $D_{s,n}$ in $S_s[3]$. At 3 the stipulated class becomes a signed point class at some finite level. At the finitely many changed places the obstruction dies after an unramified cubic step, eventually attained at every place. All other conditions already hold. In fact
$$
 D_{s,n}\simeq S_s[3][T^N].
$$
For the reverse inclusion descend in global cohomology and use the local identifications at 3. Elsewhere a class that eventually becomes Kummer is already unramified as a class in $H^1(F,E)[3]$ since the tower is unramified there. Thus it lies in $U+W$. This works also for $n=0$. In particular $\kappa_s\ge H_P$.

## The excess formula

**Local orthogonality.** The full invariant block $A_s[N]$ is self-annihilating at level $n$, including $n=0$. To see this take $x,y$ in the block and take $m>n$ admitted by $s$. Put $M=3^m$, $Q=M-b_m$. The corestriction $A_s[M]\to A_s[N]$ is surjective because restriction is injective and restriction after corestriction acts as the norm $T^{M-N}$ on this cyclic block. Lift $y$ by corestriction to $y'$, and write $\operatorname{res}x=T^{M-N}z$ there. Local Tate duality gives
$$
 \langle x,y\rangle_n
 =\langle T^{M-N}z,y'\rangle_m
 =\langle T^{M-Q}z,(\gamma^{-1}-1)^{Q-N}y'\rangle_m .
$$
Both entries on the right lie in $A_s[Q]$ since $Q-N\ge M-Q$ by $M\ge3N$ and $b_m\le M/4$. They therefore belong to the ordinary Kummer image, so the pairing vanishes. The dimension $N$ is half the local cohomology dimension. This argument uses corestriction of one argument. Simply restricting both arguments to a higher layer would multiply the pairing by zero.

Consequently the orthogonal global group $I_{s,n}$ for $D_{s,n}$ imposes $A_s[N]$ at 3 and $U\cap W$ elsewhere. Greenberg–Wiles gives the exact identity
$$
  \dim S_s[3][T^N]=g_n+\dim I_{s,n}.
$$
The $I_{s,n}$ embed under restriction since both local conditions persist. Their union is $K_s$. Indeed unramified classes of $V$ at infinity descend to unramified classes at finite layers since inertia is unchanged. Once a class of $S_s[3]$ reaches a layer satisfying the signed Selmer conditions, its mod-3 localizations away from 3 also satisfy $W$. Conversely any $I_{s,n}$ class restricts into $K_s$. Taking the union proves the excess formula. When $\kappa_s$ is finite the same argument gives a surjection from $S_s[3]$ onto the sum of the $H_P$ inertia lines with kernel $K_s$. At a sufficiently high finite layer all images lie on these lines, the kernel is $K_s$ and the dimensions agree.

For $\Gamma$-fixed classes, global descent gives exactly $U_0$, since $A_s[1]=A_0$, inertia is unchanged and unramified classes lie in $U+W$. This is the fixed space of the **union**, not necessarily $I_{s,0}$. Every nonzero discrete module here contains a fixed line by local nilpotence of $T$. Finally the ordinary rational group maps into the sum of the $\#P$ lines $W/(U\cap W)$ with kernel contained in $U_0$. This proves the rank correction and the simultaneous criterion.

**A finite test for bounded algebraic excess.** Fix $C\ge0$ integral and choose any $m$ with $3^m>C$. Over $L_m$ impose $U$ away from 3 and $A_s[3^m]$ at 3, writing the group as $U_{s,m}$. The same argument as for $m=0$ identifies it with $K_s[T^{3^m}]$. Hence
$$
  \kappa_s-H_P\le C\quad\Longleftrightarrow\quad\dim U_{s,m}\le C .
$$
Indeed a submodule of dimension at least $C+1$ contributes at least $C+1$ to the truncated dimension. The layer depends only on $C$, even when the splitting indices are arbitrarily large. This is a necessary test for analytic excess at most $C$ under the inequality below, and sufficient as well if signed characteristic equality holds.

## Ordinary dimensions versus signed dimensions

Put $B=\bigcup_n\operatorname{Sel}_3(E/L_n)$ under restriction. This group is infinite without any CM assumption. Use $D$ from the direct finite proof with $S=\varnothing$. It has dimension at least $b_n$ and embeds into $B$, since the two signed components at 3 both become Kummer in some finite layer. Let $\ell_s$ be localization of $B$ at 3 followed by projection modulo $A_0$ to $J_s$. Then $S_s[3]=\ker\ell_{\bar s}$ by the coefficient and saturation checks above.

The inverse image $D^*$ of $J_{\bar s}[b]$ has dimension $\kappa_s+b$. If $\kappa_s$ is finite the image of $\ell_{\bar s}$ is infinite and thus all of $J_{\bar s}$ by uniqueness of its finite blocks. An infinite kernel already suffices otherwise. Every ordinary class at $n$ lies in $D^*$, giving the upper bound.

Now suppose $N/3\ge\max_P h_\ell$. The kernel $D^*[T^{N/3}]$ has dimension at least $\min(\dim D^*,N/3)$ by the same truncation argument on arbitrarily large finite submodules. These classes descend in cohomology to $L_{n-1}$. At every place away from 3 eventual Kummer membership puts them in $U+W$ there. At places over $P$, the next unramified cubic step kills the obstruction, while at every other prime $U=W$. At level $n$ the projection to $J_s$ has length at most $N/3\le q-1$ and the other projection satisfies the definition of $D^*$. Thus each class lies in the ordinary Selmer group at $n$, proving the lower bound. This extends the [CM block argument](../unbounded/README.md#proof--counting-blocks-and-identifying-the-signs) by allowing one step to remove the local obstructions. The hypothesis on **all** of $P$ matters for this strengthening.

## Analytic comparison and signs

Use [Kim–Kurihara, Remark 3.1 and Sections 3.1–3.3](https://kurihara.math.keio.ac.jp/RefinedConjectures%28KimKuirhara%29.pdf#page=15). They explicitly identify the local point groups, periods, analytic interpolation and ideal inclusion in the conventions needed here.

| Admitted positive $n$ | Trace condition in Kim–Kurihara | Atlas and Kim–Kurihara analytic sign | Analytic sign in Burungale–Skinner–Tian–Wan |
|---|---|---|---|
| odd | minus | plus | minus |
| even | plus | minus | plus |

For instance, the minus trace condition tests odd $m<n$, hence excludes primitive components at even $m+1$. In the [other analytic convention](https://arxiv.org/pdf/2409.01350#page=3) the minus series interpolates odd $n$. At order $3^n$ the conductor is $3^{n+1}$, so the factor $3^{n+1}/\tau(\chi^{-1})$ equals $\tau(\chi)$ for these even characters. The denominator consists of the opposite-parity cyclotomic factors below $n$. The period of one real component versus the total affects only a factor dividing two and generator inversion preserves the order modulo 3.

For these applications assume full 3-adic image, as in the [prime-triple argument](../fixedrank/README.md#an-infinite-rank-two-family). In particular the residual surjectivity in the [notation of Kim–Kurihara](https://kurihara.math.keio.ac.jp/RefinedConjectures%28KimKuirhara%29.pdf#page=4) holds. We do not infer full image from residual surjectivity at 3.

* **Ordinary finite layers.** [Kim–Kurihara, Theorem 1.14(ss)](https://kurihara.math.keio.ac.jp/RefinedConjectures%28KimKuirhara%29.pdf#page=9) gives inclusion of the Mazur–Tate element in the zeroth Fitting ideal of the ordinary dual. No prime-to-3 Tamagawa assumption enters this weak inclusion. Their row on p. 5 uses the real part and one representative per pair, differing from the [paired row](../../cyclotomic/vela/README.md#which-series) by a 3-unit. The finite-layer Kummer sequences identify the 3-torsion of the ordinary group for $A$ with the ordinary group for $V$ by global torsion vanishing. Reducing the dual modulo 3 gives its dual. Base change of Fitting ideals to $\mathbf F_3[T]/T^N$ gives $(T^{d_n})$, by multiplying the ideals of the cyclic blocks. The row has truncated order $\min(N,b+\lambda_s^*)$, where $\lambda_s^*$ denotes the first unit index or infinity, by [signed reconstruction](../../cyclotomic/quotientformal/README.md). Taking arbitrarily large levels of either parity gives $\lambda_s^*\ge H_S$ from C14.51. The strengthened comparison even gives $\lambda_s^*\ge\kappa_s$.
* **Signed groups.** For the corresponding $X_s=S_s^\vee$, [Kim–Kurihara, Theorems 3.4, 3.6(2) and 3.8](https://kurihara.math.keio.ac.jp/RefinedConjectures%28KimKuirhara%29.pdf#page=17) give torsion over $\Lambda=\mathbf Z_3[[T]]$, the **integral** inclusion $(L^s)\subseteq\operatorname{char}_\Lambda(X_s)$, and no nonzero finite submodule of $X_s$. For another check of integrality, the determinant-one unipotent with upper entry 1 in the full image lifts to an element fixing the cyclotomic tower and having free rank-one coinvariants. This is condition (im) of [Burungale–Skinner–Tian–Wan, Theorem 9.21](https://arxiv.org/pdf/2409.01350#page=84), used in [Theorem 10.4](https://arxiv.org/pdf/2409.01350#page=87). For Kim's finite-submodule theorem both signs meet the hypotheses since the rational base is unramified and 3 splits completely there, as in [Kitajima–Otsuki, Theorem 1.1](https://arxiv.org/pdf/1607.03612#page=2).

By [He–Yan, Corollary 3.12](https://arxiv.org/pdf/2612.21606#page=40), the analytic series have $\mu=0$. A characteristic generator **divides** the analytic series and so has no factor 3. The structure theorem then gives a finitely generated $\mathbf Z_3$-module of rank at most $\lambda^s$. Its torsion subgroup is finite and $\Lambda$-stable, hence zero. Thus $\kappa_s=\dim X_s/3X_s\le\lambda^s$. Divisibility after inverting 3 would not alone exclude a hidden power of 3. Conversely the ordinary argument suffices with the weak Fitting inclusion, though these two external results share proof inputs.

## Prime triples and prior work

For the [prime triples](../fixedrank/README.md#an-infinite-rank-two-family) the discriminant is $2^{14}q_0^3 r^2\ell^3p$, writing $q_0$ for the prime called $q$ in the family. At $q_0>5$, the linear coefficient has valuation one, the quadratic coefficient valuation one, and the discriminant valuation three, giving type III. At $p,r$ the types are $I_1,I_2$. At 2 substitute $x=4X$, $y=8Y+4X$. Then $a_1=1$, $a_2=(-45q_0-1)/4$ is integral since $q_0\equiv7\bmod8$, $a_4=2q_0r$ and $v_2(\Delta)=2$, again type $I_2$. Only the split $I_3$ at $\ell$ contributes. As $d_0\ge2$, this proves the displayed improvement by one. On rank-two curves with two contributing primes this argument permits zero excess, consistent with the [19692 benchmark](../fixedrank/README.md#finite-witness).

[Kim, Corollary 2.15 and Lemma 2.16](https://homepages.ecs.vuw.ac.nz/~bdkim/Lambda.pdf#page=6) already use the number of places in a comparison with local conditions omitted. Here the two choices of local conditions are on the same residual representation of a single curve. The unramified torsor identification and signed local modules use the cited results, while the finite truncation and excess arguments give the above comparisons without producing a second curve. See the [prior-work review](../../manuscript/prior-work.md) for other precedents. This mathematical audit does not settle priority, the rank-specialization proof or equality of analytic and algebraic degrees.

## Replay

Run `sh research/signed/boundsreview/check.sh /path/to/gp` from the repository root with Python 3.10+ and PARI/GP 2.19.1. The [script](verify.py) checks the six upper triangular Frobenius choices in the displayed basis over $\mathbf F_3$, including the unipotent transition. It models a cohomology class by a Frobenius value in the coinvariants and a tame inertia value in the $d$-eigenspace. Choose Frobenius fixing a cube root of the uniformizer so the Kummer representatives have both entries in $C$. It also checks truncation on all partitions through size 27, the block inequalities for levels 0–20 and splitting counts up to $3^{19}$, and all five local reductions for each of the eleven saved triples. The [transcript](replay.txt) gives resulting lower bounds only. These finite checks illustrate the research arguments, which are outside Lean.
