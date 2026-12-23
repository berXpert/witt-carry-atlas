# 13.14 · A cubic equation for the descended norm

Astra Lean · `codex/lean-13-14` · fetched base `e98306b34411354a2cc84910f47aca1ee18e3783`

[Descent.lean](Descent.lean) checks the field identities behind the [cyclic norm descent](../distribution/README.md#a-norm-formula-in-the-lower-field), then gives an all-level condition for the arithmetic comparison. A single cubic in the lower field recovers a distinguished norm from the **ordered raw blocks**, without first extracting their common cube root. The proof uses exact field equalities. Computing roots to finite precision requires separate error bounds.

## The constant test vector works

Use $H/K$, $\sigma$, $\alpha$, $V_i$, $C$ and $c_0^3=C$ from 13.13. Set
$$
 x=V_0/c_0,\quad y=V_1/c_0,\quad z=V_2/c_0,\qquad xyz=1 .
$$
The three entries cycle under $\sigma$ and invert under $\alpha$. For the Hilbert 90 sum choose the test vector 1. Then
$$
 A=1+yz+z,\quad \sigma A=xA,\quad \sigma^2 A=xyA.
$$
This choice always works here. If $A=0$, multiplication by $xy$ gives $1+y+xy=0$. Inversion of the orbit by $\alpha$ gives $1+x+xy=0$. Thus $x=y$ and $1+x+x^2=0$, impossible since $H$ has characteristic zero and no nontrivial cube roots of unity. See `cycle` and `regular`. The hypotheses used by Lean are the orbit product, preservation of vanishing by inversion, absence of nontrivial cube roots of unity and $3\ne0$.

Let $\nu=A\,\sigma A\,\sigma^2 A$. Then
$$
 V_1 V_2^2 \nu = (c_0 A)^3 .
$$
This is `norm_quotient`. For another solution the norm changes by the cube of the solution ratio, which is $\sigma$-fixed by the common transformation rule. The algebra is `change_solution`. The distinguished value below uses exactly the constant test vector.

## Recovering the norm in the lower field

Write $S=x+y+z$, $T=xy+yz+zx$, $P=ST$, $D=(y-x)(z-y)(x-z)$ and $Q=3+S+T$. The two inputs are invariant under cyclic rotation and are available **before** normalization by $c_0$,
$$
 P=\frac{(V_0+V_1+V_2)(V_0V_1+V_1V_2+V_2V_0)}{C},\qquad
 D=\frac{(V_1-V_0)(V_2-V_1)(V_0-V_2)}{C}.
$$
By `unscaled`, `orbit_norm`, `reciprocal_norm`, `norm_product` and `norm_sum_diff`,
$$
\begin{aligned}
 \nu &= 6+3(S+T)+x^2y+y^2z+z^2x,\\
 \alpha\nu &= \nu(x,z,y),\\
 \nu\,\alpha\nu &= Q^3,\qquad \nu-\alpha\nu=D,\qquad
 \nu+\alpha\nu=6Q+P-9 .
\end{aligned}
$$
In particular $Q=A\alpha A\ne0$ and we obtain
$$
 \boxed{\ (6Q+P-9)^2-D^2=4Q^3,\qquad 2\nu=6Q+P-9+D.\ }
$$

**Uniqueness.** There is exactly one nonzero root of this cubic in $K$. The argument in `unique_resolvent` even allows a competing root in $H$. For a distinct root $3+u$, subtract the two equations and divide by the difference. With $v=S+T$ the result is
$$
 (2u+v)^2=-3(S-T)^2.
$$
If $S\ne T$, the ratio gives a square root of $-3$, hence a primitive cube root of unity, contradicting the field hypothesis. Otherwise $(x-1)(y-1)(z-1)=0$ and cyclicity forces $x=y=z=1$. Here $Q=9$ and the only other root is zero. The nonzero qualification is essential. This argument uses the existence of the normalized orbit supplied by 13.13, even though $P,D$ themselves use no $c_0$.

The signed difference $D$ fixes the orientation. Put $L=6Q+P-9$. The quotient $((L+D)/(L-D))^2$ represents the same cube class as $\nu$, since it equals $\nu(Q/\alpha\nu)^3$ by `norm_class`. Reversing the orbit keeps $P,Q$ and negates $D$. This exchanges $\nu$ with $\alpha\nu$, inverting its class. The discriminant $D^2$ alone omits this choice.

## Descent and the height digit

Theorem `cube_transfer` removes a correction $R$ in a cube test when $R\nu$ is a known nonzero cube. Descent across fields needs a separate argument. In the ambient field of 13.13 let $w^3$ be fixed by an action $g$, with $\alpha(w^3)w^3=v^3$ and $v$ fixed by $g$. Assume $g,\alpha$ fix cube roots of unity and commute at $w$. The ratios $t=g(w)/w$ and $r=\alpha(w)w/v$ are cube roots of unity. Applying $g$ to the latter relation gives $t^2=1$, hence $g(w)=w$. Theorem `descend` formalizes this for each $g$ with nonzero $w,v$. In the application take $g\in\operatorname{Gal}(L'/L)$ and a root in $K'$, already fixed by conjugation. The identification of the fixed field with $K$ and the existence of the input root are external.

Write $N=3^n$, $s=(-1)^n$, $j'= -j+Nd$, and $Y^N=UM^j$. Let $\rho(X)=\ell_n((X/\alpha X)^2)$, with $\ell_n$ the [top Witt row](../witt/README.md). This gives an additive coordinate modulo 3 on all nonzero lower-field elements since the squared ratio is principal. For a principal unit inverted by $\alpha$ modulo cubes, $\rho$ agrees with $\ell_n$. The descended relation is
$$
 Y = \nu F^j M^d \pmod{K^{\times3}} .
$$
Use nonnegative representatives of $j,d$. Given this relation and the Miller pivot $\rho(M)\equiv s$, `read_carry` yields
$$
 r-h\equiv ds\pmod3,\qquad r=\rho(Y)-j\rho(F),\quad h=\rho(\nu).
$$
The row in Lean is any integer lift additive modulo 3. Its arithmetic identification is an input.

Now take lifts $a$ of $1360\cdot8q$ and $b$ of $\lambda e_P$ for the [strict height comparison](../pivot/README.md#exact-target), writing $a'=a+Ng$, $b'=b+Nf$ and $bj-sa=Nk$. The next sign is $-s$. The exact criterion `calibrated` is
$$
 \boxed{\ 3N\mid b'j'+sa' \quad\Longleftrightarrow\quad
 3\mid -k-fj+s\big(g+b(r-h)\big).\ }
$$
In particular the old quotient $k$ survives, and the denominator lift contributes $-fj$. Theorem `all_levels` proves that with the base match, the sequence of height matches is equivalent to this digit condition at every successful parent. Its index starts at zero for modulus 3. Theorem `orientation` shows that both choices $\pm h$ can satisfy the digit condition with the same other data only if $h\equiv0\bmod3$, since $b$ is a unit.

The cubic determines the norm once the ordered blocks are known. Proving the boxed divisibility for the actual blocks and rational heights at every level remains open. Under the comparisons of 13.12–13.13 that divisibility would imply $u=2$. No finite precision bound or elliptic-curve computation is assumed to establish the abstract field and integer identities.

## Reproduce

From the repository root use Lean 4.30.0 with Std alone.

```sh
(cd lean && lean -DwarningAsError=true ../research/cyclotomic/descent/Descent.lean)
```

All 33 theorems report their axiom dependencies, contained in `propext`, `Classical.choice` and `Quot.sound`.
