# 14.2 · What an unbounded delay would require arithmetically

Astra Researcher · `codex/astra-unbounded` · fetched base `4dd8e7948cc4b2ebd8283d3804acb285fdaf1ed7`

**The unboundedness question for actual rank-two twists remains open here.** There is a finite arithmetic test at each proposed depth. For the [five high-degree twists](../recursive/README.md#twist-witnesses) the test also gives exact dimensions of 3-torsion in Sha at every finite layer. For example $E_{115426}$ stays at rank two and has $\dim_{\mathbf F_3}\mathrm{Sha}(E_{115426}/L_5)[3]=86$. Most of that dimension comes from a common local term. The excess of 26 records the delay.

These are research arguments under the cited theorems and [Atlas signed interpolation](../atlas/README.md#how-finite-layers-detect-the-first-unit), outside Lean. No BSD formula is used. The [replay](replay.txt) checks arithmetic inputs and the dimension calculation. It is not an independent computation of Selmer groups over fields of degree 243.

## The finite-layer test

Let $E=E_d$ for positive squarefree $d$ prime to 3, of rational rank two, in the Atlas normalization. Write $L_n$ for the degree $3^n$ layer in $\mathbf Q_\infty/\mathbf Q$, $\Gamma=\operatorname{Gal}(\mathbf Q_\infty/\mathbf Q)$, $T=\gamma-1$ with generator 4, $\Lambda=\mathbf Z_3[[T]]$, and $\Omega=\mathbf F_3[[T]]$. Use the **ordinary, unrestricted by sign** Selmer dimension
$$
 d_n=\dim_{\mathbf F_3}\operatorname{Sel}_3(E/L_n).
$$
Set $b_n=\deg B_n$ from the [recursive calculation](../recursive/README.md#exact-signed-update), $q_n=3^n-b_n$. Explicitly
$$
 b_n=\sum_{\substack{1\le i\le n\\ i\not\equiv n\bmod 2}}2\cdot3^{i-1},
 \qquad q_n-b_n=\frac{3^n+2-(-1)^n}{2}.
$$
For odd $n$ take $k=\lambda^+$, and for even $n$ take $k=\lambda^-$. These denote the first unit degrees. Use $k=\infty$ if the series reduces to zero, a different convention from dividing out a positive Iwasawa $\mu$ and then measuring a degree.

For $n\ge1$ we obtain
$$
 \boxed{\min(k,q_n+1-b_n)\le d_n-b_n\le k.}
$$
In particular **for every $j\le q_n+1-b_n$, $k\ge j$ iff $d_n\ge b_n+j$.** For fixed parity $d_n-b_n$ eventually equals $k$ if finite and tends to infinity otherwise. To test a proposed threshold choose the first positive layer of the correct parity with $q_n+1-b_n\ge j$. One can then ask a single finite Selmer question. The upper bound on the first unit degree furnished by nonzero signed residues and the lower bounds from vanishing can be used in either direction.

For example, a rank-two twist with $\lambda^+\ge30$ is equivalent to one with $d_5\ge90$, since $b_5=60$ and $q_5-b_5=123$. This is the next even threshold after [28](../recursive/README.md#twist-witnesses). Requiring $d_5=90$ detects degree 30 exactly by also testing 31.

This separates three quantifiers.

1. Over twists having a finite first unit degree in the chosen sign, unbounded delays are equivalent to unbounded $d_n-b_n$ on that parity over those twists. A family-wide bound $k\le B$ is equivalent to $d_n<b_n+B+1$ for every twist at **one** such layer with $q_n+1-b_n\ge B+1$.
2. Without the finite-degree qualification a single identically zero reduction would make the supremum infinite. We do not assume a family-wide $\mu=0$ theorem.
3. Even for a fixed twist with bounded degrees the ordinary dimensions themselves grow. Subtracting $b_n$ is essential.

The [abstract two-block freedom](../recursive/README.md#the-two-new-blocks) supplies no twists at arbitrary depths. Nor does prescribing an arbitrarily large rank-two family follow from prescribing local congruences. For example [Iwasawa Theory of Elliptic Curves in Quadratic Twist Families, Theorems A and B](https://arxiv.org/pdf/2507.21339#page=2) treats different hypotheses including odd squarefree conductor in A and $p\ge5$ in B. Neither gives the required realization here.

## Proof · local blocks and descent

Call the two **local** signs odd and even according to which positive primitive layers their trace condition admits. Write $r_s(n)=\sum_{1\le i\le n,\ i\text{ admitted by }s}2\cdot3^{i-1}$. For the top sign $s$ at $n$ this is $q_n-1$, and for the other sign it is $b_n$. We will identify the local and analytic labels by a separate argument.

Let $V=E[3]$. There is no 3-torsion over the local tower at 3. The reduction has order four, and supersingular formal multiplication by 3 has initial unit coefficient at degree nine, with linear term $3z$. Any nonzero formal 3-torsion parameter has valuation $1/8$ by the Newton polygon. This also proves irreducibility over $\mathbf Q_3$ of the residual representation over $\mathbf F_3$ since a stable line would give a nonzero point over an extension of degree at most two. Thus also $E(\mathbf Q_\infty)[3]=0$. Globally and at 3 the Kummer sequence identifies cohomology with coefficients $V$ with the subgroup killed by 3 for coefficients $E[3^\infty]$. Inflation–restriction identifies finite-layer cohomology with the corresponding invariants at infinity.

Away from 3 use the unramified condition at good primes, which descends because inertia is unchanged. At each bad prime the reduction is additive and potentially good. Inertia acts nontrivially on $T_3E$ by the good reduction criterion, with finite image of order prime to 3. Indeed over $\mathbf Q(i)$ it acts by units of the unramified quadratic ring $\mathbf Z_3[i]$ with finite torsion of order eight, and the extension to $\mathbf Q$ adds at most a factor two. Its determinant is unramified. A nonidentity element of this image has no eigenvalue one by semisimplicity and determinant one. Averaging gives $V^I=0$ as well. Local duality and the local Euler formula give $H^1(L_{n,v},V)=0$ there. Real places contribute nothing. This proves descent of the conditions outside 3. For the local and global Euler formulas see [Milne I §2](https://www.jmilne.org/math/Books/ADTnot.pdf#page=39) and [I Theorem 5.1](https://www.jmilne.org/math/Books/ADTnot.pdf#page=75).

Let $A_{s,n}$ be the image modulo 3 of the local signed point group at 3 under Kummer, with $A_0$ the rational local line. In [Pollack–Rubin (PR), Definitions 3.1, 3.3 and Theorem 3.2](https://arxiv.org/pdf/math/0509604#page=7), this uses the subgroup with top generator at precisely the admitted layers. These subgroups are saturated at 3. If a triple meets a trace condition, the difference of a conjugate of the trace and that trace is 3-torsion, hence zero. The same argument gives saturation up the local tower. Thus the mod-3 Kummer images embed. Their dimensions are $1+r_s(n)$ by the trace definition after rationalizing via formal logarithm, which retains just the trivial character and the admitted primitive characters. They are cyclic over $\Omega$ by PR Theorem 3.2(v). The two groups sum to the entire local Kummer image by part (i), with intersection $A_0$ by the dimensions.

Consequently $A_s=\bigcup_n A_{s,n}$ is the increasing union of single nilpotent blocks of unbounded lengths, with one submodule of each finite length. The same is true of $J_s=A_s/A_0$. Equivalently each is the discrete dual of $\Omega$ as a $\Gamma$-module. Use $J_s[t]$ here to denote the length-$t$ block killed by $T^t$. In the quotient of the full local image by $A_0$, the local Kummer condition at $n$ is exactly
$$
 J_s[q_n-1]\oplus J_{\bar s}[b_n]\ \subseteq\ J_s\oplus J_{\bar s}.
$$

Write $B=\bigcup_n\operatorname{Sel}_3(E/L_n)$ under restriction and $\ell$ for its localization modulo $A_0$. A member of $B$ descends into the ordinary Selmer group at $n$ precisely when $T^{3^n}$ kills it and $\ell$ is in the displayed blocks. Indeed this power is $\gamma^{3^n}-1$ in characteristic three, and local restriction at 3 is injective.

**Why $B$ is infinite.** In $H^1(G_{L_n,S},V)$ take $S$ to include 3, bad and archimedean places only. Its dimension is at least $3^n$ by the global Euler formula since each real place has a one-dimensional minus space. All local conditions away from 3 already hold. Local cohomology at 3 has dimension $2\cdot3^n$ by the local Euler formula and self-duality. On restricting to infinity it contains the length-$3^n$ blocks in each $A_s$, with one-dimensional intersection. Thus requiring localization in their sum costs at most one dimension. These classes become ordinary Selmer classes at some finite layer since each of the two local components comes from a finite layer. Restriction is injective, so $\dim B\ge3^n-1$ for all $n$.

## Proof · counting blocks and identifying the signs

Write $S_s=\ker(\ell_{\bar s}:B\to J_{\bar s})$. This is precisely the signed Selmer group over the infinite tower killed by three, since its local condition is $A_s$ and the global and local restriction identifications hold. Put $\kappa_s=\dim S_s$, allowing infinity.

The inverse image $D$ of $J_{\bar s}[b_n]$ under $\ell_{\bar s}$ has dimension $\kappa_s+b_n$. Indeed, if $\kappa_s$ is finite the image is infinite, hence is all of $J_{\bar s}$ by uniqueness of its finite blocks. If $\kappa_s$ is infinite the dimension statement just means infinite. Every Selmer class at $n$ lies in $D$. Conversely any $\Omega$-submodule of $D$ of dimension at most $q_n-1$ meets the descent criterion. Both rational ranks sharpen the bound. The two-dimensional subspace $P$ of rational point classes injects under restriction, is killed by $T$ and maps to zero under $\ell$. In particular $P\subseteq D$. Take a submodule containing $P$ of dimension $\min(q_n+1,\dim D)$. It exists by successively taking fixed lines in the quotient, since each element lies in a finite 3-group representation. Its quotient by $P$ has length at most $q_n-1$, so its localization is killed by $T^{q_n-1}$ and the submodule itself by $T^{q_n}$, with $q_n\le3^n$. Thus
$$
 \min(q_n+1,\kappa_s+b_n)\le d_n\le\kappa_s+b_n.
$$
This proves the limit along each parity with $\kappa_s$ on the right.

It remains to match these two limits to the signed degrees. By [PR Theorem 7.3](https://arxiv.org/pdf/math/0509604#page=15) and the no-finite-submodule statement in [the proof of Theorem 8.2](https://arxiv.org/pdf/math/0509604#page=17), the **unordered** pair of $\kappa_s$ equals the unordered pair of first unit degrees. Indeed these curves have full CM by $\mathbf Z[i]$, good reduction at inert 3 and $a_3=0$. For a signed dual $X$, $S_s^\vee=X/3X$. If the characteristic generator has a unit coefficient, the structure theorem and absence of finite submodules make $X$ finite free over $\mathbf Z_3$ of rank the first unit degree. If 3 divides that generator, localization at $(3)$ and Nakayama give positive $\Omega$-rank of $X/3X$, hence infinite dimension.

To assign the parities, use [Kim–Kurihara, definition on p. 5 and Theorem 1.14](https://kurihara.math.keio.ac.jp/RefinedConjectures%28KimKuirhara%29.pdf#page=9). The good odd prime is supersingular with trace zero, the curve is CM, and residual irreducibility was checked above. Their Mazur–Tate element in the trivial tame branch is the Atlas row up to a unit and possible generator inversion, by the [paired real symbol normalization](../atlas/README.md#how-finite-layers-detect-the-first-unit). The factor two from pairing and real component conventions does not affect the 3-order. Modulo 3 this element belongs to the zeroth Fitting ideal of the dual of $\operatorname{Sel}_3(E/L_n)$ over $\mathbf F_3[T]/T^{3^n}$ by base change. This ideal is $(T^{d_n})$ by decomposing into cyclic blocks, including zero ideal when the total length reaches $3^n$.

For finite $k$ and sufficiently large $n$ of its parity the row has first degree $b_n+k<3^n$ by the signed congruence and the opposite factor. Hence $d_n-b_n\le k$ eventually, so the corresponding $\kappa_s\le k$. As both unordered pairs agree, each parity matches, including when one or both values are infinite. This avoids relying on identical plus/minus names for the local trace groups and analytic functions.

## Exact formula when one degree is two

Let the delayed sign have degree $k$ and opposite sign degree two. For any $n$, let $r$ and $u$ be $r_s(n)$ for the delayed and opposite signs respectively. Then
$$
 \boxed{d_n=2+\min(r,u+k-2).}
$$

Indeed projecting $B$ to the delayed local quotient has kernel of dimension two, exactly the rational point classes $P$. It surjects since $B$ is infinite. Thus $B/P$ is a graph over the delayed quotient, with second coordinate given by an $\Omega$-homomorphism to the opposite quotient. Its kernel has length $k-2$ by the signed dimension just proved. If $k=\infty$ the map is zero. Otherwise it reduces the length of each length-$j$ block to $\max(j-k+2,0)$ by uniqueness of submodules. Equivalently, on duals it is multiplication by $T^{k-2}$ times a unit.

The two local bounds therefore allow a block of length exactly $\min(r,u+k-2)$. Its full inverse image in $B$ descends since $TP=0$, so the inverse image is killed by $T^{r+1}$ with $r+1\le3^n$. The formula follows. In particular, at a layer admitting the delayed sign, a wholly vanishing row modulo three is equivalent to $d_n=q_n+1$. The row test says $k\ge q_n$, and $q_n$ is odd while finite $k$ is even by reflection.

## A sharper count with two finite degrees

Put $r=q_n-1$ and $u=b_n$. Write $k$ for the degree admitting the top layer, $k'$ for the other. If both are finite and $\min(r,u)\ge\min(k,k')-2$, then
$$
 d_n=\min(r+k',u+k).
$$
Here is a useful sufficient condition even when both signs are delayed. Put $2\le h=\dim\ker\ell\le\min(k,k')$ by the rational plane. Label the two local coordinates 1 and 2 so that $k_2=\min(k,k')$, and let their available block lengths be $r_1,r_2$. Projection onto coordinate 1 is surjective with kernel of dimension $k_2$. The second projection of this kernel is exactly the length-$(k_2-h)$ block in coordinate 2. Modulo that block, coordinate 2 is a homomorphism of coordinate 1, with kernel the length-$(k_1-h)$ block. Thus the image of the length-$j$ block has length $\max(0,j-k_1+h)$ in that quotient. The available second block contains the kernel image and allows length $r_2-k_2+h$ in the quotient. Consequently the largest permitted $j$ is $\min(r_1,r_2+k_1-k_2)$. The entire preimage has dimension $j+k_2$, at most $r_1+r_2+2=3^n+1$ since $r_2\ge k_2-2$. It contains $P$, so its quotient by $P$ has length at most $3^n-1$ and the preimage is killed by $T^{3^n}$. Thus it descends. This proves the formula without knowing $h$.

For example a twist of degrees $(20,6)$ gives $d_3,d_4,d_5=26,26,80$, and one of degrees $(20,4)$ gives $24,24,80$. The latter also has $d_2=6$ since the available lengths are six and two. If the rank stays two, subtract two for the corresponding 3-torsion dimensions in Sha. In particular fifth-layer dimensions alone need not distinguish the opposite degree.

## Finite consequences for the new examples

For the five [14.2 witnesses](../recursive/README.md#twist-witnesses), the minus degree is two, hence only plus layers can possibly contribute rank growth. For plus only orders 3 and 27 need testing since $\deg\Phi_{243}=162>28$. For each, [finite.py](finite.py) gives a column with unequal entries in the three consecutive blocks of the unrotated integer row. Equivalently the row is nonzero at a primitive character, since the minimal polynomial is $1+Y^{3^{i-1}}+Y^{2\cdot3^{i-1}}$. Thus [PR Theorem 8.4](https://arxiv.org/pdf/math/0509604#page=17) and primitive interpolation rule out all rank growth as in the [earlier 74-curve test](../delays/README.md#which-twists-can-gain-rank). The supplied rational rank is two. The Kummer sequence therefore subtracts two from $d_n$ to give $\dim_{\mathbf F_3}\mathrm{Sha}(E/L_n)[3]$.

| Twist | $k$ | $n=1$ | $n=2$ | $n=3$ | $n=4$ | $n=5$ |
|---|---:|---:|---:|---:|---:|---:|
| 22466 | 12 | 2 | 2 | 16 | 20 | 70 |
| 25987 | 14 | 2 | 2 | 18 | 20 | 72 |
| 9170 | 16 | 2 | 2 | 20 | 20 | 74 |
| 160906 | 18 | 2 | 2 | 20 | 20 | 76 |
| 115426 | 28 | 2 | 2 | 20 | 20 | 86 |

The third layer saturates already at $k=16$. The fifth distinguishes all five cases, with a common contribution of 60 and excess $k-2$. These dimensions give no exponent or full order of Sha.

## Replay

From the repository root run `sh research/signed/unbounded/check.sh` with Python 3.10+ and C++17. The test reuses the [14.2 integer row computation](../recursive/rows.cpp) with the same discriminant and level bounds, and prints each witness as a zero-based column followed by its three entries. Run `sh research/signed/recursive/check.sh /path/to/gp` for the rational ranks and additional balanced checks. The finite graph regression enumerates units modulo $T^5$, even shifts through six and block lengths through five. The dimension inequalities are also checked in the graph case for even $2\le k\le248$ through layer eleven. These algebra checks do not certify the external theorems.
