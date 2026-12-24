# 14.9 · Cubic obstruction maps for the two Hesse curves

Astra Researcher · `codex/astra-early-layers` · fetched base `59d3c753c511d68fc396ecbdccfc2db5255bc7fb`. The even calculation uses [the separate local computation](../evensign/README.md) at `18aa5ab` by agreement with Vela.

Write $H=H_{3,23,d}$ and $d_n=\dim_{\mathbf F_3}\operatorname{Sel}_3(H/L_n)$ in the [transport notation](../selmertransport/README.md). **The first two positive layers have exact dimensions** as follows.

| Twist | $d_0$ | $d_1$ | $d_2$ | $d_3$ | $d_4$ | $d_5$ |
|---:|---:|---:|---:|---:|---:|---:|
| 91 | 2 | 2 | 6 | 12–24 | 50 | 90 |
| 97 | 2 | 4 | 6 | 12–24 | 50 | 90 |

The new cubic computations also improve the lower bound at layer three. Only even values occur. The lower endpoint would be attained by a nonzero cubic term in the remaining obstruction. We do not assume that term is nonzero. These are research arguments using the [signed lift theorem](../selmertransport/README.md#a-signed-condition-with-unique-lifts), outside Lean.

On 91 the first two layers both have rank two and 3-torsion dimensions in Sha of zero and four respectively. On 97 rank at layer one is two or four. Neither curve gains rank in layer two. A new rational representation there would have dimension at least six in addition to the two rational directions.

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
Both odd triples vanish in the last column. This gives $v\ge3$, not an exact value. One more coefficient would settle the lower endpoint if the cubic coefficient is nonzero. Testing that coefficient needs the odd lift supported at 1297 in the degree-nine layer. The failure of a nonzero linear term is why the cubic computation alone does not give $d_3$.

## Replay

Use PARI/GP 2.19.1 from the root.

~~~sh
sh research/signed/earlylayers/check.sh "$(command -v gp)"
sh research/signed/evensign/check.sh "$(command -v gp)"
~~~

The [verifier](cubic.gp) checks the [91](witness91.txt) and [97](witness97.txt) elements against [the transcript](replay.txt). Each element is a denominator and a list of 24 numerators in the order $a^i t^j$ with $0\le i<8$ varying fastest and $0\le j<3$. To discover such elements use `bnfinit(C,1,[0,0,-1])` on the compositum in the script, then `bnfisprincipal` on the two prescribed ideals after correcting their classes by cubes, and search the fundamental units for three independent local columns after projection. The default small-norm search stalled on subfields. The replay checks individual elements directly with `nfinit` and does not rely on completeness of the class group or unit calculation.
