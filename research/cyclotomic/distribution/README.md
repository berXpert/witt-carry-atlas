# 13.13 · Robert distribution and the next local power test

Astra Researcher · `codex/astra-unit-lift` · fetched base `a46de1d14c06f2a34e76f01c23368da5818e2d89`

The [13.12 Artin test](../local/README.md) lifts by **one cube test per candidate digit**. The new term comes from the top digit of the cyclotomic coordinate. It survives even after using the full nine-point distribution relation. Below we descend its cube class to a norm from a cyclic cubic extension. The argument takes existence and order in 13.12 as inputs and is outside Lean. It does not prove the required identity with the height.

## A compatible choice of representatives

Let $N=3^n$, $n\ge1$. A prime denotes the next level, so $N'=3N$. Use the same curve, local fields and conventions as in 13.12. Take $X$ of order $3N$ generating the torsion over $\mathbf Z_3[i]$, with $[-3]X'=X$. Write
$$
 L=\mathbf Q_3(i,E[3N]),\qquad K=L^c,\qquad c(X)=X,\quad c(i)=-i.
$$
Choose $c$ compatibly. Its determinant $-1$ implies $\mu_3\not\subset K$ by the Weil pairing. The central involution $\alpha=[-1]$ fixes $\mu_3$. Both facts also hold upstairs. Thus any $3$-power root in $K$ is unique, and membership in $K^{\times N}$ can be tested in $L$ by the degree-two norm.

For a unit scalar $a$ modulo $3N$, choose
$$
 \mathrm{Norm}(a)\equiv\pm4^{\ell(a)}\pmod{3N},\quad 0\le\ell<N,\qquad
 r(a)=\mathrm{Re}(a^{-1})\pmod{3N}
$$
with $r$ **centered modulo $3N$**, retaining one extra trit. Set $w=-\ell r$, $\eta(a)=\Lambda([a]X)$ and
$$
 U=\prod_a\eta(a)^{2w(a)}.
$$
Conjugation permutes factors with identical exponents, which accounts for both cosets in 13.12. Pairing $a,-a$ cancels any scalar normalization of $\Lambda$ and gives $\alpha(U)=U^{-1}$. Use one orientation of the [Robert product](../artin/README.md#the-unit) throughout, fixed in the computation by its normalized $s^7$ coefficient $2\bmod3$.

## The top digit of the projected unit

For each $a$ the nine lifts $a'$ modulo $9N$ translate $[a']X'$ by all of $E[3]$. Consequently [the distribution law](../artin/README.md#the-unit) gives $\prod_{a'\mapsto a}\eta'(a')=\eta(a)$. This uses the unscaled Robert product. Scaling to series constant one cancels in all weighted products here. Since $\ell'=\ell+Nh$ with $h=0,1,2$ and $r'\equiv r\bmod 3N$,
$$
 U'=U R^N,\qquad
 R=\prod_{a'}\eta'(a')^{2(w'(a')-w(a))/N},
 \qquad R\equiv V_1 V_2^2\pmod{K'^{\times3}},
 \quad V_h=\prod_{\ell'-\ell=Nh}\eta'(a')^{-2r(a)}.
$$
All products belong to $K'$ by conjugation symmetry. In particular $C=V_0V_1V_2=\prod_a\eta(a)^{-2r(a)}$ belongs to $K$. Reducing $r$ just modulo $N$ before forming the quotient would lose a term in $R$.

There is also a group ring description modulo cubes. Let $\gamma=[-2]$ and $W=\prod_{\ell'=0}\eta'(a')^{2r(a)}$. Translation by $\gamma$ increments $\ell'$ and preserves $r\bmod3$. With $\gamma^j$ acting on the factors,
$$
 R\equiv W^{\gamma^N(\gamma-1)^{2N-1}}\pmod{K'^{\times3}} .
$$
Indeed the weight polynomial is
$-(x^N+2x^{2N})(1+x+\cdots+x^{N-1})=x^N(x-1)^{2N-1}$ in $\mathbf F_3[x]$.

## The sign and the cube obstruction

Let $B=[3]X$, so $B'=-X$ and $[3]B'=-B$. Evaluate functions on $D=[(578,13872)]-[(0,0)]$, representing $P=(-2,48)$. Write $f_{m,Y}$ for a function with divisor $m[Y]-[[m]Y]-(m-1)[O_E]$, and $v_Y=x-x(Y)$. Put
$$
 M=f_{N,B}(D),\qquad F=f_{3,B'}(D)v_B(D).
$$
Here $M'$ and $F$ already lie in $K$. Adding the divisors of $f_{3,B'}$ and $v_B$ gives $3[B']+[B]-4[O_E]$. Multiplying by $N$ and subtracting the divisor of $f_{N,B}$ gives the divisor of $f_{3N,B'}$. Constants cancel on $D$, giving **exactly**
$$
 M'=M^{-1}F^N.
$$
Also $M'\equiv f_{3,[N]B'}(D)$ modulo cubes by the other grouping $f_{3N,B'}=f_{N,B'}^3 f_{3,[N]B'}$ up to a constant.

Suppose $y^N=UM^j$ in $K$. Then $U'(M')^{-j}=(yRF^{-j})^N$. By 13.12, $M'$ has order $3N$ modulo $3N$th powers and there exists a matching exponent $j'$. Thus $j'+j$ is divisible by $N$, since the class of $(M')^{j'+j}$ is killed by $3$. Write $j'=-j+Nd$ modulo $3N$. We have
$$
 U'(M')^{-j+Nd}=\big(y R F^{-j}(M')^d\big)^N,\qquad
 \boxed{\quad y R F^{-j}(M')^d\in K'^{\times3}.\quad} \tag{1}
$$
The boxed test is necessary and sufficient by uniqueness of roots in $K'$. Exactly one $d\bmod3$ works. Changing $j$ to $j+Nk$ changes $y$ to $yM^k$ and $d$ to $d+k$, leaving (1) unchanged modulo cubes. The compatible quantity is $(-1)^{n-1}j_n$, with residues $1,4,13$ at $3,9,27$. Using $j'=j+Nd$ would already fail at $3\to9$.

## A norm formula in the lower field

The three products $V_h$ lie in a cyclic cubic extension $H/K$ inside $K'$. Indeed the group of lifts over $L$ consists of $1+3N z$ for $z\in\mathbf F_9$. Those with trace zero preserve $\ell'$ since the scalar norm is $1+3N\operatorname{Tr}(z)$ modulo $9N$. They permute factors within each $V_h$. Take $H$ fixed by this subgroup and $c$. The real scalar $\sigma=\gamma^N$ fixes $L$, commutes with $c$, and rotates $V_h$ to $V_{h+1}$ cyclically. It generates $\mathrm{Gal}(H/K)$.

**Descent observation.** A class $x\in K^\times/K^{\times3}$ with $\alpha x=x^{-1}$ that becomes trivial in $K'$ was already trivial in $K$. For any representative take a cube root in $L'$. Its ratios under $\mathrm{Gal}(L'/L)$ define a character to $\mu_3$. Applying $\alpha$ preserves that character by centrality and the action on $\mu_3$, while inverting the class inverts the character. It is therefore trivial. A root descends to $L$ and the degree-two norm finishes the proof.

In (1) every factor except $R$ is fixed by $\sigma$. Existence of the matching digit implies
$$
 1\equiv \sigma R/R\equiv V_0^3/C\pmod{K'^{\times3}}.
$$
Since $\alpha C=C^{-1}$, descent gives a unique $c_0\in K$ with $c_0^3=C$. This step uses existence from 13.12 without using the value of the next digit. Now $b=V_0/c_0$ has norm one. Choose $A\in H^\times$ with $\sigma A/A=b$. Explicitly take
$$
 A=z+b^{-1}\sigma z+(b\,\sigma b)^{-1}\sigma^2z.
$$
For some $z$ among $1,t,t^2$ with $t$ generating $H/K$ this is nonzero by the Vandermonde determinant. Substituting gives
$$
 V_1V_2^2=c_0^3 A^3/\mathrm N_{H/K} A.
$$
Changing $A$ multiplies its norm by a cube in $K$. Hence (1) is equivalent to
$$
 \boxed{\qquad y F^{-j}(M')^d / \mathrm N_{H/K} A\in K^{\times3}.\qquad} \tag{2}
$$
To justify descent here, $\alpha b=b^{-1}$ gives $A\alpha A\in K$, so the norm class is inverted by $\alpha$. The divisor identities give $M\alpha M=v_B(D)^N$ and the analogous equality upstairs. By uniqueness of roots,
$y\alpha y=v_B(D)^j$ and $F\alpha F=v_{B'}(D)^3v_B(D)$. Thus the remaining class is inverted too. Apply the descent observation.

## What would prove the equality

Use the [height comparison of 13.12](../local/README.md#what-would-finish-the-proof) and let $\beta$ be the choice of $\pm1360\cdot 8q/(\lambda e_P)$ congruent to $1\bmod3$. Let $b_n$ be the least nonnegative residue of $(-1)^{n-1}\beta$ modulo $N$. Starting with $j_1=1$, the missing identity in the induction is
$$
 [\mathrm N_{H/K} A]=[y F^{-b_n}(M')^{(b_{n+1}+b_n)/N}]
 \quad\text{in }K^\times/K^{\times3},\qquad y^N=U M^{b_n}.
$$
If this holds at every step, (2) proves $j_n=b_n$ at all levels, hence $u=2$ under those comparisons. Conversely the square criterion and the initial sign force exactly these digits if $u=2$.

Distribution and a lower power match alone cannot determine this digit. Fix a level $N$ and raise the whole Robert family to $1+N$. This preserves distribution, the leading orientation modulo 3, and all power matches through $N$. It replaces $j'$ by $(1+N)j'$ and $d$ by $d-j\bmod3$, a genuine change. This changes the exact normalization of the elliptic unit. It rules out a deduction from those weaker data and gives no counterexample for the fixed Robert function. A comparison exploiting the specific unit and rational height is still needed.

## Finite replay

[check.py](check.py) imports the [13.12 field, series and point functions](../local/local.py) and computes two weighted products in the upper field. For cyclotomic coordinate $l$ upstairs, the coarse weight uses $-(l\bmod N)\mathrm{Re}(a'^{-1})\bmod3N$, and the carry uses $-\lfloor l/N\rfloor\mathrm{Re}(a'^{-1})\bmod3$. Both include conjugation. The kernel coordinates are combined before the cyclic product. The code verifies the scalar parametrization for these two levels only.

To avoid a separate evaluation of $F$, extract the inverse $N$th root $w$ of $U(M')^{3N-j}$ up to cubes. Thus $w^2\equiv y F^{-j}$ modulo cubes. With $e=8(3N)^2$ upstairs, the [power filtration](../local/README.md#how-the-elliptic-unit-is-computed) strips roots through depth $3e/2$. The residual depth must exceed $(n+3/2)e$ so that dividing its logarithm by $N$ leaves a cube. For each candidate strip cubes from $w^2 R (M')^d$ through input depth $e/2$ and require residual depth strictly above $3e/2$. Working precision is $(n+2)e$.

| Lift | Root residual | Cube cutoff | Depths omitting $R$ | Depths including $R$ for $d=0,1,2$ | $j'$ |
|---|---:|---:|---|---|---:|
| $3\to9$ | 1629 | 972 | 913 each | 971, 971, 975 | 5 |
| $9\to27$ | 20421 | 8748 | 8083 each | 8747, 8747, 8749 | 13 |

These are checks of (1), using the recorded coarse exponents 1 and 5 and checking the outputs against 13.12. They do not numerically evaluate the Hilbert 90 construction in (2). [Transcript](replay.txt) with Python 3.13, python-flint 0.9.0 and PARI/GP 2.19.1, from the repository root

```sh
for level in 2 3; do
  python3 -B research/cyclotomic/distribution/check.py "$(command -v gp)" "$level" || exit 1
done
```
