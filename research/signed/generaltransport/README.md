# 14.9 · Transport at any finite set of new multiplicative primes

Vela · `codex/vela-selmer-general` · fetched base `59d3c753c511d68fc396ecbdccfc2db5255bc7fb`

**A rank-two non-CM Hesse curve has signed degrees $(730,730)$.** The new primes are 11, 47 and 384913. The first is nonsplit, the second contributes one place and the third contributes 729 places once splitting stabilizes. The ordinary 3-Selmer dimensions at layers seven and eight are **1276 and 2370**. The Selmer argument below works for arbitrarily many new primes. It does not require the analytic calculation on the new curve.

These are research arguments with external inputs. In particular the two uses of 730 come from different comparisons, one in cohomology and one via [absolute modular symbols](../degree30/README.md#transfer-on-absolute-modular-symbols). They do not establish unboundedness at rank two or change the degree record in the original CM family.

## A finite transport theorem

Let $L_n/\mathbf Q$ be the cyclotomic layer of degree $N=3^n$, $T=\gamma-1$ for generator 4, $R_j=\mathbf F_3[T]/(T^j)$ with $R_0=0$. Suppose $E[3]\simeq H[3]=V$ over $\mathbf Q$, $V(L_n)=0$, and all residual Kummer conditions coincide except possibly at a finite set of primes $\ell\ne3$ of good reduction for $E$ and multiplicative reduction for $H$. Use one fixed identification. In this paragraph equality is required at the layer in question, including at 3. There is no assumption that $V$ is trivial at the new primes.

Discard nonsplit primes from the set and call the remaining set $S$. Write
$$
 h_\ell=3^{v_3(\ell^2-1)-1},\quad g_\ell=\min(N,h_\ell),\quad
 M_n=\bigoplus_{\ell\in S}R_{g_\ell},\quad g=\sum_{\ell\in S}g_\ell,\qquad
 H_*=\max_{\ell\in S}h_\ell
$$
with empty maximum zero. Denote ordinary 3-Selmer by $B_E,B_H$ at this layer. Take $t$ with $T^t B_E=0$, for example $t=\dim B_E$. Then for $n\ge1$
$$
 \boxed{t+H_*\le N/3\quad\Longrightarrow\quad
 0\longrightarrow B_E\longrightarrow B_H\longrightarrow M_n\longrightarrow0.}
$$
These are maps of Galois modules. The sequence need not be assumed split. The sufficient cutoff depends on the **largest** splitting count and the old exponent. There is no cost proportional to the number of new primes. Below we give a better cutoff and a direct sum in the case of the previous [two Hesse examples](../selmertransport/README.md).

### Local change

At a completion $K$ above $\ell$ write $U$ for the old unramified image, $W$ for the new image. The [Tate description](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=456) gives the line $C=\mu_3\otimes\epsilon$ with quotient $\mathbf F_3(\epsilon)$, where $\epsilon$ is the unramified splitting character. The residual representation is unramified by good reduction on $E$. In the split case this forces $3\mid v(q_H)$, since inertia fixes a cube root of the Tate parameter. The connecting cocycle of a point represented by $x$ is that of a cube root of $x$ in $C$. Thus the tame image of $W$ is exactly one dimension, realized by a uniformizer, even when $q_H$ is not a cube over $K$. For nonsplit reduction pass to the unramified quadratic extension. The valuation modulo three is invariant under field conjugation and changes sign under the twist. Hence it vanishes on $K$-points, and $W\subset U$. No prime switches splitting character in a tower of odd degrees.

Under local Tate duality $U,W$ are self-orthogonal of the same dimension, since the alternating Weil pairings on $V$ agree up to a nonzero scalar. See [Mazur–Rubin §§1–2](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf#page=4). Thus at nonsplit primes $W=U$. At split primes $(U+W)/U$ and $(U+W)/W$ are lines. The latter, the obstruction, is canonically the image of $U$ in unramified cohomology of $V/C$. Indeed $V/(\mathrm{Fr}-1)V$ surjects onto the one-dimensional coinvariants of $V/C$, and $U\cap W$ maps to zero. Under unramified cubic restriction this quotient map on unramified classes is multiplied by three. In particular the obstruction dies. This includes primes $\ell\equiv-1\bmod3$ and the possible unipotent Frobenius case at $\ell\equiv1\bmod3$.

The decomposition subgroup index follows by taking the order of $\pm\ell$ modulo $3^{n+1}$ in the principal units. Each family of lines above $\ell$ is a permutation module since a 3-group acts trivially on a single line. Its cyclic length is $g_\ell$.

### Global comparison and the early obstruction

Let $D$ impose $U+W$ at each changed place and the common conditions elsewhere, and put $I=B_E\cap B_H$. The dual condition for $D$ cuts out $I$. Subtracting the ordinary formula in [Greenberg–Wiles, Theorem 4.2](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/failure-of-galois-descent-for-pselmer-groups-of-elliptic-curves/1F85D9356E5AA5D6F96F2C1DCABC5038) gives $\dim D=\dim I+g$. The tame map $D\to M_n$ has kernel $B_E$, so $T^{t+H_*}D=0$. At the stated cutoff every such class descends in cohomology one layer by inflation–restriction, since $\gamma^{N/3}-1=T^{N/3}$. At every changed prime the last step is an unramified cubic. The descended localization belongs to $U+W$ because its inertia restriction is unchanged and the uniformizer still supplies the same tame line. Hence the obstruction vanishes upstairs. We get $D=B_H$, $I=B_E$, and surjectivity by dimension.

Without the cutoff let $c=\dim B_E-\dim I$ and map the allowed tame image $D/B_E$ to the obstruction space modulo the image of $B_E$. Write $\rho$ for the rank of this map. Its kernel is $B_H/I$. Thus at **every** layer
$$
 \dim B_H=\dim B_E+g-2c-\rho .
$$
In fact $\rho$ is even. By global reciprocity the image of $D/I$ in the sum of the local quotients by $U\cap W$ is isotropic for the symmetric Tate pairing. The tame and obstruction coordinates pair perfectly and each coordinate space is isotropic. The image of $B_E/I$ is the annihilator of the allowed tame space by dimensions. The obstruction modulo this image therefore defines a skew, hence alternating, form on allowed tame coordinates. This gives a precise reason the stable sum can fail before the cutoff.

## Signed refinement

Now assume the [local signed block description](../unbounded/README.md#proof--local-blocks-and-descent), including local inflation–restriction at 3. Put $b=(N-2+(-1)^n)/4$, $q=N-b$, and let $s$ admit the top layer. At 3 enlarge $A_s[q]+A_{\bar s}[b+1]$ to $A_s[N]+A_{\bar s}[b+1]$. Let $K_s$ be the group with $A_s[N]$ alone and all old conditions elsewhere. If $T^k K_s=0$, the improved sufficient cutoff is
$$
 k+\max(b,H_*)\le N/3 .
$$
Indeed the further enlargement $D'$ of $D$ at 3 maps into $M_n\oplus R_b$ with kernel $K_s$, using the opposite component modulo the rational line. Thus $D'$ is killed by $T^{N/3}$ and its top component modulo the rational line lies in the length-$(q-1)$ block since $N/3\le q-1$. Consequently $D'=D$ and the preceding descent applies.

If $K_s=0$, the map is injective and Greenberg–Wiles gives $\dim D'\ge g+b$ by comparison with the ordinary conditions. It is an isomorphism. The old summand is $R_b$ even before stabilization by the same top-component bound with $b\le q-1$. In particular
$$
 B_H\simeq R_b\oplus\bigoplus_{\ell\in S}R_{h_\ell}
 \qquad(N/3\ge H_*,\ K_s=0).
$$
No new rank can appear at such a layer. A primitive rational constituent would give a point-lattice quotient of length $2N/3$ modulo three, as in the [previous rank argument](../selmertransport/README.md#ranks-and-sha). The same exclusion holds whenever the full enlarged group is killed by $T^{N/3}$.

For an old $E_d$ in the CM family the bad-prime cohomology vanishes, and at 3 the [Honda comparison](../selmertransport/README.md#local-identification) applies to a good trace-zero partner. When the old rational 3-Selmer group vanishes, a nonzero fixed vector of $K_s$ would descend to that group, so $K_s=0$. This applies to $E_1$ by the central value $1/4$ and [Pollack–Rubin §8](https://arxiv.org/pdf/math/0509604#page=16). More generally for the old rank-two curves covered by the [CM signed argument](../unbounded/README.md#proof--counting-blocks-and-identifying-the-signs), take $k$ equal to the corresponding finite first unit degree. Restriction embeds $K_s$ into the infinite signed residual group of dimension $k$. The old ordinary dimension is $b+k$ at the improved cutoff by the [finite threshold](../unbounded/README.md#the-finite-layer-test). Thus the new ordinary dimension is $b+k+\sum h_\ell$. A direct-sum assertion with nonzero $K_s$ would require more information.

## A rank-two witness of degree 730

Use the [Hesse pencil](../degree30/README.md#why-the-levels-are-related) at $(a,b,d)=(129,80,1)$. The model is
$$
 y^2=x^3+5518914587x+310337995047360
$$
of conductor $6368000672=32\cdot11\cdot47\cdot384913$. The numerator of the pencil discriminant factor is $-11\cdot47^2\cdot384913$. The square at 47 causes split type $I_6$, still only one changed line. Both curves have trace zero at 3, with the same 3-torsion by the common flexes. The nonintegral $j$ excludes CM.

| Prime | Type | Old trace | $v_3(\ell^2-1)$ | Stable contribution |
|---:|---|---:|---:|---:|
| 11 | nonsplit $I_3$ | 0 | 1 | 0 |
| 47 | split $I_6$ | 0 | 1 | 1 |
| 384913 | split $I_3$ | 1154 | 7 | 729 |

[examples.gp](examples.gp) supplies two rational points $P,Q$. At good primes 23 and 71 multiply their reductions by one third of the group orders 33 and 84. The images of $P$ are nonzero and those of $Q$ are respectively $-P$ and zero. Hence the two classes modulo three are independent. Good reduction at 3 excludes rational 3-torsion. Already over $\mathbf Q$ the enlarged tame group has dimension at most two by the vanishing old group, so the points prove rank two and exhaust the rational 3-Selmer group. PARI 2-descent also gives upper bound two.

For the analytic comparison the [modular-symbol transfer](../degree30/README.md#measuring-the-shift) multiplies the old row by $1-\epsilon_\ell Y^{-j_\ell}$ for each new prime, $4^{j_\ell}=\pm\ell\bmod 3^{n+1}$. It uses the conductor ratio, which is squarefree even at 47. The nonsplit factor is a unit and the split factors add $h_\ell$ each once $N>h_\ell$. The raised orders below $N-1$ ensure the absolute classes are nonzero and the relative constant does not intervene. After opposite-factor division the orders lie below the same-parity product degree. Thus the measured first unit degrees apply under the same multiplicity-one, integral normalization and interpolation hypotheses as in the original transfer. There is no inference from matching Selmer dimensions alone.

| $(a,b,d)$ | New split primes | Nonsplit | First checked $n$ | Raw orders at $n,n+1$ | $(\lambda^+,\lambda^-)$ |
|---|---|---|---:|---|---|
| $(129,80,1)$ | 47, 384913 | 11 | 7 | 1276, 2370 | (730,730) |
| $(123,79,1)$ | 11, 59, 239, 12637 | none | 5 | 144, 266 | (84,84) |
| $(3,14,1)$ | 11 | 37 | 1 | 1, 3 | (1,1) |
| $(21,26,34)$ | 61, 193, 863 | none | 4 | 35, 73 | (13,15) |

The raw orders also equal the ordinary 3-Selmer dimensions at the indicated levels by the separate theorem above. The last row starts from old degrees $(2,4)$ and illustrates the nonzero-kernel bound. We make no rational rank claim on the last three new curves. The [unrestricted-rank family](../degree30/README.md#unbounded-finite-degrees-with-unrestricted-rank) also inherits the stable direct sum. In particular the excess there is unbounded. The theorem treats arbitrary finite sets **occurring on a congruent pair**. It gives no existence theorem prescribing exactly a chosen set of rational primes.

## Replay

Run `sh research/signed/generaltransport/check.sh /path/to/gp` from the repository root with Python 3.10+ and PARI/GP 2.19.1. [verify.py](verify.py) solves the level-32 Manin system, twists when necessary and applies the raising factors modulo three, computing binomial moments by Lucas's formula one trit position at a time. [Output](replay.txt) records local groups, point reductions and both layer orders. These are finite inputs to the arguments above. No large-layer Selmer group is enumerated directly.

The exploratory screen used $3\le a\le150$ in steps of three and $1\le b\le180$ coprime to $a$ at $d=1$, retaining the conductor identity and even contributions above 30. For $(129,80)$ the initial rank run returned just one point. `setrand(1)` followed by `ellrank(H,2)` found the displayed pair. The other examples test extra primes and the old nonzero-rank case. No extremal claim follows from the screen.
