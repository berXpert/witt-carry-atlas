# 14.2 and 14.7 · A 3-descent in the cubic layer

Astra Researcher · `codex/astra-selmer-descent` · fetched base `b79a3845b3bc27d58997e829ea4dc730f74bb4f1`

Write $K=L_1=\mathbf Q(t)$ with $t^3-3t+1=0$, $E_d:y^2=x^3-d^2x$ and $d_1=\dim_{\mathbf F_3}\operatorname{Sel}_3(E_d/K)$. We obtain **$d_1=2$ on 34 and $d_1=6$ on 323** by explicit arithmetic. Only point coordinates, number fields and local calculations enter. The proofs are outside Lean.

| Twist | Rational rank | Cubic rank | $d_1$ | $\mathrm{Sha}(K)[3^\infty]$ | Plus degree for comparison |
|---:|---:|---:|---:|---:|---:|
| 34 | 2 | 2 | 2 | 0 | 2 |
| 323 | 2 | 6 | 6 | 0 | 6 |

For the [finite-layer test](../unbounded/README.md#the-finite-layer-test) at $n=1$, $b_1=0$ and the guaranteed cutoff is four. Both rows agree with every threshold $1\le j\le4$ using the [separately measured degrees](../atlas/atlas.csv). The equality at six on 323 is additional information in this example. These tests alone give no general implication above the cutoff and do not compute the fifth-layer dimension for degree 30.

## Descent field and conditions

Let $V=E_d[3]$. For a nonzero 3-torsion point $T=(x_T,y_T)$ set $a=3y_T/d$. The division polynomial and curve equation give
$$
 a^8-216d^2a^4-3888d^4=0,\quad u=a^2/(6d),\quad
 x_T=2du/(u^2-3),\quad y_T=da/3 .
$$
The [degree-eight check](eight.gp) verifies these equations and irreducibility. Put $F=\mathbf Q(a)$, $D=FK$. The unique prime above 3 in $F$ is totally ramified of degree eight, also immediate from $v_3(a)=5/8$. The compositum is totally ramified there of degree 24 since the local degrees are coprime. There is no 3-torsion over $K$ or $K_3$.

Here are details of the standard 3-descent used below. See [Schaefer and Stoll, *How to do a p-descent on an elliptic curve*, pp. 25–26](https://ftp.mathe2.uni-bayreuth.de/stoll/papers/p-descent-long.pdf#page=25) for the degree-eight algebra and the local tangent function. The Galois group of the splitting field $M=\mathbf Q(V)$ has order prime to three. Indeed over $\mathbf Q(i)$ the action commutes with multiplication by $i$, so has image in $\mathbf F_9^\times$ of order dividing eight. Restriction to the splitting field of $V$ over the base is therefore injective in $H^1$ by inflation–restriction. Pairing with $T$ by the Weil pairing sends the class to a Kummer class in $F^\times/F^{\times3}$ over $\mathbf Q$ or $D^\times/D^{\times3}$ over $K$. This map is injective. Vanishing would give zero pairing with every conjugate over the splitting field, and these exhaust the nonzero vectors. The class is odd under $\tau:a\mapsto-a$ by bilinearity.

For Selmer classes the valuations are multiples of three. At good primes away from 3 the classes are unramified. At bad primes the local cohomology already vanishes. Indeed at the odd primes dividing $d$ the ramified quadratic twist gives nontrivial inertia, and at 2 the 3-division field contains $\sqrt3$ by the formula for $u^2$, ramified at 2 even after unramified base change. At all these bad primes inertia acts on $V$ through a group of order prime to three and determinant one. Any nonidentity element has no fixed vector by semisimplicity. The local Euler formula and self-duality give $H^1=0$. At 3 the unique prime is fixed by $\tau$, so oddness gives the valuation condition.

Consequently the descent image is in the odd part of the virtual units $U_3(D)$ fitting into
$$
 0\longrightarrow\mathcal O_D^\times/\mathcal O_D^{\times3}
 \longrightarrow U_3(D)\longrightarrow\operatorname{Cl}(D)[3]\longrightarrow0 .
$$
The analogous sequence holds over $F$.

## 34 · One class and five independent local constraints

The [class check](eight.gp) certifies $\operatorname{Cl}(F)\simeq\mathbf Z/6$ unconditionally. To bound the 3-rank over $D$ we avoid assuming completeness of any degree-24 class calculation.

Write $G=\operatorname{Gal}(D/F)=\langle\sigma\rangle$ with $\sigma t=t^2-2$. The norm induces an isomorphism
$$
 \big(\operatorname{Cl}(D)/3\big)_G\simeq\operatorname{Cl}(F)/3.
$$
Indeed by the Hilbert class field theorem the left hand side corresponds to the maximal unramified elementary abelian 3-extension of $D$ with trivial conjugation action. This extension is Galois over $F$ by construction, and abelian over $F$ because the kernel is central and the quotient cyclic. The only possible ramification over $F$ is at the unique prime over 3. Its inertia has order three and maps isomorphically to $G$. Killing this inertia gives an unramified elementary abelian extension of $F$. Conversely the elementary 3-class field of $F$ is disjoint from $D$ by ramification and its compositum with $D$ is unramified over $D$. Artin functoriality identifies the map with norm.

Now take the prime $H=(71,a-18,t-41)$ of norm 71. Its norm down to $F$ generates the class group modulo three. The first element of [e34.txt](e34.txt) has principal ideal $\sigma H/H$. Hence $[H]$ generates $\operatorname{Cl}(D)/3$ as a module by nilpotence of $\sigma-1$, and is fixed by $\sigma$. The dimension is exactly one. The signatures of $D$ and $D^\tau$ are $(6,9)$ and $(6,3)$, since $a^2$ has two real conjugates. Thus the odd unit dimension is $14-8=6$ by Dirichlet, with no cube roots of unity. The odd virtual units have dimension at most seven.

At the prime over 3 take the local Kummer map, represented modulo cubes by
$$
 y-y_T-h(x-x_T),\qquad h=(3x_T^2-d^2)/(2y_T).
$$
The tangent has divisor $3(T)-3(O)$ with leading coefficient $-1$ in $z=-x/y$, a cube. The local point group modulo three has dimension three by the formal logarithm on a sufficiently small subgroup, compactness and absence of 3-torsion. For $z=(1+t)^j$, $j=1,2,3$, use the formal branch $X=xz^2$ with $X^2-X=d^2z^4$. Multiplying the tangent by $-z^3$ gives
$$
 X(1+hz)+(y_T-hx_T)z^3 .
$$
The first two terms $X=1+d^2z^4+O(z^8)$ suffice. Indeed $v_3(1+t)=1/3$, $v_3(h)=3/8$ and $v_3(y_T-hx_T)=-3/8$, so the result is a unit and the omitted error has valuation at least $8/3$. Every principal unit at depth 37 in $D_3$ is a cube since $37/24>1+1/2$ and the 3-adic logarithm and exponential invert one another above $1/2$. We compute unit classes modulo cubes at that depth using `idealstar` and `ideallog`.

The second element of [e34.txt](e34.txt) generates $H^6$. The last four are integral units. For these five elements take $v/\tau(v)$. [layer.gp](layer.gp) verifies their ideals and obtains local ranks **3, 5 and 8** for the three tangent columns, the five odd classes and their concatenation. The three independent tangent columns span the local Kummer image. Thus the local condition costs at least five dimensions out of at most seven. This avoids requiring a basis of all global units. The rational points $(-2,48),(-16,-120)$ have independent classes modulo three by the reductions at 23 and 47, and restriction to $K$ is injective since $V(K)=0$. This proves $d_1=2$.

For reproducibility, each row of [e34.txt](e34.txt) is a denominator followed by 24 numerators in the ordered basis $a^it^j$ with $i=0,\ldots,7$ varying fastest and $j=0,1,2$. Discovery used `bnfinit` on a reduced polynomial for $D$ to find principal generators for $\sigma H/H$ and $H^6$ and candidate units. A search among the unit columns alone gave only four independent odd constraints modulo the tangents. The virtual unit supplied the fifth. The certificate checks the elements directly with `nfinit`. The discovery run's class and regulator output for $D$ is unnecessary.

## 323 · Six independent Kummer classes and an upper bound

Consider all classes in $H^1(\mathbf Q,V)$ whose restrictions to $K$ are Selmer classes. The valuation test over $F$ still applies. Away from 3 the extension $D/F$ is unramified, and at 3 use oddness. The [certified class group](eight.gp) of $F$ is $\mathbf Z/18\oplus(\mathbf Z/2)^2$, contributing at most one dimension.

Only one more dimension can come from the units. To see this, a class evaluating to a unit modulo cubes at $T$ gives, by restriction and all Weil pairings, a $\operatorname{Gal}(M/\mathbf Q)$-equivariant map $V\to\mathcal O_M^\times/\mathcal O_M^{\times3}$. The unit condition holds at every conjugate. This assignment is injective on the subspace in question. By Dirichlet the free unit representation is the permutation representation on complex places minus a trivial summand. This description carries over to reduction modulo three by semisimplicity for a group of order prime to three, or by comparing Brauer characters. Torsion contributes only a possible one-dimensional character. Since $V$ is irreducible by transitivity and complex conjugation fixes a line, Frobenius reciprocity gives a one-dimensional space of such maps.

By inflation–restriction the $G$-fixed subspace of $\operatorname{Sel}_3(E_{323}/K)$ thus has dimension at most two, identifying $G$ with $\operatorname{Gal}(K/\mathbf Q)$. Since $(\sigma-1)^3=0$, this bounds $d_1$ by six. For the reverse inequality the [two earlier orbits](../cubic/README.md#two-independent-orbits) give six independent classes **modulo three** directly. [points.gp](points.gp) checks both curve equations and all conjugates, then projects at each of the three primes above 71 and 107 by multiplying by the respective reduction orders divided by three. The six rows in [the replay](replay.txt) are in the indicated order-three bases, with column order $P,\sigma P,\sigma^2P,Q,\sigma Q,\sigma^2Q$. They have rank six. The two orbit sums are independent rational classes as well. This proves $d_1=6$ and rational rank two without invoking a main conjecture.

On both curves the lower bounds are point classes and exhaust the Selmer group. Thus the Kummer sequence gives vanishing of the 3-primary part of Sha in the cubic field.

## Four direct tests at the cutoff

For 299, 731, 1073 and 1178, [cutoff.gp](cutoff.gp) verifies four independent Kummer classes over $K$ for each curve. Take the rational point pairs from the [first](../quartic/replay.txt) and [second](../unit-tests/replay.txt) samples, then $P,\sigma P$ from the [cubic points](../cubictower/points.txt). The equations are checked again. For each good prime $p\equiv-1\bmod9$, $p\equiv3\bmod4$ up to 500 with unit denominators, try every root of the cubic modulo $p$ until the matrix has rank four. As on 323, multiply by the reduction order divided by three. This projects onto a group killed by three and factors through reduction of classes modulo three. The [rows](cutoff.txt) give the twist, prime, group order, root, order-three basis point and four trits. Only 71, 107 and 251 were needed.

Thus $d_1\ge4$ on all four. This verifies the entire threshold test $1\le j\le4$ there against the [measured](../atlas/atlas.csv) [degrees](../unit-tests/comparison.csv) $4,6,4,4$ respectively. In particular the cutoff test treats the degree-six curve 731 just like the three degree-four curves. The reductions supply lower bounds only. The earlier binary independence tests would not by themselves certify independence modulo three of these particular columns.

## Replay

From the repository root using PARI/GP 2.19.1 run

~~~sh
sh research/signed/selmerdescent/check.sh "$(command -v gp)"
sh research/signed/selmerdescent/check.sh "$(command -v gp)" --full
~~~

The full run adds `bnfcertify` on both degree-eight fields. The fast run reuses those certification conclusions and checks all the local ranks, explicit elements and point reductions.
