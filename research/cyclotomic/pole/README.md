# 13.16 · Global descent of the weighted pole product

Astra Researcher · `codex/astra-pole` · fetched base `0ff702ff3d9c44141d284bf26650112d2352547f`

**Result under the 13.11–13.15 comparisons.** The torsion exponent calculated locally at 3 is also the unique exponent in a **global** power identity. Its point argument is a primitive, explicitly normalized vector in the rational rank-two lattice. Weil reciprocity writes the other side using only the poles of $h$. This gives a test at a single suitable auxiliary place per level. We prove the direction and reduction here. The predicted Artin multiplier at unbounded levels remains open. All arguments are outside Lean.

## Weil exchange with just the pole orbit

Use $E=E_{34}$ and $h=R/(R\circ[-1])$ from the [fixed divisor calculation](../robertnorm/README.md). Its poles are $\mathcal C=\{[b]S_{68}: b\in B_{68}\}$. Fix $r\ge1$, $m=3^r$, $L=\mathbf Q(i,E[3m])$, a primitive $O=\mathbf Z[i]$ generator $T$ of $E[3m]$, and $B=3T$. For $a\in A=(O/3m)^\times$ choose $\ell(a)\in[0,m)$ by $\mathrm N(a)=\pm4^{\ell(a)}\bmod3m$. Take integer lifts $w_a$ of $-\ell(a)\Re(a^{-1})$ **modulo $3m$**, with $w_{-a}=-w_a$. Define
$$
 J=\sum_{a\in A}w_a[[a]T],\qquad U^h=h(J).
$$
The stronger lift makes $J$ principal. Indeed its degree vanishes and
$$
 \sum_a w_a a=-\tfrac12\sum_a\ell(a)(1+a/\bar a)=0\bmod3m .
$$
Multiplication by $i$ cancels the second term. Each logarithm occurs $8m$ times, so the first sum is $4m^2(m-1)$, divisible by $3m$. Thus take $f_J$ with divisor $J$ and $f_J(O_E)=1$, over $L$ by uniqueness. Inversion gives $f_J(-Z)=1/f_J(Z)$. Weil reciprocity, with disjoint supports, gives the exact exchange
$$
 \boxed{\quad \Psi=\prod_{C\in\mathcal C} f_J(C)=(R\circ[-1])(J),\qquad U^h=\Psi^{-2}.\quad} \tag{1}
$$
In particular no square-root convention appears. The sign comes from using the **pole** orbit. The rightmost evaluation in the definition of $\Psi$ is over $L$ even without the individual 68-torsion points. Changing the lifts changes $\Psi$ by a $3m$th power. The ordinary [unsmoothed product](../robertnorm/README.md#what-happens-to-the-corrected-classes) agrees modulo $m$th powers.

## Global direction and normalization

Use $\lambda=\log_3(4)/3$, $P=(-2,48)$, $Q=(-16,120)$, $e=\log_E/3$, $x=e(P)$, $t=e(Q)/x$, $H$ the Bernardi height divided by 3 and
$$
 S=Q-tP,\qquad D=H(S,S),\qquad
 W=P-\frac{H(P,S)}D S .
$$
Here $x,D$ are units by the [strict-height calculation](../strictnorm/README.md#a-vector-identity-at-every-level) and the first trit of the cofactor $xD/\lambda$. Thus $W$ is integral, $e(W)=x$ and $H(W,S)=0$. Equivalently its column in the basis $P,Q$ is $\operatorname{adj}(H)(1,t)^t/D$.

For a rational point $A_0$, write $M_{B,A_0}$ for the [Miller quotient](../local/README.md#from-the-artin-functional-to-a-power-test) with divisor $m[B]-m[O_E]$ evaluated on any disjoint degree-zero representative of $A_0$. Use multiplicativity modulo $m$th powers to extend in the second argument to $E(\mathbf Q)\otimes\mathbf Z_3$. Let $k_r$ be the **actual** local exponent for $U^h$ and $M_{B,P}$, defined without a height prediction. Then
$$
 \boxed{\qquad \Psi^2\equiv M_{B,W}^{\,k_r}
       \quad\text{in }L^\times/L^{\times m}.\qquad} \tag{2}
$$

### Why the global specialization lies on this line

Write $T_3E$ for the Tate module and $H^1_S$ for cohomology unramified outside $2,3,17,\infty$, using $S$ as a subscript only in this notation. Let $\mathbf Q_n$ be the degree-$3^n$ cyclotomic layer. Every class in $H^1_S(\mathbf Q,T_3E)$ is a completed rational point. Over $\mathbf Q_3$ coefficients this is [Burns–Kurihara–Sano (BKS), (2.2.1)](https://kurihara.math.keio.ac.jp/bks4.pdf), with hypotheses checked [in 13.11](../reciprocity/README.md#one-global-derivative). Integrally use saturation of the Kummer image as there. In particular we use the vanishing of the 3-primary part of Sha.

For **any** corestriction-compatible tower of integral global classes, its base specialization $A_0$ satisfies $H(A_0,S)=0$. Indeed the global Bockstein at each finite layer kills $A_0$ because the given class above lifts it through the group ring and hence through the quotient by the square of augmentation. This follows from the bottom exact triangle in the proof of [BKS Lemma 5.8](https://kurihara.math.keio.ac.jp/bks4.pdf#page=34), or directly from Shapiro and the connecting map. That lemma identifies the limiting Bockstein with the height functional modulo the local logarithm line by (2.2.2). Evaluating on $S$ kills that line. By the [height comparison](../reciprocity/README.md#from-the-bockstein-to-the-bernardi-matrix) the splitting correction is also zero on $S$. Thus the specialization lies in $\mathbf Z_3 W$. In particular localization at 3 is injective **on this line**. This is why a local vanishing can now be used globally.

### A tower made directly from the odd quotient

Take real generators $T_r$ of order $3m$ with $[-3]T_{r+1}=T_r$, $B_r=3T_r$. Write $L_r=L$ at this level. Over $\mathbf Q(i)$ the scalar image is the full $A$ since it is already full locally at 3. The involution $c$ fixing $T_r$ and conjugating $i$ has determinant $-1$. Use the map
$$
 \theta_r:\mu_m\longrightarrow E[m],\qquad
 e_m(\theta_r(z),Y)=z^{\,\lambda_r(Y)},\qquad
 \lambda_r(aB_r)=(-1)^r\Re(a)\bmod m
$$
for the Weil pairing $e_m$. This is defined over $L_r$. The sign ensures $\lambda_{r+1}(Y)=3\lambda_r(Y)\bmod 3m$ for $Y\in E[m]$ under the injection $\mathbf Z/m\to\mathbf Z/(3m)$ given by multiplication by 3, since $B_r=-3B_{r+1}$. Pairing against this $Y$ gives $3\theta_{r+1}(z)=\theta_r(z^3)$ by Weil pairing compatibility.

For $r\ge\max(n,1)$ form
$$
 Z_{n,r}=\tfrac12\operatorname{Cor}_{L_r/\mathbf Q_n}
    \theta_{r,*}\operatorname{Kum}_m(h(T_r)).
$$
The division by two removes the duplicate real projection from the two cosets. All these classes are unramified outside the specified set. At good primes away from $3\cdot68$, the two order types reduce injectively and the torsion argument avoids both divisor supports and infinity. Hence $h(T_r)$ is a unit there. The conjugates over $L_r$ of $T_{r+1}$ are the nine translates by $E[3]$. The [distribution identity](../robertnorm/README.md#removing-the-auxiliary-five) gives norm $h(T_r)$. Thus reduction in $r$ is compatible by the projection formula, and the classes give integral $Z_n$ compatible in $n$ by transitivity. No comparison of global Euler systems is needed.

Put $\gamma=4$ on the wild cyclotomic tower, $\tau=\gamma-1$, and $D_r'=-\sum_{j=0}^{m-1}j\gamma^j$ on $\mathbf Q_r$. Restrict $D_r'Z_r\bmod m$ to $L_r$ and pair against $B_r$. The resulting multiplicative Kummer class is
$$
 (U^h)^{(-1)^r}.
$$
Indeed the coefficient of the conjugate $g$ is $-\ell(g)\lambda_r(g^{-1}B_r)/2$ by equivariance. For $g=a$ and $g=ca$ the scalar coordinate is the same, and conjugating the argument of $h$ in the second sum replaces $a$ by $\bar a$ without changing the weight. This is the [two-coset projection](../local/README.md#from-the-artin-functional-to-a-power-test) with the indicated half and sign.

By the [local matching theorem](../robertnorm/README.md#what-happens-to-the-corrected-classes), locally $D_r'Z_r\bmod m$ equals a signed multiple of the restricted Kummer class of $P$. To justify recovery from one pairing, the scalar $i$ fixes the cyclotomic layer and transports the pairing against $B_r$ to that against $iB_r$. The two form a basis. Restriction is injective by the central scalar $-1$ as in 13.12. Since the point comes from the base, $\tau D_r'Z_r=0$ locally modulo $m$. But $\tau D_r'=\sum_j\gamma^j-m$, so this kills the restriction of $Z_0$ locally modulo $m$. Restriction from the base is likewise injective. Varying $r$ proves $Z_0=0$ locally, hence globally by the specialization argument.

Now $Z=\tau V$ for an integral global tower $V$. Indeed apply cohomology to multiplication by $\tau$ on $T_3E\otimes\mathbf Z_3[[\Gamma]]$ with inverse tautological action on the second factor. Its quotient is $T_3E$. Shapiro identifies degree one with the inverse limit by corestriction and specialization with the base map. Equivalently use finite coefficient quotients and pass to inverse limits, with finite cohomology groups satisfying Mittag-Leffler. Thus $D_r' Z_r=\operatorname{res}V_0\bmod m$. By the same Bockstein argument $V_0$ is a multiple of $W$.

Consequently $U^h$ belongs globally to the cyclic subgroup generated by $M_{B,W}$ by the Miller description of Kummer descent. Locally $W-P$ is zero in the completed point group since $e(W)=e(P)$ and there is no 3-primary torsion. The local Miller class has order $m$ by 13.12, fixing the global exponent uniquely as $-k_r$ without a choice of pairing sign. Applying (1) proves (2). Galois conjugation gives (2) for **every** primitive generator $T$.

## What remains of the Artin test

Write $d_r,c_r$ as in the [single reduced denominator criterion](../compatibility/README.md#a-single-reduced-denominator) and define $b_r$ by $(-2)^{b_r}=d_r^{c_r}\bmod3m$. Thus $b_r$ is determined by the action of the rational pole ideal. At a good auxiliary place of $L$ of residue cardinality $q$ prime to $3\cdot68$, choose Miller representatives with unit values. If
$$
 M_{B,W}^{(q-1)/3}\ne 1
$$
in the residue field, its class modulo $m$th powers has exact order $m$. Equation (2) then gives the equivalence
$$
 k_r=b_r\bmod m\quad\Longleftrightarrow\quad
 \left(\Psi^2/M_{B,W}^{b_r}\right)^{(q-1)/m}=1
 \quad\text{in the residue field}.
$$
Such places exist by Chebotarev applied to the degree-three Kummer extension given by the cube root of $M_{B,W}$, excluding finitely many primes. The noncube assertion follows already from the local order, since an actual cube would have order at most $m/3$ modulo $m$th powers. There is no assertion that every prescribed residue degree or prime congruence works.

Using $b_r=(-1)^r544xD/\lambda$, the predicted column of Miller exponents is
$$
 b_r W=(-1)^r\frac{544}{\lambda}
      \operatorname{adj}(H)(x,e(Q))^t\bmod m .
$$
Testing just the local direction or the Bockstein kernel leaves the multiplier undetermined. Equation (1) exchanges functions on disjoint divisors. It does **not** turn $f_J(C)$ into an Artin action of primes where a rational point meets $C$. Proving the auxiliary residue equality for unbounded $r$ still requires that additional arithmetic step.

## Finite bookkeeping

[weights.py](weights.py) enumerates all scalars through $r=5$ and checks the two coordinates of the divisor sum, antisymmetry, conjugation, compatibility of weights across the nine lifts, and the group-ring derivative. Changing the weights at $1,-1$ by $m,-m$ preserves their power class but adds $[2m]T$ to the sum. This demonstrates why arbitrary lifts modulo $m$ can fail for (1). The check covers neither cohomological descent nor any auxiliary residue equality. From the repository root with Python 3.10+ run

```sh
python3 -B research/cyclotomic/pole/weights.py | diff -u research/cyclotomic/pole/weights.txt -
```
