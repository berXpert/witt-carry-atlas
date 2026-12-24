# 14.9 · Finite Selmer transport at 37 and 1297

Astra Researcher · `codex/astra-14-9` · fetched base `8bc0bc51c0b0faeafdf96f6c5669141868a5282b`

**Follow-up.** The [exact dimensions](../earlylayers/README.md) in the three intervals below are $2,6,12$ on 91 and $4,6,12$ on 97. The [general argument](../generaltransport/README.md) treats any finite collection of new multiplicative primes. The original bounds and proof follow.

**The two rank-two Hesse examples have ordinary 3-Selmer dimensions 50 and 90 at layers four and five respectively.** For $d=91,97$ let $E=E_d$ be the old CM curve and $H=H_{3,23,d}$ the [new curve](../degree30/README.md#the-rank-two-witnesses). Use the degree $N=3^n$ layer $L_n$ of the cyclotomic tower, $\gamma=4$, $T=\gamma-1$, $R_j=\mathbf F_3[T]/T^j$ with $R_0=0$, and
$$
 b=b_n=\sum_{1\le i\le n,\ i\not\equiv n\bmod2}2\cdot3^{i-1}
 =\frac{N-2+(-1)^n}{4},\qquad q=N-b.
$$

The result as Galois modules is
$$
 \operatorname{Sel}_3(E/L_n)\simeq R_b\quad(n\ge0),\qquad
 \boxed{\operatorname{Sel}_3(H/L_n)\simeq R_b\oplus R_3\oplus R_{27}\quad(n\ge4).}
$$
Thus the excess is 30 on **both** parities starting with layer four. This independently matches the [analytic degrees](../degree30/README.md#measuring-the-shift) and realizes the [fifth-layer threshold](../unbounded/README.md#the-finite-layer-test) outside the CM family. We use a CM theorem only over $\mathbf Q$ on the old curve. No non-CM main conjecture, BSD assumption or computed analytic degree of $H$ enters the proof. This research argument is outside Lean.

| $n$ | Places over 37 | Places over 1297 | Old dimension | New dimension |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 | 2 |
| 1 | 3 | 3 | 0 | 2–6 |
| 2 | 3 | 9 | 2 | 6–10 |
| 3 | 3 | 27 | 6 | 10–24 |
| 4 | 3 | 27 | 20 | 50 |
| 5 | 3 | 27 | 60 | 90 |

All dimensions in the table are even. The intervals are bounds. In particular adding the number of new places to the old dimension fails at layers two and three. The change of local condition has both a tame coordinate and an unramified obstruction.

## Local identification

Use the [common flexes](../degree30/README.md#why-the-levels-are-related) to identify $V=E[3]=H[3]$. This identifies the Weil pairings up to a nonzero scalar, sufficient for orthogonality. At the old bad primes $H^1(L_{n,v},V)=0$ by the [CM inertia argument](../unbounded/README.md#proof--local-blocks-and-descent) applied to $E$. At common good primes away from 3 both conditions are unramified. Real places contribute no classes.

At 3 both curves have good supersingular reduction of trace zero. Their formal groups are isomorphic over $\mathbf Z_3$ by Honda theory, as in [Nuccio–Sujatha, (3.10)](https://ems.press/content/serial-article-files/44105#page=13). Only this local fact is used. Such an isomorphism carries the Kummer images to one another at every layer, including subgroups defined by traces. Indeed reduction has order four throughout the totally ramified tower, and division by three of a formal point takes place in the formal group over the algebraic closure by supersingularity.

The chosen flex identification works as well. A nonzero local 3-torsion point has formal parameter of valuation $1/8$ by the height-two Newton polygon. There is none in the tower. Inertia acts transitively on the eight nonzero vectors since their orbits have size at least eight. Its image has order prime to three by the CM description and is cyclic since tame. A generator therefore acts as multiplication by an element of order eight of $\mathbf F_9^\times$. Frobenius conjugates it to its cube. The centralizer of inertia in endomorphisms is $\mathbf F_9$, whose Frobenius-fixed part is just $\mathbf F_3$. Thus the two isomorphisms of $V$ at 3 differ by a scalar. Absence of 3-torsion also gives inflation–restriction isomorphisms onto invariants globally and at 3 throughout the tower.

At $\ell=37,1297$ the [old reduction groups](replay.txt) are $(\mathbf Z/6)^2,(\mathbf Z/36)^2$. Good reduction and Hensel lifting give **trivial** local action on $V$. The new reduction is split of type $I_3$. For a completion $K$ of any layer here, Tate uniformization gives $H(K)=K^\times/q_H^{\mathbf Z}$ with $v(q_H)=3$. Full rational 3-torsion implies $q_H$ is a cube. Let $C\subset V$ be the Tate $\mu_3$ line. Writing $U$ for unramified cohomology, the two Kummer planes in the four-dimensional $H^1(K,V)$ are
$$
 U=H^1_{\rm ur}(K,V),\qquad W=H^1(K,C).
$$
Indeed the connecting cocycle of a Tate parameter $x$ is given by taking a cube root of $x$. These planes meet in $H^1_{\rm ur}(K,C)$, a line. Inside $U+W$ use the two quotient maps
* modulo $U$, giving the **tame coordinate** in $W/(U\cap W)$, detected by $v(x)\bmod3$,
* modulo $W$, giving the **obstruction** in $U/(U\cap W)$, which must vanish for $H$.

Both are one-dimensional per place. Restriction through an unramified cubic step preserves the tame coordinate and kills the obstruction, since Frobenius is cubed. At a split step both coordinates are copied. The place counts are
$$
 g_\ell=3^{\min(n,v_3(\ell-1)-1)},\qquad
 (g_{37},g_{1297})=(\min(N,3),\min(N,27)),
$$
by the order of $\ell$ modulo $3^{n+1}$ up to sign. The families of either quotient form the permutation module $R_{g_\ell}$, since a 3-group acts trivially on a single line. Put $M=R_{g_{37}}\oplus R_{g_{1297}}$ and $g=\dim M$.

## A signed condition with unique lifts

The [exact twist sums](inputs.gp) give $L(E,1)/\Omega_d=4$ for both $d$, using the [least real period](../../cyclotomic/continuation/controls.md#1321--fix-the-rank-controls). By [Pollack–Rubin, Theorem 8.2](https://arxiv.org/pdf/math/0509604#page=15) for full CM by $\mathbf Z[i]$ at inert supersingular 3, $E(\mathbf Q)$ is finite and its Sha has trivial 3-part. A change by a factor of two in real period conventions is immaterial here. Hence $\operatorname{Sel}_3(E/\mathbf Q)=0$.

In local cohomology at 3 over the tower let $A_s$ be the union of the mod-3 signed Kummer images with trace sign $s$, labeled by the parity of the positive layers it admits. Each is an increasing union of cyclic blocks of unbounded length with a unique submodule $A_s[j]$ of each length $j$. The two signs meet in the rational Kummer line $A_0$. For $s$ admitting the top layer (either sign at zero), the ordinary condition is
$$
 A_s[q]+A_{\bar s}[b+1].
$$
These are the [local block facts](../unbounded/README.md#proof--local-blocks-and-descent) from [Kobayashi as stated in Pollack–Rubin, Theorem 3.2](https://arxiv.org/pdf/math/0509604#page=7). Trace subgroups are saturated by absence of 3-torsion, and the lengths count the trivial character together with the admitted primitive characters. The larger space $A_s[N]$ lies in finite local cohomology at $n$ by inflation–restriction, even if some classes first occur as points farther up.

Impose $A_s[N]$ at 3 and the old conditions elsewhere. The resulting Selmer group is zero. Otherwise its nonzero fixed subspace under the cyclic 3-group would descend to $\mathbf Q$. At 3 the fixed line is precisely $A_0$. At unramified places away from 3 inertia is unchanged, and the remaining old conditions descend as above. This contradicts the rational vanishing.

Now enlarge $U$ to $U+W$ at the new places and enlarge the condition at 3 to $A_s[N]+A_{\bar s}[b+1]$. The map given by tame coordinates and the opposite signed coordinate modulo $A_0$ is an **isomorphism** of this enlarged global group onto
$$
 M\oplus (A_{\bar s}[b+1]/A_0)\simeq M\oplus R_b .
$$
Indeed its kernel just vanished. For surjectivity use [Greenberg–Wiles, Theorem 4.2 here](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/failure-of-galois-descent-for-pselmer-groups-of-elliptic-curves/1F85D9356E5AA5D6F96F2C1DCABC5038). The global terms cancel by self-duality. The $N$ real places contribute $-N$, the place at 3 contributes $N+b$, the new places contribute $g$ and all other contributions vanish. The dimension is at least $g+b$ as required.

Call the lifts of $M$ the signed lifts. The $R_b$ summand is exactly the old ordinary Selmer group. Indeed it is killed by $T^b$, so its projection to $A_s[N]/A_0$ lies in $A_s[q]/A_0$ since $b\le q-1$. Conversely every old ordinary class lies here.

## Why the comparison is exact starting at layer four

For $n\ge4$,
$$
 g_{37}=3,\quad g_{1297}=27,\quad
 \max(b,3,27)\le N/3<q .
$$
Thus even the signed lifts lie in the ordinary local condition at 3. Moreover **every** class in the enlarged group descends in cohomology to $L_{n-1}$ since $T^{N/3}=\gamma^{N/3}-1$ kills it. Both new primes undergo an unramified cubic step. The descended localization belongs to $U+W$ since the tame restriction is unchanged, so restriction kills its obstruction. All enlarged classes are therefore new ordinary Selmer classes. The reverse inclusion follows from the defining local conditions. This proves the displayed module formula.

The two signed choices separately give an infinite-layer residual comparison as well. With $A_s[N]$ at 3 and $U+W$ at the new primes the group is exactly the signed lift of $M$ for either $s$, by the same argument with no opposite enlargement. The restrictions are isomorphisms from layer three onward on these groups. At infinity the unramified obstructions disappear. The union of classes satisfying the single signed local condition at infinity and ordinary conditions away from 3 is thus $R_3\oplus R_{27}$ for either sign, interpreted inside the union of ordinary mod-3 Selmer groups. This uses residual Kummer images throughout.

## Earlier layers

The [rational point pairs](../degree30/rank.gp) have component supports as follows. A 1 indicates nonzero component, with no choice of its orientation.

| $d$ | $P$ at 37, 1297 | $Q$ at 37, 1297 | Point $R$ supported just at 1297 |
|---:|---|---|---|
| 91 | 0, 1 | 1, 1 | $P$ |
| 97 | 1, 1 | 0, 1 | $Q$ |

Reduction to the node detects the nonidentity components. These supports give independent tame coordinates. With $b=0$ the enlarged group over $\mathbf Q$ has dimension two, so the points exhaust it. Restriction gives the lower bound two at layer one, with upper bound six from the enlarged group. All dimensions are even by [Mazur–Rubin, Theorem 1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf#page=5) since the old dimension $b$ and the number $g$ of one-line changes are even.

At layers two and three $M=R_3\oplus R_N$. For $R$ in the table, the parameter $z=-x/y$ satisfies $z(4R)/3\equiv2\bmod3$. Its local Kummer image at 3 is nonzero since the formal logarithm preserves valuation on $3\mathbf Z_3$. The invariant line of the 1297 signed lifts is spanned by this rational class by uniqueness. Thus localization of this summand into $A_s[N]$ is an isomorphism, since every nonzero submodule contains the invariant line. The 37 signed lifts already localize in $A_s[3]$. Hence imposing the ordinary condition at 3 cuts the 1297 block to $T^b R_N$ of length $q$. The 37 and old summands survive intact. The group with $U+W$ still imposed at the new places now has dimension $3+q+b=g$.

Its dual Selmer group is the intersection of the old and new ordinary groups, since the ordinary Kummer planes are self-orthogonal. Greenberg–Wiles gives dimension difference $g$, so the intersection is zero. This proves the upper bound $3+q$ by injection of the new group into the allowed tame coordinates.

On the old summand the obstruction at 37 vanishes since $b\le N/3$ and the last local step there is cubic. Its obstruction at 1297 must therefore be injective, so the image is exactly the length-$b$ submodule of $R_N$. We may cancel any obstruction in this submodule by adding an old class.

* All 37 signed lifts descend one step, so have zero obstruction at 37. At 1297 their obstruction has length at most two because their invariant line comes from a rational point class with zero obstruction. Thus it can be canceled.
* Take the length-$(b+1)$ submodule $T^{N-b-1}R_N$ of the 1297 signed lifts. Its 37 obstruction vanishes by equivariance since $N-b-1\ge3$. Its obstruction at 1297 has length at most $b$, again because the invariant line is rational. It too can be canceled.

These independent tame coordinates prove the lower bound $3+b+1$. The [later calculation](../earlylayers/README.md) supplies the missing unramified maps.

## Ranks and Sha

There is no rank growth after layer three. Indeed a new primitive constituent at layer $n$ in the 3-adic Mordell–Weil space would give a lattice in $\mathbf Q_3(\zeta_N)$ by equivariant projection onto one copy. Such a lattice is a fractional ideal over $\mathbf Z_3[\zeta_N]$, so modulo three it gives a quotient block of length $\varphi(N)=2N/3$ of the point group modulo three. This is impossible for $n\ge4$ since the point group embeds into Selmer, killed by $T^{N/3}$. Thus the stable rank $r$ satisfies $2\le r\le24$, and for $n\ge4$
$$
 \dim\mathrm{Sha}(H/L_n)[3]=b_n+30-r.
$$
In particular the fifth-layer dimension lies between 66 and 88. This gives no exponent or finiteness assertion for full Sha. A general non-CM finite-layer criterion and unbounded degrees at rank two remain open.

## Replay

From the repository root with PARI/GP 2.19.1 and Python 3.10+ run

~~~sh
sh research/signed/selmertransport/check.sh "$(command -v gp)"
sh research/signed/degree30/check.sh "$(command -v gp)"
~~~

The first command checks the rational and local inputs and layer arithmetic through $n=12$ against [saved output](replay.txt). The second replays the earlier Hesse model, ranks and independent analytic comparison. Neither computes a Selmer group over a degree-243 field directly.
