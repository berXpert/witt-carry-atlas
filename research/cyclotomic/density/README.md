# 13.17 · A finite descent bound for the success density

Vela · `codex/vela-density` · fetched base `93e8aaa5fd9a2f0eadaea4ba577f2d59802ed893`

**The raw residue test passes through $m=6561$.** Two additional unweighted symbols make the descent at this level independent of the analytic scalar, the infinite tower specialization and the Bockstein comparison. Under the arithmetic hypotheses below, the mean success density over primitive test points satisfies
$$
 \bar\delta_r\ \ge\ 3^{\min(8,r)-r}\qquad(r\ge1).
$$
Under [13.16's generator independence](../inert/README.md#why-an-inert-prime-detects-the-full-exponent), $\bar\delta_r=\delta_r$. The lower bound on $3^r\bar\delta_r$ stabilizes at 6561. We have no proof of unbounded growth. The [earlier 54-trit interpolation check](../numerators/README.md) gives a larger finite constant using analytic input. The argument here uses arithmetic of the actual torsion product.

## Two projections at a single level

Put $m=3^r$, $N=3m$, $L=\mathbf Q(i,E[N])$. Fix a Gaussian generator $T$ of $E[N]$, $B=3T$ and the [odd quotient](../robertnorm/README.md) $h$. Use $z$ in $(\mathbf Z[i]/N)^\times$, $\ell(z)$ defined by $\mathrm N(z)=\pm4^{\ell(z)}\bmod N$, and $\lambda(z)=\operatorname{Re}(z^{-1})$. In $L^\times/L^{\times m}$ put
$$
 C_T=\prod_z h([z]T)^{\lambda(z)},\qquad
 U_T=\prod_z h([z]T)^{-\ell(z)\lambda(z)}.
$$
The following finite descent applies separately at each $r$.

**Global classes.** Every class in $H^1(\mathbf Q,E[m])$ unramified outside $2,3,17,\infty$ comes from $E(\mathbf Q)/m$. At good places away from 3 the unramified subgroup equals the Kummer subgroup. Indeed the Kummer subgroup is unramified by étaleness and its order is the size of the Frobenius fixed group on $E[m]$, equal to the order of the coinvariants. At 2 and 17 the local point quotient is zero by the [component calculation](../scalar/README.md), additive reduction and the pro-residue-characteristic formal group. The full local cohomology group is then zero by Tate duality and Kummer exactness. The real place gives zero. Pair the class globally against the Kummer class of $P=(-2,48)$. The sum of local invariants vanishes. Every contribution away from 3 vanishes by Kummer orthogonality. At 3, $P$ generates the local point quotient, so self-annihilation of the Kummer subgroup forces the class to be Kummer there too. These are the finite [duality facts](https://www.jmilne.org/math/Books/ADTnot.pdf) for the principal polarization. The [3-descent](../selmer/README.md) gives $\Sha[3^\infty]=0$ and the basis $P,Q=(-16,120)$ modulo $m$.

**First projection.** Write $\mathbf Q_r$ for the degree-$m$ cyclotomic layer, $\gamma=4$ and $D=-\sum_{a=0}^{m-1}a\gamma^a$. In the [odd quotient construction](../pole/README.md#a-tower-made-directly-from-the-odd-quotient) use only the single finite class
$$
 Z=\tfrac12\operatorname{Cor}_{L/\mathbf Q_r}\theta_*\operatorname{Kum}_m(h(T)),
 \qquad e_m(\theta(\zeta),[z]B)=\zeta^{\operatorname{Re}(z)}.
$$
No alternating sign is needed at one level. Restrict $\operatorname{Cor}_{\mathbf Q_r/\mathbf Q}Z$ and $DZ$ to $L$ and pair against $B$. The two outputs are $C_T$ and $U_T$ respectively. Indeed the coefficient of the conjugate with multiplier $z$ is $\lambda(z)/2$ with weight $1$ or $-\ell(z)$. The coset conjugating $i$ contributes the other half by relabeling $z\mapsto\bar z$. This uses the full scalar image over $\mathbf Q(i)$ as in [13.12](../local/README.md). Pairing instead against $iB$ gives $C_{iT},U_{iT}$ by equivariance since multiplication by $i$ fixes $\mathbf Q_r$. These classes are unramified outside the specified places by disjoint reduction of torsion and the divisor of $h$.

**Second projection.** At a good split place with all $E[N]$ rational, compute the two Miller symbols of each of $P,Q$ against $B,iB$. Suppose this matrix detects every nonzero coefficient pair modulo $m$. If both $C$ symbols are 1, the first projection forces $\operatorname{Cor}Z=0$ globally. Indeed this corestriction is a rational point class, and [Miller evaluation](../local/README.md#from-the-artin-functional-to-a-power-test) computes its pairings up to a common sign. Now
$$
 (\gamma-1)DZ=\operatorname{res}\operatorname{Cor}Z-m Z=0 .
$$
Thus $DZ$ descends to $\mathbf Q$ by inflation–restriction, since $E[m]^{G_{\mathbf Q_r}}=0$ by the scalar $-1$. Its descent is unramified outside the same set since the layer is unramified elsewhere. By the global argument it too is a point class. Consequently the two weighted residue tests at that place determine a **global** relation
$$
 U_T M_{B,P}^{A}M_{B,Q}^{C}=1\quad\bmod L^{\times m}
$$
for one and only one pair $(A,C)$. Here $C$ without a subscript denotes an integer coefficient. Galois conjugation transports the identity to every Gaussian generator. Testing the weighted symbols without the first projection would leave descent unjustified in this finite argument.

## Computation at the split prime

Use $p=26344908181$, $i=26344238955\bmod p$. The points $[68\cdot6561]P,[68\cdot6561]Q$ have order three and distinct $x$-coordinates. Therefore $E[19683]$ is rational in this field. At level $r\le8$ choose $T=[68\cdot3^{8-r}]P$. The polynomial of $i$ is irreducible modulo three, hence $T,iT$ form a basis. Rejecting all eight nonzero changes of the coefficient pair by multiples of $m/3$ proves injectivity of the Miller matrix, since any nonzero kernel contains an element of order three.

The [replay](replay.txt) at $r=8$ gives $(C_T,C_{iT})$ symbols $(1,1)$ and $(U_T,U_{iT})$ symbols $(15707239539,2125700731)$. The coefficient pair is $(2460,1717)$. We supply these integers as witnesses, then check them and their alternating reductions directly. Their discovery used the [split point prediction](../onesided/split.py). The verifier requires no height matrix. With $a=e(Q)/e(P)\bmod m$, it checks
$$
 k=A+Ca,\qquad (-2)^k\equiv d_r^{c_r}\pmod N
$$
using the [strict ladder](../triplication/README.md) and [monic denominator reduction](../compatibility/README.md#a-single-reduced-denominator). Thus $k=3670$, $20k=1229\bmod6561$ and $(k/68)^2=6199\bmod6561$. At 3 the point $Q-aP$ vanishes modulo $m$ and the local Miller class of $P$ has exact order $m$. This proves the local matching exponent at these levels by finite descent.

## Passing the finite bound up the tower

Write $S_r=Q-aP$ and $b_r$ for the pole prediction in the odd normalization, and put
$$
 \Delta_T=U_T M_{B,P}^{b_r},\qquad
 J=L(m^{-1}S_r).
$$
Here $J$ adjoins any $m$-division point, hence all of them. At $r\le8$ the computed relation gives $\Delta_T=M_{B,S_r}^{-C}$ modulo $m$th powers. Therefore $\Delta_T\in J^{\times m}$.

For $r>8$, $\Delta_T$ is a $6561$st power in $J$. Indeed step down by $T_{\rm old}=-3T$. Grouping the nine lifts in $U_T$ gives the old product modulo the old power by [Robert distribution](../robertnorm/README.md). The new Miller class reduces to the inverse old class by Weil pairing compatibility since $B_{\rm old}=-3B$. The pole predictions alternate by the [rational numerator formula](../triplication/README.md#one-numerator-for-the-height). Thus $\Delta_T$ reduces to the older class. The old strict point differs by an old-modulus multiple of $P$, so the old division field embeds in $J$. This proves the assertion without assuming a higher exponent match.

## Density from the root degree

Consider [13.16's inert prime family](../inert/README.md#exact-density-of-successful-tests) with $p\equiv-1\bmod12m$ and $S_r\in mE(\mathbf F_p)$, allowing any order of $P$. Average over primitive $T$ on the minus line of Frobenius $F$ on $E[N]$. For a fixed such $F,T$ the success probability is exactly
$$
 \frac{1}{[J(\Delta_T^{1/m}):J]} .
$$
To prove this, fix lifts $g$ of $F$ satisfying the strict condition. Their Kummer displacements on an $m$-division point of $S_r$ lie in $(F-1)E[m]$. Hence $g^2$ fixes $J$ since $F^2=1$. The residue test is the action of $g^2$ on an $m$th root of $\Delta_T$, by the degree-two residue field. For $\tau$ fixing $J$, varying $g$ to $\tau g$ preserves the condition. The symbol changes by the **square** of the Kummer character of $\Delta_T$ on $\tau$. Indeed $F$ inverts $\mu_m$ and sends $\Delta_T$ to its inverse modulo powers, since $FT=-T$ and conjugation preserves the weights. Thus $g\tau g^{-1}$ and $\tau$ have the same character. Squaring preserves the uniform distribution on the odd-order character image. Counting lifts in the finite Galois closure and applying [Chebotarev](https://live.ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec28.pdf#page=6) after averaging the conjugacy-invariant counts proves the formula. The degrees coincide for all $T$ by conjugation because $J$ is Galois over $\mathbf Q$.

The degree is at most $3^{\max(r-8,0)}$ by the power result, giving the asserted lower bound. The mean is intrinsic without any generator-independence theorem. Under 13.16 it equals the original density. This gives a separate target for the open step. One needs an arithmetic saving by an unbounded factor over $m$ in this root degree. The single finite descent calculation gives only a fixed saving, and repeating it at a bounded collection of split primes and levels cannot establish $u=2$.

## Reproduce

Use Python 3.10+, `python-flint==0.9.0`, PARI/GP 2.19.1 and C++17 with unsigned 128-bit integers. From the repository root run

```sh
d=research/cyclotomic/density
c++ -std=c++17 -O3 -Wall -Wextra -Werror -pthread "$d/paired.cpp" -o /tmp/witt-density
python3 -B "$d/verify.py" "$(command -v gp)" /tmp/witt-density > /tmp/witt-density-log
diff -u "$d/replay.txt" /tmp/witt-density-log
```

[paired.cpp](paired.cpp) evaluates $h$ on quartets under $i$ and inversion. Use $1\le a\le(N-1)/2$, $0\le b\le(N-1)/2$ and $3\nmid a^2+b^2$. Each orbit has one such representative, giving $2m^2$ evaluations, 86093442 at the last level. The opposite pair doubles the two weights. Multiplication by $i$ changes coordinates $(a,b)$ to $(-b,a)$. The even and odd polynomial parts at $x,-x$ are accumulated in blocks of 16. [verify.py](verify.py) reuses the split Miller arithmetic with this prime and point basis. All results here are research arguments and computations outside Lean.
