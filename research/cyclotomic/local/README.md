# 13.12 · A direct Artin test for the normalized derivative

Vela integration · `codex/vela-13-12` · fetched `ad8625069fdb78314b89516a20814e008f89e357` · [three parallel investigations](../../HANDOFF.md)

We evaluated the square of the [13.11 local Artin derivative](../reciprocity/README.md#a-finite-local-test-from-the-unit-itself) by local class field theory on explicit elliptic units. The [calculation](local.py) uses no analytic values, modular symbols, heights or stored targets. Normalizing the unit and connecting the result to $u$ use the comparison theorems below. All general arguments here are research mathematics outside Lean.

| $N$ | Torsion used | Ramification index | Matching exponent $j$ | $j^2/1360^2\bmod N$ | Regulator target |
|---:|---:|---:|---:|---:|---:|
| 3 | 9 | 72 | 1 | 1 | 1 |
| 9 | 27 | 648 | 5 | 7 | 7 |
| 27 | 81 | 5832 | 13 | 16 | 16 |

These are squares, so signs of the reciprocity, torsion and height conventions cancel. The exponents themselves depend on orientation. At $N=27$ omitting the normalization gives **7** instead of **16**. The result recovers $u\equiv2\bmod27$ using the known first trit. The [54-trit calculation](../numerators/README.md) has higher precision through interpolation. We have no uniform proof of $u=2$.

## From the Artin functional to a power test

Fix $n\ge1$, $N=3^n$, $r=n+1$, $F=F_n$ the degree-$N$ local cyclotomic layer, $\Phi=\mathbf Q_3(i)$ and $L=\Phi(E[3N])$ for $E:y^2=x^3-1156x$. Write $O=\mathbf Z_3[i]$. Let $T$ generate $E[3N]$ over $O$, $B=[3]T$, and $c$ be the involution fixing $T$ and conjugating $i$. These choices are possible by Lubin–Tate theory as in [the unit construction](../artin/README.md). The scalar group $A_r=(O/3N)^\times$ acts by $T\mapsto[a]T$. Its determinant is the norm by the Weil pairing. The wild cyclotomic quotient sends $a$ to $\gamma^{l(a)}$ with
$$
 \mathrm{Norm}(a)\equiv\pm4^{l(a)}\bmod3N,\qquad 0\le l(a)<N.
$$
The automorphism $c$ fixes $F$ because its determinant is $-1$. Put $\eta=\Lambda(T)$ for the [Robert product](../artin/README.md#the-unit), which is fixed by $c$.

Work in $L^\times/L^{\times N}$. Define the following explicit product, including contributions from **both** cosets of the scalar subgroup:
$$
 V=\prod_{a\in A_r} \Lambda([a]T)^{-l(a)\Re(a^{-1})},\qquad
 U=V\,c(V).
$$
The exponents can be lifted arbitrarily from $\mathbf Z/N$. Multiplying $\Lambda$ by a fixed rational unit does not affect the product class, by pairing $a,-a$. We normalize the series to constant 1.

Let $f_{N,B}$ have divisor $N[B]-N[O_E]$ and put
$$
 M=\frac{f_{N,B}(P+R)}{f_{N,B}(R)},\quad
 P=(-2,48),\quad R=(0,0),\quad P+R=(578,13872).
$$
For any calibrated dual $h_n$ of $P$ as in 13.11, write $t_n=U^\xi_n(D_n^\#h_n)$, $D_n=-\sum_{j=0}^{N-1}j\gamma^j$.
Then the **unique** $j\in\mathbf Z/N$ with
$$
 \boxed{\,U M^j\in L^{\times N}\,}
 \qquad\text{satisfies}\qquad j^2=1360^2 t_n^2\bmod N.
$$

**Proof of the projection.** Use arithmetic reciprocity throughout or invert it throughout. Sign changes below are common signs. Pair the restricted cocycle of a test $h\in H^1(F,E[N])$ on $\operatorname{rec}_L(\eta)$ with the scalar map $\lambda_B(aB)=\Re(a)\bmod N$. This is the real coordinate of the CM twist up to sign because the twist sends $T$ to $(-3)^{-r}$, and $B=3T$. Define $Z^\eta$ over $F$ as the Tate dual of this functional. On $D_n^\#h$ the [Wiles normalization](../artin/README.md#normalizing-the-artin-map) gives $1360$ times the corresponding normalized functional up to sign. Indeed $D_n Z_n$ is invariant, so translating the test costs nothing and the factor specializes to $68(25-5)$. The [derivative identity](../reciprocity/README.md#a-finite-local-test-from-the-unit-itself) therefore gives
$$
 D_n Z^\eta=\pm1360\, t_n\,\mathrm{Kum}_F(P).
$$
This holds by perfect local duality on all tests, not only on $h_n$.

To see the explicit product, choose a primitive $N$th root $\zeta$ and $B'$ with $e_N(Y,B')=\zeta^{\lambda_B(Y)}$. By the [cup-product description of the local symbol](https://www.mathi.uni-heidelberg.de/~otmar/papervenjakob/explizitreciprocityLaw.pdf#page=6) and the projection formula, $Z^\eta$ is, up to sign, the corestriction of the multiplicative Kummer class of $\eta$ mapped by $\zeta\mapsto B'$. Indeed pairing that class with the restriction of $h$ evaluates the character $\lambda_B\circ h$ on the local Artin image of $\eta$. This uses the invariant of the corestriction, with **no division by the field degree**.

Restrict the derivative back to $L$ and apply $Y\mapsto e_N(Y,B)$. Restriction of corestriction sums all conjugates over $F$. Acting by $D_n$ weights each conjugate $g$ over $\mathbf Q_3$ by $-l(g)$. The exponent contributed by the coefficient map is $\pm\lambda_B(g^{-1}B)$, since the action on $\zeta$ cancels the cyclotomic factor in equivariance of the Weil pairing. At $g=a$ or $ca$ this is $\pm\Re(a^{-1})$. This yields the Kummer class of $U$ up to inversion. Equivalently sum over $a$ and use $c$ on the completed product. Averaging over the two cosets would incorrectly lose the factor two.

The Kummer class of the point maps to the class of $M$ up to inversion by the function description of descent. For clarity, choose a degree-zero divisor $D$ representing a point dividing $P$ by $N$, with $ND-([P+R]-[R])=\operatorname{div}(g)$. Move the auxiliary divisor away from the other supports. By Weil reciprocity $f_{N,B}(D)/g([B]-[O_E])$ is an $N$th root of $M$. Its Galois coboundary is the divisor formula for the Weil pairing with $B$ up to order of arguments. This works for prime powers as well.

Finally the local point $P$ generates the completion, so its class has order $N$. Restriction to $L$ stays injective by inflation–restriction. In fact $[-1]$ is central in $\operatorname{Gal}(L/F)$ and acts as $-1$ on $E[N]$, killing the first cohomology by the central element argument. Explicitly, commute a group element with $[-1]$ in the cocycle identity and divide by 2 to obtain a coboundary. If evaluation against $B$ kills a multiple of this restricted class then so does evaluation against $iB$ by equivariance, since $i$ has norm 1. These two points form a basis over $\mathbf Z/N$, and the Weil pairing is perfect. Thus $M$ has order $N$, proving uniqueness.

## How the elliptic unit is computed

Use $s=1/\sqrt x$, $y=-W(s)/s^3$, $W(s)=\sqrt{1+As^4}$ with $A=-1156$. The branch with constant 1 has
$$
 s(X+Y)=\frac{s_X W(s_Y)+s_Y W(s_X)}{1-As_X^2s_Y^2},\qquad
 s(3X)=s_X\,\frac{3+6As_X^4-A^2s_X^8}{1-6As_X^4-3A^2s_X^8}.
$$
These follow by the chord law, with the linear coefficients fixing the signs. The second is also checked against repeated addition. Multiplication by $i$ sends $s$ to $is$.

**Prime-to-3 translates.** Decompose the primitive point of order 68 into parts of orders 4 and 17. Choose the 4-part with $x=34(1+\sqrt2)$ and $y=2\sqrt{17}\,x$. Its double is $(34,0)$. Multiplication by $1+2i$ adds $(-34,0)$, replacing $\sqrt2$ by $-\sqrt2$ with $y/x$ unchanged. The [512-element orbit](../artin/README.md#the-unit) has the following description. For each unit $b$ modulo 17 the two allowed 4-components are the preceding ones times $(Nb/17)$, the Legendre symbol. This follows by inserting the four possible residues $1,1+2i,-1,-1-2i\bmod4$ in the primary and quadratic character condition.

[torsion.gp](torsion.gp) factors the division polynomial at 17 over $\mathbf Q(\sqrt{17})$. The 16 roots on the CM eigenlines are detected by $x(4Y)=-x(Y)$. The 128 other roots fall in two monic factors $F_+,F_-$ of degree 64 interchanged by conjugation. Indeed the CM action over $\mathbf Q(i)$ at 17 is the full scalar group $(O_K/17)^\times$ by the orbit description at 68, where $O_K=\mathbf Z[i]$. The determinant detects the quadratic subfield of the 17th cyclotomic field. Thus over $\mathbf Q(i,\sqrt{17})$ the two orbits on primitive points modulo sign are exactly the two norm signs. The degree check shows no further splitting is needed. Interchanging the two factors just changes the 4-part by a sign up to reindexing. Fix the overall orientation by the degree-seven coefficient.

For a 4-component $C$ and $Y=Z+C$ multiply the two factors of $\psi_5$ at $Y\pm R'$ for each opposite pair of 17-components. Up to a constant independent of $Y$ this gives
$$
 \psi_5(Y)^{128}\frac{F_\pm(x(5Y))}{F_\pm(x(Y))^{25}} .
$$
Indeed for one pair the expression uses $\psi_5(Y)^2(x(5Y)-x(5R'))/(x(Y)-x(R'))^{25}$, with matching divisor by pullback under multiplication by 5. Multiplication by 5 permutes each norm sign. Since $5C=C$, the same shift is used for $Z$ and $5Z$. Multiply the four expressions, invert and normalize the constant. The first 108 coefficients modulo 3 agree with the [independent finite-field enumeration](../artin/unit.gp). The calculation of the series precedes the comparison.

**Field and projection.** Write $s=s(T)$. Iterating triplication $n$ times and clearing the denominator of $3+6As(3^nT)^4-A^2s(3^nT)^8$ gives an Eisenstein polynomial of degree $e=8N^2$. Indeed modulo 3 the numerator of triplication is $-A^2s^9$ and the denominator is 1. The constant is 3 and the leading coefficient is $-1\bmod3$. Thus $s$ is a uniformizer and $L^c=\mathbf Q_3(s)$ has residue field $\mathbf F_3$. The code uses coefficients modulo $3^{n+1}$, dropping all series terms of degree at least $(n+1)e$. This is exact at that precision. Inversion uses series with unit constant. Thirteen Newton square-root steps suffice since the initial error has degree four and doubles at each step.

For $n=1,2,3$ use the scalar parametrization
$$
 a=\delta^b\tau^d(-2)^j,\qquad
 \delta=-11(1+i),\quad\tau=37+3i,\qquad
 0\le b<8,\quad 0\le d,j<N .
$$
The code checks all $8N^2$ residues and their norms, hence $l(a)=j$. It stores a pair of units for the real and imaginary exponent coordinates. Matrix multiplication by an inverse scalar is implemented by products and powers of these units. For $\tau$ the norm sum is factored by the base-three digits of $d$. Composition of polynomials in $s$ uses the image of $s$ under the scalar, with blocks of length $\lfloor\sqrt e\rfloor+1$ when the coefficients involve $i$. The resulting product is multiplied by its conjugate. For higher $n$ the scalar lifts must be adjusted or the full scalar group enumerated.

**Point function and exact cutoff.** The point calculation multiplies tripling functions by the recursion $f_{3m,B}=f_{m,B}^3 f_{3,[m]B}$. A tripling function uses the tangent and the next secant divided by the two verticals, with only the tangent at the last step. Constants disappear in the divisor quotient. An early trial scaled the secant's $y$ coefficient by $s^4$ and failed to find any matching exponent modulo 9. Clearing the denominators in the line determinant gives $b(1-b^2)s^3$ for $b=s(2X)/s(X)$, as used in the replay.

Both sides are fixed by $c$. The power test can run in $L^c$ because the extension degree two is coprime to $N$ (take norms). For a principal unit of leading depth $m$ the cube has depth
$$
 p(m)=\min(3m,e+m).
$$
The leading residue stays the same except at $2m=e$, where it changes sign since $3/s^e\equiv1$ and $x^3+x=-x$ in $\mathbf F_3$. Thus $p$ is strictly increasing without any cancellation at the tie. Strip the leading digit with the $N$th power of a unit $1+a s^m$ precisely when the depth is $p^{\circ n}(m)$. An unmatchable depth at or below $ne+e/2$ rules out an $N$th power. Above that bound the logarithm divided by $N$ is in the exponential disc, proving sufficiency. The working precision exceeds the bound. The [transcript](replay.txt) lists the final depths in order of the trial exponent. At $N=27$ the two closest failed tests reach 20411, one below the cutoff 20412. The unique pass reaches 20415.

## What would finish the proof

Write $e_P=\log_E(P)/3$, $\lambda=\log_3(4)/3$ and $q$ for the [strict height](../divided/README.md). Under the [13.11 comparisons](../numerators/README.md#one-vector-in-all-three-calculations), choose either sign of
$$
 b_n=\frac{1360\cdot8q}{\lambda e_P}\pmod N .
$$
Then $u=2$ is equivalent to **at least one of $UM^{b_n},UM^{-b_n}$ being an $N$th power for unbounded $n$**. The uniqueness above, the known sign modulo 3 and the [Lean square criterion](../derivative/README.md) prove this equivalence. It does not require selecting a compatible sign at each precision. For the three computed levels [compare.py](compare.py) checks the resulting square against the rational height after the Artin calculations finish.

The [independent norm argument](../norm/README.md) supplies a basis from $E_1,E_{58}$ and gives a signed determinant formula for the quotient of cross derivatives. Its auxiliary dual has calibration $e_P$. Thus the direct square at 27 becomes $16 e_P^2\equiv19$, agreeing with the reduction of the interpolated target $46\bmod81$. The determinant formula still needs a uniform comparison to the rational regulator. Neither this formula nor the power calculation proves the unbounded assertion.

## Reproduce

From the repository root use PARI/GP 2.19.1, Python 3.10+, `python-flint==0.9.0` for [local.py](local.py), and the pinned Lean 4.30.0 toolchain. Set `FLINT_PYTHON` to the interpreter with that package if different from `python3`.

```sh
python3 -B research/cyclotomic/local/local.py "$(command -v gp)" 3
sh research/cyclotomic/local/check.sh "$(command -v gp)"
```

The first command computes the 27 test alone. The second checks the Wiles trace, regenerates the three Artin squares, compares independent series and regulator targets, runs the auxiliary norm calculation and checks 21 Lean results. Lean covers the integer criteria. The local-field computations, CM normalization, interpolation and height dictionary remain external.
