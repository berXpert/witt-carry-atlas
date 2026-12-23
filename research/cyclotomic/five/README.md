# 13.9 · The remaining primary parts of Sha by CM descent

Astra Researcher · `codex/astra-sha-bounds` · base `090bb26da61645a82955aaa117df5be81a965ad0`

For $E:y^2=x^3-34^2x$ the following results use no analytic BSD value, measured 3-adic scalar or finiteness of Sha.

* **Unconditionally, $\mathrm{Sha}(E/\mathbf Q)[5^\infty]=0$.** We use a certified class group of order 20 and two rational reductions.
* **Unconditionally, $\dim_{\mathbf F_{17}}\mathrm{Sha}(E/\mathbf Q)[17]\le15$.** Under the specific Dedekind GRH hypothesis below, $\mathrm{Sha}(E/\mathbf Q)[17^\infty]=0$. The argument includes this bad prime.
* For every prime $p\ge5$ we bound the dimension of $\mathrm{Sha}[p]$ by a multiplicity in a class group. A general numerical upper bound follows below. Such a dimension bound does **not** bound exponents or prove finiteness of the primary subgroup.

These are research proofs with explicit finite computations. See [fields.gp](fields.gp), [replay](replay.txt) and [bounds.py](bounds.py). The [2-descent](../scalar/README.md) and [3-descent](../selmer/README.md) are separate.

## The common descent

Put $K=\mathbf Q(i)$. The automorphism $J(x,y)=(-x,iy)$ has square $-1$ and complex conjugation sends $J$ to $-J$. For a split prime $p\equiv1\bmod4$ take $V$ to be either $J$-eigenline of $E[p]$. There are two, interchanged by conjugation. For an inert prime take $V=E[p]$, a line over $\mathbf F_{p^2}$ via $J$. Set
$$
 L=K(V),\quad G=\operatorname{Gal}(L/K),\quad d=[L:K],\quad b=\dim_{\mathbf F_p}V.
$$
Then $G$ acts by scalars in $\mathbf F_{p^b}^\times$. In fact $d=p^b-1$.

**Local action.** For good $p$ the trace is zero when $p$ is inert, by pairing $x,-x$ in the quadratic character sum. For split $p$, full 2-torsion makes the trace $2\bmod4$, hence nonzero, so the reduction is ordinary by Hasse's bound. Apply [Serre's good-reduction inertia description, §1](https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf#page=18) over the unramified completion of $K$. In the supersingular case inertia has order $p^2-1$. In the ordinary case one line has cyclotomic inertia and the other is unramified. The lines switch at conjugate primes. On the unramified line Frobenius acts nontrivially, since $p\nmid\#E(\mathbf F_p)$. Indeed a positive multiple of $p$ divisible by four would be at least $4p$, exceeding the Hasse bound.

At 17 start with $E_1:y^2=x^3-x$, ordinary by the same argument. Twisting by 34 multiplies both characters by the ramified quadratic character, which on inertia at 17 is the eighth power of the cyclotomic character. Thus the exponents become 9 and 8 modulo 16. One is faithful and the other has order two, switching at the conjugate prime. In every case $G$ is the full indicated cyclic group, and **every prime of $L$ above $p$ has nontrivial stabilizer in $G$**.

**From Selmer classes to virtual units.** Write $S=\operatorname{Sel}_p(E/\mathbf Q)$ and
$$
 W=\{[a]\in L^\times/L^{\times p}:p\mid v_{\mathfrak q}(a)
             \text{ for every finite prime }\mathfrak q\}.
$$
We use [Weil-pairing descent as in Schaefer–Stoll, §§5–6](https://www.mathe2.uni-bayreuth.de/stoll/papers/p-descent-long.pdf#page=12). Here is the dimension argument.

Restrict to $K$, which is injective on $H^1$ by restriction-corestriction since $p$ is odd. In the split case project by the Weil pairing to $\operatorname{Hom}(V,\mu_p)$, with kernel $V$. The projection is split over $K$ by the other eigenline. On classes restricted from $\mathbf Q$ it is injective because a conjugation-invariant class supported in one line is supported in both. In the inert case pair with all of $V$ and take both the restricted classes and their $J$-images. These subspaces are independent as conjugation acts by opposite signs. Both satisfy the local Kummer conditions over $K$ by functoriality. In either case restriction to $L$ remains injective since $p\nmid d$. As $V$ is trivial over $L$, Kummer theory places the result in
$\operatorname{Hom}_G(V,L^\times/L^{\times p})$, of dimension at least $b\dim S$.

At a good prime away from $p$ the Kummer classes are unramified by étaleness of multiplication by $p$, so evaluated valuations are multiples of $p$. At 2 and 17 away from $p$, the local classes already vanish over $\mathbf Q_q$. Indeed the [component indices are four](../scalar/README.md), the smooth residual group is additive of order $q$ and the formal subgroup is pro-$q$. At primes above $p$ the valuation map at each place is invariant under its stabilizer. No nonidentity scalar in $G$ fixes a nonzero functional on $V$, forcing all those valuations to vanish modulo $p$. This proves
$$
 b\dim S\le\dim_{\mathbf F_p}\operatorname{Hom}_G(V,W).
$$

**Units and class groups.** The ideal map $(a)=\mathfrak a^p\mapsto[\mathfrak a]$ gives the exact sequence
$$
 0\to\mathcal O_L^\times/(\mathcal O_L^\times)^p\to W\to
 \mathrm{Cl}(L)[p]\to0 .
$$
Since $p\nmid d$, multiplicities add. In the free units $V$ occurs once. Indeed the complex places form one regular $G$-set by fixing the embedding of $K$. By Dirichlet's logarithmic embedding the rational unit representation has character the regular character minus the trivial one. For a cyclic generator its characteristic polynomial is $(X^d-1)/(X-1)$, still squarefree modulo $p$, and $V$ is a nontrivial simple constituent. Roots of unity add no copy. For inert $p$ their contribution has dimension at most one, less than $b=2$. For split $p$, $L$ cannot contain $\mu_p$ since $K(\mu_p)/K$ ramifies fully at both primes over $p$ and $L$ does not.

Let $c_p$ count copies of $V$ in $\mathrm{Cl}(L)[p]$. Each copy contributes $b$ dimensions to Hom because $\operatorname{End}_G(V)=\mathbf F_{p^b}$. The [rank and torsion](../scalar/README.md) give
$$
 \boxed{\dim\mathrm{Sha}[p]=\dim S-2\le c_p-1,\qquad
 p^{b c_p}\le h_L.}
$$
For a bound using only the field discriminant, set $M=(4/\pi)^d(2d)!\sqrt{|D_L|}/(2d)^{2d}$. Minkowski gives an integral ideal of norm $\le M$ in each class, so $h_L\le M^2\zeta_L(2)\le M^2(\pi^2/6)^{2d}$ by counting with weights and comparing Euler factors. The 17 calculation sharpens this estimate. At 5 we compute $h_L$ exactly.

## Identifying the fields and closing the 5-descent

Take $(p,j)=(5,2),(17,4)$, so $j^2\equiv-1\bmod p$. The nonzero points in the two lines are exactly the nonzero $p$-torsion points with $x([j]T)=-x(T)$, since then $[j]T=\pm JT$. Intersect the $p$-division polynomial with the numerator of $x([j]T)+x(T)$ by gcd. Eliminate $x$ with the curve equation, leaving a polynomial in $y$. Its irreducibility and degree $2(p-1)$ in [GP](fields.gp) show that $y(T)$ already generates $L$ over $\mathbf Q$, since $T$ generates its line and $[L:\mathbf Q]=2(p-1)$. For 5 the polynomial is
$$
125 y^8-135942788608 y^4+38182730939089616896.
$$
[PARI certification](https://pari.math.u-bordeaux.fr/dochtml/ref-stable/General_number_fields.html#bnfcertify) gives $\mathrm{Cl}(L)=C_{10}\times C_2$ with no GRH hypothesis. Thus $c_5\le1$. As an independent lower check take $P=(-2,48)$, $Q=(-16,120)$. Both good reductions at 13 and 19 have order 20. Among $Q,P,P+Q,\dots,P+4Q$ only $P+2Q$ is killed by 4 at 13 and only $P+3Q$ at 19. Each rational line is detected since a multiple of 5 must be killed by 4 at both. Therefore $\dim S=2$ and $\mathrm{Sha}[5]=0$. Multiplying a hypothetical nonzero element of order $5^k$ by $5^{k-1}$ proves the full vanishing assertion.

An exploratory `bnfinit` at 13 on the degree-24 field was interrupted after about 212 CPU seconds, without a certified result. The general multiplicity bound applies there. No class group computation at 13 is assumed.

## The ramified prime 17

The certified maximal order computation gives $[L:\mathbf Q]=32$, $|D_L|=2^{72}17^{23}$, one prime of norm 16 over 2 and primes of norms $17,17^4,17^4$ over 17. These facts do not use a class group estimate.

**Unconditional.** For $s=4/3$ use $h_L\le M^s\zeta_L(s)$. Bound $\zeta(s)$ by summing through 64 and adding the integral tail $3/4$. Delete the rational Euler factors through 47 and raise the result to power 32. This bounds the factors of $\zeta_L(s)$ above the remaining primes. Restore the exact small factors at 2 and 17. For every other prime $q\le47$ the residue degrees are at least four by GP, so restore an upper bound $(1-q^{-4s})^{-8}$. The [rational check](bounds.py) cubes the resulting inequality, bounding $n^{-4/3}$ by adjacent multiples of $10^{-12}$ via integer cubes. It gives $h_L<17^{17}$, hence $c_{17}\le16$ and $\dim\mathrm{Sha}[17]\le15$.

**Conditional improvement.** Assume GRH for the Dedekind zeta function of any extension $H$ constructed in the next paragraph. No GRH for the base field alone suffices for the argument.

Suppose $\mathrm{Sha}[17]\ne0$. Then $c_{17}\ge2$. The same multiplicity occurs in $\mathrm{Cl}(L)/17$ as in $\mathrm{Cl}(L)[17]$. Indeed the kernel and cokernel of multiplication by 17 on the finite primary group have the same composition factors by additivity. By semisimplicity choose a $G$-equivariant quotient $V\oplus V$ of $\mathrm{Cl}(L)/17$. The Hilbert class field theorem supplies a corresponding everywhere unramified abelian extension $H/L$ of degree $17^2$. A prime fixed by any nonidentity element of $G$ has zero image in that quotient since $V$ is faithful of dimension one. In particular the prime of norm 16 and the prime of norm 17, each unique of its norm, split completely in $H/L$. Thus $H$ is totally imaginary of degree $N=9248$ with
$$
 \log\operatorname{rd}(H)=\frac{72\log2+23\log17}{32}<3.603.
$$

Use [Brueggeman–Doud, Proposition 2.2](https://mathdept.byu.edu/~doud/Papers/Local.pdf#page=3) with the even function
$$
 F(x)=(1-x/B)\cos(ax)+\sin(ax)/\pi\quad(0\le x\le B),\qquad
 B=17,\quad a=\pi/B,
$$
zero beyond $B$. It is the autocorrelation of $\cos(at)$ on $[-B/2,B/2]$ extended by zero, divided by $B/2$. Hence $F$ and its Fourier transform are nonnegative. Compact support, piecewise smoothness and $F'(0)=0$ give the required regularity. GRH makes the zero sum nonnegative. Keeping just the first powers of the split primes gives
$$
 \log\operatorname{rd}(H)\ge\gamma+\log(8\pi)-I-J+P,
$$
where
$$
 I=\int_0^\infty\frac{1-F(x)}{2\sinh(x/2)}\,dx,\quad
 J=\frac4N\int_0^B F(x)\cosh(x/2)\,dx,\quad
 P=\frac1{16}\sum_{q=16,17}\frac{\log q}{\sqrt q}F(\log q).
$$
The factor $1/16$ is $2\cdot17^2/N$. These two local terms make the contradiction work.

For reproducible rigorous bounds use the Laplace transform obtained by integrating the displayed function,
$$
 D(u)=\int_0^B F(x)e^{-ux}\,dx
 =\frac{u}{u^2+a^2}+\frac{2a^2(1+e^{-Bu})}{B(u^2+a^2)^2}.
$$
Expanding the reciprocal hyperbolic sine gives $I=\sum_{m\ge0}(1/u-D(u))$ with $u=m+1/2$. The summands come from nonnegative integrands since $F\le1$ by Cauchy–Schwarz. Drop $e^{-Bu}$ in the first two terms of $D$ evaluated at $u=1/2,3/2$ for an upper bound on $I$. The remaining sum is at most $a^2\int_2^\infty x^{-3}\,dx=a^2/8$ by midpoint convexity. Also $J=2(D(1/2)+D(-1/2))/N$. For the prime terms use $F(x)\ge\cos(ax)\ge1-(ax)^2/2$ on the support, since $\sin t-t\cos t\ge0$ for $0\le t\le\pi$.

[bounds.py](bounds.py) uses Machin's identity with alternating sums, positive exponential series through degree 60 with a geometric tail, and $\gamma>H_{100}-\log101$ to check
$$
 I<0.205,\quad J<0.054,\quad P>0.073,\quad
 \gamma>0.57,\quad \log(8\pi)>3.22 .
$$
This gives $\log\operatorname{rd}(H)>3.604$, impossible. Therefore, under the stated GRH hypothesis, $c_{17}=1$ and $\mathrm{Sha}[17^\infty]=0$.

## Reproduction

Run from the repository root with PARI/GP 2.19.1 and Python 3.10+.

```sh
gp -fq -s 128M research/cyclotomic/five/fields.gp | diff -u research/cyclotomic/five/replay.txt -
python3 -B research/cyclotomic/five/bounds.py
```

Python checks only inequalities given the field data. GP verifies that data, the 5-class group and reductions. The descent, class field theory, inertia description and explicit formula are mathematical inputs outside the scripts and Lean.
