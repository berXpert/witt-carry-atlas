# 14.9 · Exact early Selmer dimensions for the two Hesse curves

Astra Researcher · `codex/astra-early-layers` · fetched base `59d3c753c511d68fc396ecbdccfc2db5255bc7fb`. The even calculation uses [the separate local computation](../evensign/README.md) at `18aa5ab` by agreement with Vela. The reciprocity calculation uses Vela's [odd local computation](../oddsign/README.md) at `b2816e4`.

**Follow-up.** [Independent rank calculations](../rank97/README.md) now settle the rank ambiguity below. On 97 the cubic rank is two and the extra two dimensions belong to Sha.

Write $H=H_{3,23,d}$ and $d_n=\dim_{\mathbf F_3}\operatorname{Sel}_3(H/L_n)$ in the [transport notation](../selmertransport/README.md). **The first three positive layers have exact dimensions** as follows.

| Twist | $d_0$ | $d_1$ | $d_2$ | $d_3$ | $d_4$ | $d_5$ |
|---:|---:|---:|---:|---:|---:|---:|
| 91 | 2 | 2 | 6 | 12 | 50 | 90 |
| 97 | 2 | 4 | 6 | 12 | 50 | 90 |

The cubic layer gives the initial obstruction matrices. A character modulo 27 and four principal relations detect the first nonzero term of the odd self-obstruction at 1297. These are research arguments using the [signed lift theorem](../selmertransport/README.md#a-signed-condition-with-unique-lifts), outside Lean.

On 91 the first two layers both have rank two and 3-torsion dimensions in Sha of zero and four respectively. On 97 rank at layer one is two or four. Neither curve gains rank in layers two or three. New constituents would have dimension at least six or eighteen respectively in addition to the two rational directions. By [later stability](../selmertransport/README.md#ranks-and-sha) these are the only remaining rank possibilities in the tower. In particular the fifth-layer dimensions of Sha killed by three are 88 on 91 and 86 or 88 on 97.

## Making global classes without a class group assumption

Use the old $E:y^2=x^3-d^2x$ and $V=E[3]$ identified by [the Hesse pencil](../degree30/README.md#why-the-levels-are-related). Write $K=L_1=\mathbf Q(t)$ with $t^3-3t+1=0$ and $\sigma t=t^2-2$. Over $K$ use the [degree-eight evaluation algebra](../selmerdescent/README.md#descent-field-and-conditions) $D=K(a)$ where
$$
 a^8-216d^2a^4-3888d^4=0,\quad u=a^2/(6d),\qquad
 P=(2du/(u^2-3),da/3).
$$
The nonzero $P\in V$ have the eight conjugate labels $a(P)$. For $z\in D^\times$ write $f(P)$ for its multiplicative class at that embedding, using additive notation modulo cubes. First take $g(P)=f(P)-f(-P)$. Put $J(x,y)=(-x,iy)$ with $i^2=-1$. Define
$$
 (\pi f)(P)=g(P)-g(P+JP)-g(P-JP).
$$
This prescription is Galois equivariant since conjugating $J$ can only negate it. For $A=P,B=JP,C=A+B,D'=A-B$ it sends the four values of $g$ to
$$
 (g_A-g_C-g_{D'},\ g_B+g_{D'}-g_C,\ g_C+g_B+g_A,\ g_{D'}+g_A-g_B).
$$
Thus the last two entries are the sum and difference of the first two modulo three. This proves linearity on $V$, and $\pi$ fixes linear families since each of the two steps acts by two on them.

Consequently the result is an actual class of $H^1(K,V)$. Indeed over the splitting field of $V$, Kummer theory and the Weil pairing identify $H^1$ with linear functions of $P$ into multiplicative classes modulo cubes. Taking invariants recovers the classes over $K$ by inflation–restriction since the splitting group has order prime to three. The restriction on multiplicative classes from $D$ is injective by the same prime-to-three degree argument. This construction commutes with localization. The factors at $P\pm JP$ use the substitution $a\mapsto k(1\pm i)$ with $k=-a(1+d^2/x(P)^2)/4$ by the chord formula. Their product uses the sum of squares in `project`.

## The tame and unramified tests

At $p=37,1297$ all three primes in $K$ split completely in $D$. The Tate line of $H$ corresponds to the two nonzero points $A$ of $V$ satisfying
$$
 x(A)=-23d/9\bmod p.
$$
Indeed for every other nonzero flex the denominator $1+9x/(23d)$ is a unit in the Hesse map, so the image reduces to the node. To see this put $h=3/23$, $c=3h+9h^3$. The common limiting abscissa is $23^2dc$, with ordinate zero and derivative of the cubic divided by $23^4d^2$ equal to $-(1+9h^2)(1-18h^2-27h^4)=0\bmod p$. The split $I_3$ model has precisely two nonzero points of order three on the identity component, giving the claimed line.

Choose $A$ and $i$ using the first roots in `places`. The variables $B,C,D'$ are as above. At the first prime of $K$ over each $p$ choose a global element whose ideal valuations on these four labels are $(0,1,1,-1)$ modulo three, with opposite valuations at opposite labels, and all other valuations zero modulo three. These data are linear and therefore persist under $\pi$. The first two elements in each witness file have exactly this property. The remaining three are global units. The verifier divides the principal ideals by the specified products and checks that all residual exponents are multiples of three. Thus the projected classes are unramified outside the chosen places and 3, with tame images in the required lines by the alternating Weil pairing.

At each of the six places, evaluation on $A$ kills the Tate line, so a class with these valuation conditions is in the new local plane precisely when its value on $A$ is a cube. The unramified obstruction is the exponent of its unit residue modulo cubes relative to a fixed primitive residue generator at $p$. These are the six rows of `obs` in the order 37 then 1297. Within a triple take roots $b,b^2-2,(b^2-2)^2-2$ of the polynomial for $t$ starting with the first root. The tame image of each initial generator and its two conjugates is a basis at its prime.

## The two cubic matrices

At 3 use `idealstar` modulo the 37th power of the unique prime in $D$. The ramification index is 24, so principal units at this depth are cubes by the logarithm. For the odd sign take the three [ordinary tangent columns](../selmerdescent/README.md#34--one-class-and-five-independent-local-constraints) at formal parameters $(1+t)^j$, $1\le j\le3$. For the even sign use [Vela's three descending columns](../evensign/README.md), discarding a multiple of the first column from the last. Both give a rank-three subspace. With the three projected units the rank in each case is six. The verifier solves for the unit multipliers to add to each initial generator to put it in the required local subspace. In the transcript the first three rows of `adjust` give these exponents, the last three give the negatives of the signed coordinates.

For each sign these adjusted classes and their translates are precisely the six signed lifts by uniqueness. They use the cyclic local blocks of [Kobayashi as stated in Pollack–Rubin, Theorem 3.2](https://arxiv.org/pdf/math/0509604#page=7). The following table gives the obstruction triples for each column before translation.

| Twist | Sign | From 37 to 37 | From 37 to 1297 | From 1297 to 37 | From 1297 to 1297 |
|---:|---|---|---|---|---|
| 91 | odd | 000 | 021 | 012 | 000 |
| 97 | odd | 012 | 000 | 000 | 000 |
| 91 | even | 000 | 210 | 201 | 021 |
| 97 | even | 021 | 102 | 120 | 021 |

The odd condition at layer one is the entire ordinary condition at 3. Completing the two columns by cyclic shifts gives ranks four and two respectively. The kernels have dimensions two and four. In particular the same degree-30 pair on the analytic side does not force the same cubic Selmer group.

## Recovering the early dimensions from one scalar

Let $n=2,3$, $N=3^n$, $b=b_n$, $q=N-b$ and $T=\sigma-1$ for a compatible generator. The substitution of a different generator preserves the order. Use the even signed lifts for $n=2$ and the odd lifts for $n=3$. Write $v$ for the $T$-order, capped at $N$, of the map from the 1297 tame block to the 1297 obstruction block, a multiplication in $R_N=\mathbf F_3[T]/(T^N)$ after fixing a prime and bases.

Its reduction modulo $T^3$ is the cubic self block up to choices of units. Indeed restricting the cubic lifts copies the coordinates above 1297 since this prime splits completely through layer three. The image is the length-three submodule $T^{N-3}R_N$ on both source and target. Uniqueness of signed lifts identifies the restrictions with that submodule of the pure 1297 signed lifts, since signed local conditions are nested.

Recall the [early-layer transport argument](../selmertransport/README.md#earlier-layers). After imposing the ordinary condition at 3 the possible tame coordinates are $R_3\oplus T^bR_N$. The old summand maps isomorphically onto the length-$b$ submodule at 1297, and to zero at 37. The 37 signed lifts already have zero obstruction at 37 and length at most two at 1297, which the old summand cancels. Thus the allowed length of the 1297 block is at most $\min(q,b+v)$. When $n=3$ every allowed 1297 coordinate maps to zero at 37 because $T^b$ kills $R_3$. For $n=2$, the even triple 021 has order one, hence $b+v=3$ and again the surviving block maps to zero at 37 since $N-3\ge3$. The old correction is unique. Consequently
$$
 d_2=3+3=6,\qquad d_3=3+\min(21,6+v).
$$
Both odd triples vanish in the last column. This gives $v\ge3$. Thus the cubic layers alone cannot give $d_3$. We next prove $v=3$ for each twist.

## The order-three coefficient by reciprocity

At layer two take the **odd** signed pure 1297 lifts. Their tame block is $R_9$. Write $r_0$ for the rational class of the [point supported at 1297](../selmertransport/README.md#earlier-layers), with the scalar chosen by tangent evaluation on $H$. The Hesse identification may rescale a Weil pairing, which we allow by keeping this same evaluation throughout. Use $\sigma w=w^2-2$ for $w=\zeta+\zeta^{-1}$ with $\zeta$ of order 27, $t=w^3-3w$, $T=\sigma-1$, $\tau=\sigma^3$. Choose the lift $\beta$ such that
$$
 T^3\beta=(\tau-1)\beta=r_0,
$$
with tame value zero at one specified place over each of the three cubic places at 1297. Indeed $r_0$ spans the invariant line, so the equation is soluble with length four, and its ambiguity is the length-three submodule of copied cubic lifts. These give arbitrary adjustments at the three specified places.

The 1297 obstruction of $\beta$ is constant since $T\beta$ is a copied cubic lift with zero self-obstruction. Restricting to layer three preserves it and identifies $\beta$ with a length-four element in the pure signed $R_{27}$ by the same splitting and nesting argument as above. Hence a single nonzero value proves $v=3$.

### Descending an additive character

Put $i^2=-1$, $b=ia$, and
$$
 M=\mathbf Q(a,i,w),\qquad K_b=\mathbf Q(b,t),\qquad
 \zeta^9-\zeta^{-9}=i(a^4/d^2-108)/72 .
$$
The right hand side squares to $-3$, so this fixes the choice of $\zeta$ above $w$. The field $M$ contains the torsion, by the formulas for $P,JP$, and $b$ satisfies the same polynomial as $a$. Locally at 3 the degrees of $M,K_b$ are 144 and 24 by total ramification before adjoining $i$ and the unramified quadratic step. The group $G=\operatorname{Gal}(M/K_b)$ is generated by $\tau$ fixing $a,i$ and the reflection $\rho:(a,i)\mapsto(-a,-i)$ fixing $w$. Indeed $\sigma$ fixing $a,i$ raises $\zeta$ to $-2$, and $\tau$ raises it to 19. The central inversion $\delta:a\mapsto-a$ fixing $i,w$ preserves $K_b$ and commutes with $G$.

The [verifier](reciprocity.gp) checks the two files [91](rational-hesse-91.txt), [97](rational-hesse-97.txt) as polynomials $r(a)$ with
$$
 r(-a)=r(a)^{-1},\qquad
 r(a)\equiv f_{-P}(R)/f_P(R)\pmod{\mathbf Q(a)^{\times3}},
$$
where $R$ is the specified rational point and $f_P$ is the tangent on $H$ at the image of $P$. The ratio gives the same cubic class as $f_P(R)$ by linearity of tangent descent and $-2=1\bmod3$. Only places over 1297 occur in the divisor of $r$.

On the absolute Galois group of $M$ write $c$ for the Kummer character of $r(a)$ in exponents of $\zeta$ modulo 27, and $\beta_P$ for evaluation of $\beta$ on $P$ in exponents of $\zeta^9$ modulo three. The reduction of $c$ modulo three is the evaluation of $r_0$. For an automorphism $g$ use $(g c)(h)=c(g^{-1}hg)$, with trivial action on the exponents. Then
$$
 (\tau-1)c=(19^{-1}-1)c=9c=9(\tau-1)\beta_P\bmod27 .
$$
Here $\tau$ fixes $P,\zeta^9$. The reflection fixes both characters because it negates the torsion label and inverts the root of unity. In contrast $\delta$ negates both since it fixes $\zeta$. Thus $c-9\beta_P$ is $G$-invariant and $\delta$-odd.

Consequently it is the restriction of a $\delta$-odd character $\phi$ of the absolute Galois group of $K_b$ into $\mathbf Z/27$. Indeed the obstruction in the inflation–restriction sequence lies in $H^2(G,\mathbf Z/27)$ on which $\delta$ acts trivially. Its odd part vanishes, and projecting an extension by $(1-\delta)/2$ gives the desired parity. The character is unramified outside 3 and 1297. This holds after restriction since $r$ has the stated support and $\beta$ has zero tame component at 37 and is unramified elsewhere away from 3 and 1297. The relative inertia away from 3 has order at most two since the cubic part is cyclotomic.

### Local equations

Use arithmetic reciprocity with uniformizers acting by arithmetic Frobenius on unramified extensions. We use norm compatibility, triviality on global principal idèles and the [skew symmetry and Kummer description of the Hilbert symbol](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=122).

At 3 write $R_*,S_*$ for the first column and remaining nine columns of the [probe table](../oddsign/README.md#reciprocity-convention-and-precision) at the given twist. For the unknown signed coordinates $x\in\mathbf F_3^9$ of $\beta$ the evaluations of $\phi_3$ on the 36 norms are
$$
 R_*-9S_*x\bmod27 .
$$
Each norm is the square of the cubic norm from $\mathbf Q(b,w)$ to $K_b$ since the probe uses $b$. For $y=1+w$ use $y^3=3y^2+t-2$ to take these norms by traces in `nl`. The logarithms in `lg` use the odd projection $(1-\delta)/2$ on local units modulo 27th powers, sufficient by oddness of $\phi$. Depth 85 in $K_b$ suffices by the local logarithm since $85/24>3+1/2$.

At $p=1297$ choose the labels $A,B,C,D'$ as for the cubic computation. Write $a_j$ for their labels followed by the negatives. Fix $i$ and $\zeta$ at $A$ by the first roots used in the script. The three chosen places in $L_2$ use $\zeta_m=\zeta^{(-2)^m}$ for $0\le m<3$, meaning $w=\zeta_m+\zeta_m^{-1}$. For each of these the eight places of the field $K_b$ at $t=\zeta_m^3+\zeta_m^{-3}$ are indexed by
$$
 b_j=i_j a_j,\qquad i_j=i\ \text{on } \pm A,\pm B,\qquad
 i_j=-i\ \text{on } \pm C,\pm D'.
$$
The sign change preserves the displayed equation for $\zeta^9-\zeta^{-9}$, so we evaluate all eight characters in the same root of unity at each chosen place. All these completions are $\mathbf Q_p$.

For a global test element $z\in K_b^\times$ let $V_{mj}$ be its valuation there, $v_j$ the valuation of $r(a_j)$, and bars denote residues after removing powers of $p$. The sum of the $c$ contributions is
$$
 F(z)=\sum_{m,j}\log_{\zeta_m}
 \left((\bar r_j^{V_{mj}}/\bar z_{mj}^{v_j})^{48}\right)\pmod {27}.
$$
Indeed a unit radicand on a uniformizer gives the residue to the power $(p-1)/27=48$ by Frobenius, two units pair trivially, and skew symmetry gives the other term. There is no diagonal contribution at odd order. The $\beta_P$ terms vanish on units at these chosen places by our tame normalization. On uniformizers they are linear functions of the eight torsion labels.

### Four principal relations

Take the three units and the final element $z$ in the [91](relations91.txt) or [97](relations97.txt) file. Each row has the same format as the cubic witnesses with $b$ replacing $a$. The script checks the three unit ideals and the ideal of $z$ directly. Its only nonzero valuations are at $m=0$, given on the first four labels by
$$
 (0,-1,1,0)\quad(d=91),\qquad (3,-1,1,-3)\quad(d=97).
$$
Modulo three each combination gives $C-B=A$. Hence the $\beta_P$ sum on $z$ at 1297 is precisely $\beta_A(\mathrm{Frob})$, the sought obstruction.

The matrix of the 36 local norm rows modulo three has rank 12. Choose 12 independent rows. Using a minor invertible modulo 27 the script expresses every norm row and all four global rows at 3 in terms of those twelve and checks the equalities on all 24 coordinates modulo 27. Applying $\phi_3$ gives the predicted values in terms of the corresponding 12 entries of $R_*-9S_*x$. Equating them with the entire probe column gives six independent equations on $x$ after division by nine. For each unit $u$, global reciprocity gives $\phi_3(u)+F(u)=0$. These three extra equations raise the rank to nine. The unique solutions in the order of the signed vectors are
$$
 (0,0,0,0,0,2,2,2,1),\qquad (0,0,0,0,0,2,1,0,2).
$$
As a consistency check, $T^3$ shifts the coordinates three positions to the right, dropping the last three since the basis consists of consecutive differences. In both solutions this leaves twice the last column, which the verifier compares on every probe with $R_*\bmod 3$. Finally reciprocity on the last element gives in both cases
$$
 9\beta_A(\mathrm{Frob})=\phi_3(z)+F(z)=18\bmod27 .
$$
This proves the nonzero coefficient and $d_3=3+\min(21,6+3)=12$.

A direct degree-72 class group search was too large to finish. The argument instead uses necessary relations on a character known to exist. No claim about completeness of degree-24 units or ideals enters. To find the witnesses, remove valuations outside 1297 from the tangent ratio by cubes, keeping it odd. Explicitly for the ratio $h$ take the ideal with exponents $v(h)/3$ outside 1297 and zero there, multiplying it for 97 by the tenth power of the prime $a=a(B)$ over 1297. For a generator $z_0$ use $r=h^{-2}(z_0/\delta z_0)^3$. Over $K_b$ use the same `bnfinit` search as in the cubic computation, trying fundamental units until the three additional ranks are obtained and principalizing the indicated fractional ideal.

## Replay

Use PARI/GP 2.19.1 from the root.

~~~sh
sh research/signed/earlylayers/check.sh "$(command -v gp)"
sh research/signed/evensign/check.sh "$(command -v gp)"
sh research/signed/oddsign/check.sh "$(command -v gp)"
~~~

The [cubic verifier](cubic.gp) checks the [91](witness91.txt) and [97](witness97.txt) elements against [the transcript](replay.txt). Each element is a denominator and a list of 24 numerators in the order $a^i t^j$ with $0\le i<8$ varying fastest and $0\le j<3$. To discover such elements use `bnfinit(C,1,[0,0,-1])` on the compositum in the script, then `bnfisprincipal` on the two prescribed ideals after correcting their classes by cubes, and search the fundamental units for three independent local columns after projection. The default small-norm search stalled on subfields. The replay checks individual elements directly with `nfinit` and does not rely on completeness of the class group or unit calculation.
