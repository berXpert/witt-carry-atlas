# 13.19 · The discrepancy character and inversion of the Hilbert measure

Vela integration · `codex/vela-13-19` · fetched base `107d6b11277e9ec63fac897c750ac78231023453`

**The character vanishes modulo $3^{10}=59049$. Its vanishing over the infinite field, and hence the exact equality $u=2$, remain open.** We exhibit an integral group ring in which the order of a single class equals the degree of the discrepancy radical. This gives a precise inversion identity to seek for the actual elliptic unit. We also prove a second moment criterion for primitive directions without assuming a local comparison.

| Investigation | Result | Remaining input |
|---|---|---|
| [Fixed Artin element](../vanishing/README.md) | One norm-compatible sequence detects the entire order under the point comparison. Direct cubic Hilbert symbols give a measure with two known Taylor coefficients modulo three. | Global reciprocity cancels the two local contributions and does not determine either one. |
| [Integral annihilators](../annihilator/README.md) | Across $k$ compatible levels a failed scalar digit forces divisibility by $3^k$ after folding coefficients. | A nonzero coherent family of sufficiently small annihilators would suffice. |
| [Direction sums](../directionsums/README.md) | Exact norm and density formulas. Joint nonvanishing at more than one third of detectors forces degree at most three. | A single nonzero sum can occur at large order by resonance. No unbounded lower bound is known. |
| [Tenth level](replay.txt) | Two weighted and two unweighted symbols give $k_{10}=43036$, $j_{10}=34034$. | A fixed ten-digit saving alone is compatible with eventual linear growth of the degree in $3^r$. |

## The two arithmetic inputs to inversion

Use $E:y^2=x^3-1156x$, $P=(-2,48)$, $Q=(-16,120)$ and $m=3^r$ for $r\ge1$. Put $L_r=\mathbf Q(i,E[3m])$, $S_r=Q-a_rP$ with $a_r=e(Q)/e(P)\bmod m$ for $e=\log_E/3$, and $J_r=L_r(m^{-1}S_r)$. For a compatible Gaussian generator $T_r=[-3]T_{r+1}$ write $B_r=3T_r$. Recall the [weighted and unweighted products](../density/README.md#two-projections-at-a-single-level) $U_T,C_T$ of the [fixed odd function](../robertnorm/README.md) $h$, and the Miller quotient $M=M_{B_r,P}$. The [13.18 character](../ninth/README.md#passing-to-the-infinite-tower-loses-no-order) $\chi$ on $G_{J_\infty}$ has order
$$
 d_r=[J_r(\Delta_T^{1/m}):J_r],\qquad \Delta_T=U_T M^{b_r}
$$
at precision $m$. The prediction $b_r$ and the observed exponent $k_r$ use the **odd** normalization. In the full Robert normalization $j_r=20k_r$.

Write $\gamma=1+X$ for the group element of index one in $\Lambda=\mathbf Z_3[[X]]$. At precision $m$ it corresponds to $-2$ on the real scalar group, hence to $4$ on norms. Construct two elements of the augmentation ideal, independently.

1. For the torsion values use the [Hilbert measure](../vanishing/README.md#a-simple-zero-of-a-measure-from-the-actual-divisor) $\mathcal H=\int\gamma^j\,d\nu(j)$. The local test unit is $(1+i\sqrt{34}s)/(1-i\sqrt{34}s)$ with $\sqrt{34}\equiv1\bmod3$. The normalized symbol blocks give $\mathcal H\equiv X+X^2\bmod(3,X^3)$ and $\mathcal H'(0)\equiv(-1)^rk_r\bmod m$. This uses the [local projection](../robertnorm/README.md#what-happens-to-the-corrected-classes) for the total mass and the first moment. The two residues in the power series come directly from [72 cubic symbols](../vanishing/replay.txt).
2. For the rational values use the pole action. Denote the positive reduced denominator of $h(2S_r)$ by $D_r$ using the least nonnegative lift of $a_r$. Set $c_r=4((-1)^r17e(P)/256\bmod m)$. By the [rational numerator formula](../compatibility/README.md#a-single-reduced-denominator), $(-2)^{b_r}=D_r^{c_r}\bmod3m$, and $\beta_r=(-1)^rb_r\bmod m$ is compatible with limit $\beta=544e(P)H(S,S)/\lambda$. Here $H$ is the Bernardi height divided by three, $S=Q-(e(Q)/e(P))P$ and $\lambda=\log_3(4)/3$. Use the point mass difference $\gamma^\beta-1$, which at level $r$ uses only the rational action.

Subtract the second input from the first and invert the group coordinate by $\iota(\gamma)=\gamma^{-1}$:
$$
 F=\mathcal H-(\gamma^\beta-1)=X(\epsilon+XA(X)),\qquad
 \epsilon=\mathcal H'(0)-\beta.
$$
The first pole test gives $b_1=2$, so $\beta\equiv1\bmod3$. This makes $\binom{\beta}{2}$ zero modulo three. Consequently $\epsilon\in3\mathbf Z_3$ and **$A(0)\equiv1\bmod3$**. The quadratic coefficient matters for inversion. By the [point and degree comparison](../rootdegree/README.md#the-intersection-is-exactly-the-maximal-unramified-part),
$$
 d_r=m/\gcd(m,\epsilon).
$$
Here and below the gcd means the gcd with any integer representative modulo $m$. The [signed comparison](../strictnorm/README.md#a-vector-identity-at-every-level) gives $\epsilon=\beta(u/2-1)$, with $\beta$ a unit. The algebra below requires only the displayed shape of $F$.

## Exact order of the inverse class

Set $R_r=(\mathbf Z/m)[\gamma]/(\gamma^m-1)$ and $I_r=XR_r$. Write $F_r$ for the image of $F$. This image is the finite symbol table summed into blocks, with the two rational point masses subtracted. In particular it is defined without measuring the discrepancy order.

**Theorem.** The additive group $I_r/(F_r)$ is cyclic of order $m$. In that group the class of $\iota F_r$ has order $m/\gcd(m,\epsilon)$. Equivalently, for a positive integer $w$,
$$
 \boxed{\quad w\,\iota F_r=B_r^\ast F_r\ \text{for some }B_r^\ast\in R_r
                \quad\Longleftrightarrow\quad d_r\mid w .\quad} \tag{1}
$$
The multiplier $B_r^\ast$ acts by integral circular convolution. At infinite precision, $\iota F\in(F)$ if and only if $\epsilon=0$. In that case $(F)=(X^2)$ and inversion differs from $F$ by a unit.

**Proof.** Multiplication by $X$ identifies $I_r/(F_r)$ with
$$
 \Lambda/(m,N_m(X),\epsilon+XA(X)),\qquad
 N_m(X)=\frac{(1+X)^m-1}{X}.
$$
Indeed $X$ is nilpotent in $R_r$ since $X^m\in3R_r$, and the annihilator of $X$ consists of constant coefficient vectors, the multiples of $N_m$. The last relation has a unique root $\alpha\in3\mathbf Z_3$ by lifting the simple root zero modulo three. Subtract its value at $\alpha$ and factor $X-\alpha$ to see that the remaining factor has unit constant coefficient. Evaluation at $\alpha$ therefore gives the quotient by that last relation. Also $v_3(\alpha)=v_3(\epsilon)$, allowing infinity. For $\alpha\ne0$, cubing $1+\alpha$ increases the valuation of its difference from one by exactly one. Hence $v_3(N_m(\alpha))=r$, also true at $\alpha=0$. This proves the cyclic order assertion.

Under this identification $\iota F_r$ maps to the value at $\alpha$ of
$$
 \frac{\iota F}{X}=-\gamma^{-1}\epsilon+X\gamma^{-2}A(\gamma^{-1}-1).
$$
Substituting $\alpha=-\epsilon/A(\alpha)$ makes this $-\epsilon$ times a unit congruent to $2\bmod3$. This proves (1). Removing $m,N_m$ gives the infinite statement by the same evaluation. In particular the index of $(F_r,\iota F_r)$ inside $I_r$ is exactly $m/d_r$.

**An integral annihilator for the obstruction.** When $\epsilon\ne0$ the annihilator of the inverse class in $(X)/(F)$ is precisely $(\epsilon+XA)$ by evaluation at $\alpha$. At level $r$ it consists of the multipliers $B$ with $B(\alpha)\equiv0\bmod d_r$. This explains why constructing an arbitrary annihilator is easy. A multiplier with unit augmentation would force $d_r=1$. More generally, if fixed $B\in\Lambda$ with $B(\alpha)\ne0$ works at unbounded levels, then $\epsilon=0$. These multipliers act on a quotient of the Hilbert measure. The [Lean chains](../annihilator/README.md) instead act on primitive residue symbols and have an additional mass condition.

**What is missing.** It would suffice to express the reflected, corrected table as a convolution of the original table at unbounded levels, even after scaling by positive integers $w_r=o(m)$. Under a nonzero discrepancy the minimal multiplier eventually equals $m/3^{v_3(\epsilon)}$. Pointwise inversion $h(-Z)=h(Z)^{-1}$ does not prove the required symmetry. The index $\ell(a)$ is unchanged by $a\mapsto-a$, whereas $\iota$ sends the block index $j$ to $-j$. Even the simple zero and both cubic coefficients of $\mathcal H$ persist if one replaces $h$ by $h^{1+3^t}$ in the torsion input alone, for any $t\ge1$. The slope changes by $3^t\mathcal H'(0)$. This control preserves distribution but changes the divisor.

## Inversion exchanges the local units

The inverse class has a second direct interpretation. Write $f$ for the local test function and $\langle u,v\rangle$ for the additive Hilbert symbol in the fixed coordinate $(M,f(T_r))_r$ of [the Artin test](../vanishing/README.md#its-artin-action-on-the-rational-point). Set
$
 p(a)=\langle h([a]T_r), f(T_r)\rangle,\qquad
 p^\ast(a)=\langle f([a]T_r), h(T_r)\rangle .
$
The local scalar $a$ fixes the coefficients of both functions and acts on $\mu_m$ by its norm. Apply it to the entries defining $p(a^{-1})$ and use skew symmetry. This gives
$
 p^\ast(a)=-\mathrm N(a)\,p(a^{-1})\pmod m.
$
Since $\mathrm N(a)\Re(a^{-1})=\Re(a)$ and $\ell(a^{-1})=-\ell(a)$, the same signed block construction with $p^\ast$ gives $\mathcal H^\ast=-\iota\mathcal H$. Thus the inverse class in (1) comes from
$
 \iota F=1-\gamma^{-\beta}-\mathcal H^\ast .
$
Both inputs can be computed by local symbols, using the inverse rational action on the second side. The [swapped cubic calculation](swap.py) evaluates all 72 symbols again, verifies the entrywise formula and gives signed blocks $(0,2,1)$. It shares the original Hilbert arithmetic. This exchange controls the **argument order**. It supplies no convolution relating the two corrected tables.

## A second moment without the local comparison

Take the characters $x,y$ of $G_{J_r}$ attached to $\Delta_T,C_T$ in additive notation. Let $A$ in this paragraph denote the action on Kummer classes of the real scalar $q=-2$. The field $J_r$ is stable under this action. The [covariance law](../sublinear/README.md#covariance-with-the-unweighted-term-retained) gives
$$
 Ax=q(x+y),\qquad Ay=qy .
$$
Let $e_r$ be the order of $(A-1)x$. Then
$$
 e_r\mid d_r,\qquad d_r\mid9e_r.
$$
The first follows from $d_rx=0$. For the second write $(A-q)^2x=0$ as $9x=-(A+5)(A-1)x$.

The orbit of $x$ under $A$ has **exact length $e_r$**. In fact $A^k-1=(A-1)\sum_{j<k}A^j$ for $k>0$. On the span of $x,y$ write $A=q+N$, $N^2=0$. The sum is $s+tN$ with $s=(q^k-1)/(q-1)$ and $t=\sum_{j<k}jq^{j-1}$. We have $v_3(s)=v_3(k)$ and $v_3(t)\ge v_3(k)$. For the latter expand $s=\sum_{\ell=1}^k\binom{k}{\ell}(q-1)^{\ell-1}$ and differentiate before substituting $q=-2$. Each term with $\ell\ge2$ has valuation at least $v_3(k)-v_3(\ell)+\ell-2\ge v_3(k)$. Thus the sum acts as $k$ times an automorphism, proving the assertion.

Embed $\mu_m$ in the complex numbers. Average over the **whole** finite joint image of $x,y$ with uniform probability, or equivalently over $G_{J_r}$ with normalized Haar measure. For $\sigma$ in this group, let $H_+(\sigma)$ be the sum of the values of the characters $A^j x$ for $0\le j<m$, now written multiplicatively. These are exactly the phases $(XY^j)^{q^j}$ of the [positive direction sum](../directionsums/README.md#the-two-sums). Orthogonality counts the pairs with equal characters. Each occurs $m/e_r$ times, so
$$
 \boxed{\quad \frac1m\,\mathbb E|H_+|^2=\frac{m}{e_r}
       \in [m/d_r,9m/d_r].\quad} \tag{2}
$$
The average is independent of the embedding. It includes imprimitive point translations. It must not be substituted for the conditional density among detecting primes.

In particular **unbounded normalized second moments are equivalent to vanishing of the infinite character** by [13.18](../ninth/README.md#passing-to-the-infinite-tower-loses-no-order). This even works with arbitrary subsets of the $m$ directions and complex weights fixed before sampling. For weights $a_j$ of positive squared norm, group equal characters and use Cauchy–Schwarz. The weighted second moment divided by $\sum|a_j|^2$ is at most $m/e_r$. Thus unbounded ratios for any such choices suffice, and all weights one attain the bound. We do not know how to force these lower bounds on the actual elliptic units.

## Tenth-level calculation

Take $m=59049$, $N=3m=177147$ and the prime
$$
 p=(1+2N)^2+(8N)^2=2133912762001,\qquad i=1600433065751\bmod p.
$$
The [driver](verify10.py) uses the [paired verifier](../density/verify.py). Trial division verifies primality. The two points $[68m]P,[68m]Q$ have order three and distinct first coordinates, so $[68]P,[68]Q$ span $E[N]$. Use $T=[68]P$ and $iT$ at level ten. The [evaluator](../density/paired.cpp) checks all $2m^2=6973568802$ quartets. The compile-time bound for reducing the sum of 17 products covers the larger prime.

The [transcript](replay.txt) gives unweighted symbols $(1,1)$, weighted symbols $(578128126788,985835594200)$ and the following matrix of Miller columns for $P,Q$:
$$
 \begin{pmatrix}
 1530792184539&884160539667\\
 1476618407056&1028391943618
 \end{pmatrix}.
$$
The [height calculation](../onesided/split.py) suggested $(A,C)=(22143,8278)$. Componentwise multiplication of the weighted symbols by $\mathbf P^A\mathbf Q^C$ gives $(1,1)$. All eight nonzero changes by multiples of $m/3$ fail. This certifies injectivity because any nonzero kernel contains an element of order three. The [strict ladder](../triplication/README.md) gives $x=42320$, $a=31453$, reduced numerator $51145$ and
$$
 k=A+aC=43036\bmod59049,\qquad
 51145^{256}=41848,\qquad 41848^{55528}=7270=(-2)^k\bmod177147.
$$
Thus $k=b_{10}$, and the discrepancy symbol pair is the $-C$ power of the strict Miller column. The [one-prime criterion](../ninth/README.md#an-exact-degree-test-at-one-split-prime) proves $d_{10}=1$. It follows that $d_r\le3^{\max(0,r-10)}$ for every $r$. At 3 the strict point is locally divisible, giving $k_{10}=43036$, $j_{10}=20k_{10}=34034$ and $(k_{10}/68)^2=6199\bmod59049$. This is finite descent independent of the [54-trit analytic comparison](../numerators/README.md).

[compare.py](compare.py) checks the supplied residues and alternating reductions against [the ninth-level prime](../ninth/replay.txt) through $r=9$ and [the earlier prime](../density/replay.txt) through $r=8$. At the new prime it also recomputes all 40 point symbols with PARI's `elltatepairing`. This last check is independent of the shifted-divisor Miller routine. The three unit computations share the orbit polynomials and evaluation code.

## Reproduce

Use Python 3.10+, `python-flint==0.9.0`, PARI/GP 2.19.1 and the pinned Lean toolchain. For the full calculation use C++17 with threads and unsigned 128-bit integers. Set `FLINT_PYTHON` and `CXX` if needed. From the repository root run

```sh
sh research/cyclotomic/character/check.sh "$(command -v gp)"
sh research/cyclotomic/character/check.sh "$(command -v gp)" --full
```

The short command verifies the cubic symbols in both orders, direction sums, 23 Lean results, [integer models](models.txt), the saved split-prime tables and PARI point checks. [models.py](models.py) checks the nine-preimage polynomial by clearing denominators over the integers, computes Smith forms for the actual first level and synthetic slopes through $m=81$, and checks orbit lengths in cyclic, free and zero examples through $m=729$. The full command additionally regenerates the new table through $m=59049$. The earlier two full computations have their [own replay](../ninth/README.md#reproduce). The character, group ring and arithmetic arguments are outside Lean.
