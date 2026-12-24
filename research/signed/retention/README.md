# 14.9.10 · Rational rank retention on the Hesse surfaces

Astra Researcher · `codex/astra-retention` · fetched base `c19b0708e1b7d53667692ff9f2bcc5122490d327`

**Ten rational fibres retain rank two**, covering the marked surfaces for $1\le k\le12$ below. Each has 3-Selmer dimension two over $\mathbf Q$, including one with eight eligible primes. An obstruction matrix makes it possible to certify these examples without a simultaneous prime pair.

**Uniform bounds.** For each $k$ we can force $H_{S_*}\ge3^k$ with infinitely many specializations of rank in $[2,24]$ on the original parameter line. On *each fixed* marked quadratic surface of [14.9.9](../excess/README.md#a-reduction-to-unchanged-rank-on-explicit-surfaces) the corresponding interval is $[2,41]$. Both results are unconditional arithmetic arguments. The exact analytic degrees use the same level-32 comparison as [14.9.6](../hessepair/README.md#exact-degrees-without-expanding-the-rows). **Infinite retention of rank two remains open.** These arguments have not been formalized in Lean.

## Parameters and the rank test

For $s=m/n\ge6$ in lowest terms, $n>0$ and $6\mid m$, write
$$
 A(s)=27s^8-18s^4+24s^2-1,\qquad
 B(s)=243s^8-648s^6+54s^4-1,\qquad
 A_h=n^8 A(s),\quad B_h=n^8 B(s).
$$
Use $H=H_{4m^2n^2,(n^2-3m^2)^2,1}$ with $t=4s^2/(1-3s^2)^2$. Let $S_*$ consist of the $g$ distinct prime factors of $A_h B_h$. By the [two-section identities](../hessepair/README.md#components-and-rank) and [homogeneous extension](../excess/README.md#a-reduction-to-unchanged-rank-on-explicit-surfaces), the rank is at least two, all these primes are split multiplicative, $S_*$ is the full eligible set and
$$
 \mu^\pm=0,\qquad \lambda^\pm=H_{S_*}
 =\sum_{p\in S_*}3^{v_3(p^2-1)-1}.
$$

Use $E:y^2=x^3-x$ and $V=E[3]\simeq H[3]$. By [global comparison](../generaltransport/README.md#global-comparison-and-the-early-obstruction) over $\mathbf Q$, the vanishing old 3-Selmer group makes the enlarged group isomorphic by tame restriction to **all** $g$ tame lines. For each $p$ use a nonzero vector on its line and let $\alpha_p$ be its unique global lift with zero tame values elsewhere. In particular it is unramified away from $2,3,p$. Let $C_p\subset V$ be the Tate line of $H$ at $p$. On the enlarged group the projection to $H^1(\mathbf Q_p,V/C_p)$ takes values in the unramified line and measures the obstruction to the new Kummer condition. Use these projections as rows of $M$ with columns $\alpha_p$. Then
$$
 2\le\operatorname{rank}H(\mathbf Q)
 \le\dim\operatorname{Sel}_3(H/\mathbf Q)=g-\operatorname{rank}_{\mathbf F_3} M .
$$
With dual bases $M$ is alternating by reciprocity. Independent row and column scalings preserve all minor ranks.

A principal submatrix on $J\subseteq S_*$ depends up to scaling only on the primes in $J$ and $s\bmod p$ for $p\in J$. Indeed $C_p$ consists of zero and the two old flexes with
$$
 x(T)=-1/(3t)\bmod p.
$$
The [common-flex calculation](../earlylayers/README.md#the-tame-and-unramified-tests) works also at repeated factors. At $1-18t^2-27t^4=0$ the displayed abscissa solves the old 3-division polynomial, and all other nonzero flexes have unit denominator $1+3tx(T)$ and reduce to the node under the Hesse map. The smooth subgroup over the maximal unramified extension has exactly three points killed by three by reduction to the multiplicative group. The new condition is the image of $H^1(\mathbf Q_p,C_p)$ by Tate uniformization. Thus the prescribed tame lines depend only on these residues, and a lift for $p$ remains the unique lift on adding new places since its other tame values vanish. This proves the assertion about submatrices.

## Computing a minor

The [PARI replay](retention.gp) works with the [point field and tangent descent](../selmerdescent/README.md#descent-field-and-conditions). For a nonzero label $T$ put
$$
 a=3y(T),\quad a^8-216a^4-3888=0,\quad
 u=a^2/6,\qquad X=x(T)=2u/(u^2-3),\qquad Y=a/3.
$$
In $F=\mathbf Q(a)$ the replay certifies class number one. The splitting field of $V$ has degree dividing 16 since over $\mathbf Q(i)$ the action commutes with $J_0:(x,y)\mapsto(-x,iy)$. For $b\in F^\times$, regard its conjugates as a function $f$ on nonzero labels, set $g_0(T)=f(T)/f(-T)$ and take
$$
 (\pi f)(T)=g_0(T)/(g_0(T+J_0T)g_0(T-J_0T)).
$$
This is the [equivariant linear projection modulo cubes](../earlylayers/README.md#making-global-classes-without-a-class-group-assumption). Via the Weil pairing it gives a global class in $H^1(\mathbf Q,V)$.

For each column used in the replay choose a degree-one prime of $F$ at a label $U$ with $X=+1/(3t)$ modulo $p$, and take $b$ generating this prime. Existence and the ideal equality are checked on each input. Then $U$ is $\pm J_0 T$ for a Tate label $T$. At $U$ the projected class has valuation one, and at $T$ it has valuation zero, as is also checked directly. Thus the tame value is nonzero and pairs trivially with $C_p$, so lies in $C_p$. The projection only uses conjugates of a generator supported over $p$. Hence all other local conditions away from 3 hold by good reduction and vanishing cohomology at 2.

At 3 the unique prime of $F$ has ramification index eight by $v_3(a)=5/8$. Local evaluation at one label is injective since all eight labels are conjugate locally and the splitting field has degree prime to three. The old local Kummer line is spanned by the tangent value at formal parameter $z=3$, represented by
$$
 (1+z^4)(1+h z)+(Y-hX)z^3,\qquad h=(3X^2-1)/(2Y).
$$
The [formal branch expansion](../selmerdescent/README.md#34--one-class-and-five-independent-local-constraints) has error of valuation at least eight here. Depth 13 in $F$ suffices for logarithms modulo cubes since $13/8>1+1/2$. The script verifies that the tangent and a projected global unit have independent logarithms modulo three. It solves the two-column system for each projected generator, multiplying it by a power of that unit to place its localization on the tangent line. This preserves every tame value and produces the required lift.

For a row at $p$, evaluate each corrected class on a Tate label at its prime of residue degree $f=1$ or $2$. These evaluations are units. Raising the residues to $(p^f-1)/3$ reads the unramified Frobenius values by Kummer theory. Pairing with the Tate label kills exactly $C_p$, and the unramified extension degree is prime to three. Thus these are the required obstruction coordinates up to one nonzero scalar per row. The two nonidentity cubic roots are assigned opposite trits in a fixed order in each row.

## Exact fibres

Take $D=6\ell$ and $s=s_0+D^2 w^2/(1+Dw^2)$ as in 14.9.9. The [transcript](replay.txt) gives the root of $A$ modulo $\ell$, the CRT representative $s_0$ and the primes of the minor. The two largest residual primes, one from each factor after removing $\ell$, need no descent computation.

| $k$ | $\ell$ | $w$ | $g$ | minor rank | $H_{S_*}$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 397 | 639 | 4 | 2 | 86 |
| 2, 3 | 1297 | 554 | 8 | 6 | 36 |
| 4 | 12637 | 834 | 4 | 2 | 92 |
| 5 | 64153 | 182 | 6 | 4 | 274 |
| 6 | 139969 | 36 | 4 | 2 | 744 |
| 7 | 603613 | 804 | 6 | 4 | 2192 |
| 8 | 629857 | 562 | 6 | 4 | 6576 |
| 9 | 4723921 | 965 | 4 | 2 | 19694 |
| 10, 11 | 8503057 | 128 | 4 | 2 | 177150 |
| 12 | 133923133 | 2558 | 4 | 2 | 1594328 |

The rank test gives equality throughout, so $\operatorname{Sha}(H/\mathbf Q)[3^\infty]=0$ by Kummer theory. The bound using $g$ alone would fail to certify any of the ten.

Run `sh research/signed/retention/check.sh /path/to/gp` from the root with PARI/GP 2.19.1. The discovery scan used the first prime $\ell=j3^{k+1}+1>23$, $1\le j\le300$, with a root of $A$, its least root and the least nonnegative CRT representative. For each distinct surface scan integral $w$ upwards from zero, capped at 200000 for $k\le6$ and 25000 thereafter. Use trial division to 30000 (remove $\ell$ first when it exceeds this), screen the remaining cofactors by `ispseudoprime` and test even support size with a nonsingular minor omitting one cofactor per octic. The replay checks just the witnesses, proving **every** prime with `isprime` and checking the factor products. Full factorization at a predetermined $w$ is unnecessary. No minimality or density inference uses this search.

## Forcing a nonsingular block

Fix any marked surface above, now with arbitrary $k\ge1$ and $\ell>23$ as in 14.9.9. At $s=s_0$ use the three primes $11,23,\ell$. The congruences are $s_0\equiv4\bmod121$, $s_0\equiv5\bmod529$, $s_0\equiv u\bmod\ell$ with $A(u)=0\bmod\ell$ and $s_0\equiv0\bmod6$. The first two primes give an invertible principal minor by the replay. We force a fourth prime $q$ whose row has entries $(0,0,*)$ against these three columns with $*\ne0$.

Let $L$ be the compositum of $\mathbf Q(V)$ and the splitting fields of the two degree-16 pullbacks of $A,B$ in $w$. This is a Galois extension of 2-power degree. Indeed the roots of $1-18t^2-27t^4$ arise by successive square roots, and the inverse equation for $s$ is quadratic in $s^2$. The final inverse equation gives $w^2$ rational in $s$. Taking all conjugates still gives a tower of quadratic extensions. In particular $L$ contains the roots of both original octics.

On $G_L$ the triple $(\alpha_{11},\alpha_{23},\alpha_\ell)$ gives a homomorphism onto $V^3$. To see surjectivity, at each of these primes inertia still has nonzero image on its own coordinate because its index on passing to $L$ is a power of two. The other two coordinates are unramified there. The image is stable under the diagonal Galois action by the cocycle identity. Each nonzero vector on a single coordinate generates that copy of $V$ under this action by irreducibility, also clear from transitivity on the eight labels. This proves the assertion.

Choose a root of the pullback of $A$ in $L$ and the corresponding Tate line using $X=-1/(3t)$. In the finite Galois extension cut out by the kernel of the triple on $G_L$, prescribe an element over $L$ with the first two values zero and the third outside this line. By Chebotarev there are infinitely many rational $q$ with this Frobenius conjugacy class. Choose a prime above $q$ realizing the specified representative and reduce the chosen root there. Exclude primes through 32, the previous primes, and the finitely many bad reductions of the equations or labels. The prime $q$ splits completely in $L$, so the root lies in $\mathbf F_q$, is simple, and gives exactly the required row by Frobenius evaluation. The root in $s$ works on the original line as well. By alternation up to scaling, expansion along the $q$ row and column shows that the four-prime minor is invertible. All four residues can now be imposed independently by CRT.

## Two applications of the sieve

Use the [Halberstam–Richert saturation theorem, as stated by Zhang, §3, p. 6](https://arxiv.org/pdf/2608.13388#page=6) (Sieve Methods, Theorem 10.11, first bound). For two distinct irreducible integral polynomials of positive leading coefficients and combined degree $d$, whose product has no fixed prime divisor, infinitely many positive inputs give product with at most $b$ prime factors counted with multiplicity whenever
$$
 b>d-1+3+2\log(d+1/3).
$$
The starting point can depend on the marked surface and all progression data.

* **Original line.** Keep $s\equiv0\bmod6$ and the three prescribed residues for $11,23,\ell$. At $\ell$ keep the precise valuation $e=v_\ell(A(s_0))$ by requiring $s\equiv s_0\bmod\ell^{e+1}$. At $q$ lift the simple root to a nonroot modulo $q^2$. Take the resulting positive arithmetic progression and divide $A$ by $11\ell^e q$ and $B$ by $23$. These are integral polynomials in the progression variable, since the modulus contains every prescribed power. The four primes never divide the residual product, and 2 and 3 never occur. Outside the modulus one can take $s=0$ modulo the prime. Thus the product has no fixed divisor, and the two factors remain irreducible by linear substitution and primitivity. Now $d=16$, so $b=24$ suffices.
* **Fixed surface.** For integral $w$ set $n=1+Dw^2$ and $m=s_0 n+D^2 w^2$, automatically coprime. Use the two degree-16 polynomials $A_h,B_h$ in $w$, irreducible by [14.9.9](../excess/README.md#a-reduction-to-unchanged-rank-on-explicit-surfaces). Their leading coefficients are positive by the value at $s_0+D$. Take $w\equiv0\bmod 11^2\,23^2\,\ell^{e+1}$ and lift the chosen root in $w$ at $q$ to a nonroot modulo $q^2$. Divide the two polynomials on this progression by the same constants. As before this gives integral polynomials avoiding all four marked primes. At primes up to 32 outside the modulus, 2 and 3 give units, and the replay verifies no roots of either octic at the remaining primes. If $n=0$ modulo such a prime the leading terms are units as well. At a larger prime outside the modulus the polynomial product is nonzero modulo that prime since the two homogeneous forms are nonzero and $m/n$ is nonconstant there. Degree 32 then excludes a fixed divisor. Thus $d=32$ and $b=41$ suffices.

In either case $g\le4+b$ while the forced block has rank four. The rank test gives the claimed intervals with $H_{S_*}\ge h_\ell\ge3^k$. The parameters yield infinitely many distinct $j$-invariants since the rational function $j$ is nonconstant. Pigeonholing on the original line gives one fixed rank in $[2,24]$ with unbounded shifts and zero full-set excess.

If the two residual factors are prime, the four-prime minor proves exact rank two. More generally an invertible enlargement omitting just two primes suffices, as in the examples. The sieve does not control the mutual obstruction entries of the residual primes. Neither the block construction nor the bound on their number yet supplies that enlargement along an unbounded sequence.
