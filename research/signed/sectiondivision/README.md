# 14.9.11 · Division of the two sections and a finiteness obstruction

Vela · `codex/vela-signed-twelve` · base `c19b0708e1b7d53667692ff9f2bcc5122490d327`. This is a second argument extending the [dyadic test](../excessone/README.md).

Write $a=T+16$ on the [Zywina model](../../manuscript/specialization.md#zywinas-rank-two-model)
$$
 F_T:y^2=x^3-20a x^2+64a(a+9)x,\quad
 P=(16,32(a+2)),\quad Q=(4a,48a).
$$
Take smooth rational parameters with good reduction and trace zero at 3. Write $S_*$ for **all** split multiplicative primes with minimal discriminant valuation divisible by three, $H=\sum_{p\in S_*}3^{v_3(p^2-1)-1}$ and $r=v_3(a)$. The following bounds hold for the algebraic dimensions $\kappa_s$. For the **analytic** degrees assume full 3-adic image, so the [integral comparison](../boundsreview/README.md#analytic-comparison-and-signs) gives $\lambda^s\ge\kappa_s$.

* Always $\kappa_s\ge H+1$. If $r=6$, then $\kappa_s\ge H+2$ for **both** signs, regardless of the 2-adic conditions or number of marks. In particular with odd $H$ and positive root number the analytic excess is at least three by [parity](../excess/README.md#the-parity-obstruction).
* With finitely many possible exceptions, $\kappa_s\ge H+2$ also holds if **either** $T$ **or** $T+25$ has no positive valuation at a prime $p>5$ in $S_*$. In particular there is no infinite sequence of distinct full-image parameters with just one eligible prime and excess one even for one sign.

Thus an infinite full-image sequence with excess one would eventually require $r\ge10$ and marks from **both** multiplicative fibres. The finiteness statement is ineffective and does not resolve this remaining case. The arguments apply in particular at exact rank two.

## From sections to excess

Let $W$ be the span of the two rational point classes modulo 3. We claim
$$
 \kappa_s\ge H+\dim W .
$$
Indeed both classes are unramified at every prime in $S_*$ as shown below. In the [Tamagawa formula](../boundsreview/README.md#statements) each extra prime dividing a Tamagawa number to positive 3-adic order imposes at most one linear condition to make $W$ unramified there, and adds at least one to the weight. At all remaining primes away from 3 the Kummer condition is unramified. Applying the formula to the resulting subspace of $U_0$ proves the claim even with additive primes.

Use
$$
 \Delta=2^{20}3^2(a-16)a^3(a+9)^2,\quad
 c_4=256a(13a-108),\quad
 j=\frac{16(13a-108)^3}{9(a-16)(a+9)^2}.
$$
For $p>5$ a pole requires $a\equiv16$ or $-9\bmod p$. The integral equation is minimal with node at $x=160$ or $0$ respectively. The abscissas $16,4a$ avoid the node in both cases. At 5 a pole requires one of $a-16,a+9$ to have valuation greater than two (inspect equal depths one or two). Then $v_5(c_4)=2$, precluding multiplicative reduction since minimalization changes this by a multiple of four.

At 2 a pole with $v_2(a)\ne0$ requires $v_2(a)=4$ and $v_2(a-16)>10$, giving $v_2(c_4)=14$, again impossible for multiplicative reduction. For odd $a$ a pole requires $v_2(a+9)>2$. Substitution $x=16X,\ y=64Y+32X$ gives $a_1=1$, $a_2=(-5a-1)/4$, $a_4=a(a+9)/4$, $a_3=a_6=0$, minimal with unit $c_4$. Here $P$ has $X=1$ and is smooth while $Q$ reduces to infinity. Smooth reduction gives unramified Kummer classes by divisibility over the maximal unramified extension.

At 3, supersingularity requires $v_3(j)>0$, excluding $r\le2$. Now $v_3(\Delta)=6+3r$ must be divisible by twelve, so $r\equiv2\bmod4$ and $r\ge6$. Scale by $u=3^{(r+2)/4}$, dividing $x,y$ by $u^2,u^3$ to obtain good reduction. The formal parameters of $P$ and $Q+(0,0)$ have valuations $(r+2)/4$ and $(r-2)/4$ since the latter abscissa before scaling is $16(a+9)$. Reduction has order four, so by the formal logarithm $P$ is locally divisible by 3 and $Q$ is not when $r=6$. Independence in this case follows once we exclude **global** division of $P$.

## The section P is never divisible here

Put $A=-20a$, $B=64a(a+9)$. The tripling map on abscissas is $x g^2/k^2$ with
$$
 g=x^4-6Bx^2-4ABx-3B^2,\qquad k=3x^4+4Ax^3+6Bx^2-B^2.
$$
If $3R=P$, then $x(R)=z^2$ for a nonzero rational $z$ chosen so $zg=4k$. Put $v=B/z^3$. Substitution gives
$$
 80a(v+4)=3zv^2-4v^2+6z^2v+24zv-z^3+12z^2 .
$$
At $v=-4$ this forces $z=-4$ and $a(a+9)=4$, impossible. Substitute the displayed expression for $a$ in $p=100(v+4)^2(64a(a+9)-vz^3)$. Use the pencil
$$
 U=-(v^2+6v+8)z+2v^2+24v+64,\qquad
 V=z^3-(6v+12)z^2-(12v^2+78v+72)z+22v^2+56v-64.
$$
The [exact script](check.gp) checks that $\operatorname{Res}_z(p,U)$ is a nonzero constant times $(v+4)^8 G^2$ with $G=v^4+136v^3+864v^2+1856v+896$ irreducible. Hence $t=V/U$ exists. Removing $(v+4)^6G^2$ and numerical content from $\operatorname{Res}_z(p,V-tU)$ gives a quadratic in $v$ of discriminant $4000^2(t+1)^2 f(t)$ with
$$
 f(t)=97t^4-6632t^3+171222t^2-1905272t+7636777.
$$
At $t=-1$ the quadratic forces $v=0$. Otherwise a rational solution forces $w^2=f(t)$, even if the leading coefficient vanishes.

This smooth quartic has just six rational points. For $h=t-9$ write $f=A' h^4+B'h^3+C h^2+2qlh+q^2$ with $(A',B',C,q,l)=(97,-3140,39300,400,-190)$. Put
$$
 X=(w+q+lh)/h^2,\qquad W'=(X^2-A')h-lX-B'/2 .
$$
Squaring gives
$$
 (W')^2=2qX^3+CX^2+(lB'-2qA')X+(B')^2/4+A'(l^2-C).
$$
One recovers $h,w$ rationally by the two definitions. With $(2qX,2qW')=(30^2x-24800,30^3y)$ this is $J:y^2=x^3-39x^2+384x$. Birationality identifies the smooth projective curves.

For [two-isogeny descent](../localrank/README.md#1-fibres-and-the-two-descent-maps) use coefficient pairs $(b,c)=(-39,384),(78,-15)$ on $J$ and its partner. A signed squarefree class $d\mid c$ requires $d u^4+b u^2v^2+(c/d)v^4$ square with coprime $u,v$. Negative classes are impossible on $J$. Normalizing a unit coordinate to one modulo 125 on $J$ and 256 on the partner leaves only $\{1,6\}$ and $\{1,-15\}$ respectively. The rank is at most $1+1-2=0$. Good reductions of orders 6 and 18 at 7 and 11 bound torsion by six. The points with $(t,|w|)=(9,400),(14,225),(29,1800)$ exhaust the bound. Factoring the quadratic and then the common divisor of $p,V-tU$ leaves only $a=-2,27,36,9$ with $zv\ne0$. None has $r\ge6$.

## Why one multiplicative fibre cannot suffice infinitely often

A dependence requires division of one of $P,P+2Q,Q,P+Q$. Use the first two on $F_T$, the last two after the degree-two isogeny with abscissa $(y/(2x))^2$ to
$$
 E_T:y^2=x^3+10a x^2+9a(a-16)x .
$$
The four target abscissas are $16,144,36,9$. On the smooth base take the degree-nine étale cover of preimages under tripling in each case. Each is connected over $\mathbf Q$. Indeed the monic degree-nine abscissa equation is irreducible at $a=2$ by the script, hence generically, and the target is generically not 2-torsion so the sign is determined. Work with the smooth projective completions.

Here are the inertia permutations on the nine letters, an affine space under the geometric 3-torsion.

* At infinity the linear part is $-I$, as scaling by $\sqrt a$ gives good reduction with the sign involution. The affine action fixes one letter and exchanges four pairs. The unique unramified point over infinity is rational. Thus its geometric component is Galois stable and arithmetic connectedness implies geometric connectedness.
* At $a=0$ scaling by $a^{1/4}$ gives good reduction with order-four action squaring to $-I$. Again there is a unique fixed letter, now with two cycles of length four.
* At $T=0,-25$ the types are $I_1,I_2$ on $F_T$ and reversed on $E_T$. The target is divisible over the strictly henselian field since the component order is prime to three and the smooth identity component is divisible there. Taking such a division point as origin, [Tate uniformization](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=456) gives a nonidentity transvection, fixing three letters with two cycles of length three.

The total defect is $4+6+4+4=18$ and there is no other branching. Riemann–Hurwitz gives genus one. At each multiplicative fibre the two ramified points are conjugate over the quadratic splitting field of the node. Indeed their inertia orbits are indexed by the nonzero elements of the Tate quotient $V_3/\mu_3$ in split coordinates, with $V_3$ the geometric 3-torsion. Changing the fixed origin translates by an inertia invariant, hence by an element of the Tate line. The action on the quotient is the splitting character. The tangent squares on $F_T$ are $160,180$, giving $\mathbf Q(\sqrt{10}),\mathbf Q(\sqrt5)$ respectively. The isogeny identifies the 3-torsion on the two models.

Spread out the curves, maps and these disjoint ramification divisors away from a fixed finite set of primes including $2,3,5$. If a rational point reduces onto one such divisor at a remaining prime, the residue degree is one, so the node splits. The valuation of the corresponding $T$ or $T+25$ is a positive multiple of three by the pullback multiplicity. The discriminant formula and unit $c_4$ therefore put that prime in $S_*$. If a direction is missing, every lift is integral away from this fixed finite set on the genus-one curve minus that nonempty divisor. [Siegel's theorem, positive-genus case following Theorem 19.1](https://math.berkeley.edu/~vojta/cime/cime.pdf#page=60) gives only finitely many such points. Take the union over the four covers and the two choices of divisor. This proves the finiteness claim.

Run `sh research/signed/sectiondivision/check.sh /path/to/gp` from the root with PARI/GP 2.19.1. The [replay](replay.txt) checks the elimination, descent bounds and generic connectedness certificates. The local and geometric arguments are research proofs outside Lean.
