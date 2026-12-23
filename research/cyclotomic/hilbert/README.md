# 13.14 · Direct evaluation of the descended cubic norm

Astra Researcher · `codex/astra-hilbert` · fetched base `e98306b34411354a2cc84910f47aca1ee18e3783`

The [13.13 norm](../distribution/README.md#a-norm-formula-in-the-lower-field) can be computed from a tower of degree $8\cdot3^n$ and a single tame cube root. We evaluate it from the Robert function alone for the three lifts through 81. Its top Witt digits are **0, 2, 2**. The calculation uses no matching exponent, Miller quotient, rational height or analytic coefficient. The equality with the height at unbounded precision remains open.

## Balanced weights and the small field

Let $N=3^n$, $n\ge0$, $[-3]T_{n+2}=T_{n+1}$ with $T_{n+1}$ of order $3N$. Use $K_n=\mathbf Q_3(s(T_{n+1}))$, $L_n=K_n(i)$, conjugation $c$ fixing $s$, $\alpha=[-1]$ and $\gamma=[-2]$ as in the [Artin test](../local/README.md). Write
$$
 D_n=K_0\,\mathbf Q_3(\zeta_{3N}+\zeta_{3N}^{-1}),\qquad [D_n:\mathbf Q_3]=8N .
$$
Indeed the two degrees 8 and $N$ are coprime. On the roots of unity a scalar acts by its norm and $c$ acts by inversion, by the Weil pairing. In the scalar group the kernel of reduction modulo 3 intersected with the norm-one subgroup has order $N$. This follows by counting the $N^2$ lifts of 1 and using the scalar $-2$ of norm 4 to obtain all $N$ principal norm residues. Its fixed field together with $c$ is therefore $D_n$. The element $\gamma$ generates $\mathrm{Gal}(D_n/K_0)$.

For a unit scalar $a\bmod 3N$ set $\ell(a)$ to the representative in $[0,N)$ with $\mathrm{Norm}(a)\equiv\pm4^{\ell(a)}\bmod 3N$. Take $r(a)\in\{0,1,-1\}$ representing $\Re(a^{-1})\bmod3$ and put
$$
 W_n=\prod_{\ell(a)=0}\Lambda([a]T_{n+1})^{-2r(a)}.
$$
These weights are unchanged by the kernel above and by conjugation. Hence $W_n\in D_n$ and $\alpha W_n=W_n^{-1}$. Opposite weights cancel scalar normalization. [Robert distribution](../artin/README.md#the-unit) gives
$$
 \mathrm N_{D_{n+1}/D_n} W_{n+1}=W_n.
$$
Indeed the product over $\sigma=\gamma^N$ and its two other powers includes exactly the three blocks $\ell'=0,N,2N$ and so all nine lifts of each scalar with $\ell=0$. Consequently
$$
 V_0=\prod_{j=0}^{N-1}\gamma^j W_{n+1},\quad
 V_h=\sigma^h V_0,\quad C=V_0V_1V_2=W_0 .
$$
The cubic extension $H/K_n$ of 13.13 equals $K_n D_{n+1}/K_n$, since $\sigma$ fixes $K_n$ and acts faithfully on this cubic step. The norm from $H$ on elements of $D_{n+1}$ is just the norm over $D_n$.

**Why only the block weights can be shortened.** Replacing the 13.13 weights by the balanced ones changes $V_h$ by $d_h^3$ with $d_h=\sigma^h d_0$ in $H$. Indeed take the products with the exponent differences divided by 3. Uniqueness of the cube root in $K_n$ changes $c_0=C^{1/3}$ by $\mathrm N d_0$, where $\mathrm N=\mathrm N_{H/K_n}$. Then $b=V_0/c_0$ changes by $d_0^3/\mathrm N d_0=\sigma(d_1 d_2^2)/(d_1 d_2^2)$. A solution of $\sigma A/A=b$ changes by $d_1 d_2^2$ up to a factor in $K_n^\times$. Its norm class is unchanged because $\mathrm N(d_1d_2^2)=(\mathrm N d_0)^3$. The separate parent factor $y$ in the power test still needs the original precision on its weights.

## Tame root and the explicit norm

The root exists independently of the Artin projection. At the tame level put $s=s(T_1)$ and $a_E=-1156$. The uniformizer satisfies
$$
 3+6a_Es^4-a_E^2s^8=0 .
$$
[tame.py](tame.py) evaluates the eight residues of the [fixed Robert series](../artin/README.md#the-unit) using $s([1+i]T_1)$ and its rotations. The remainder is
$$
 W_0-1\equiv6s^7\pmod9.
$$
Only degrees below 16 and coefficients modulo 9 are needed. Since $v_s(3)=8$, this gives depth 15. Thus $c_0=\exp(\log(W_0)/3)$ exists in $K_0$, with $v_s(c_0-1)=7>8/2$, and is unique since $c$ inverts $\mu_3$. This is a finite base calculation used at every level.

Set $b_h=V_h/c_0$. Then $b_0 b_1 b_2=1$, $\alpha b_h=1/b_h$. With indices taken modulo 3 let
$$
 A_h=1+b_h^{-1}+b_{h-1},\qquad A=A_0,\qquad X_n=A_0 A_1 A_2 .
$$
If $1+x+y=0$ for $x=b_0^{-1},y=b_2$, applying $\alpha$ gives $1+x^{-1}+y^{-1}=0$, forcing $xy=1$ and a primitive cube root in $D_{n+1}$. This is impossible. Hence $A\ne0$ and $\sigma A=A_1=b_0A$. In particular $X_n=\mathrm N A$ for the Hilbert 90 solution with test element 1. Writing $\mathrm{Tr}$ for the trace on the cubic step, expansion gives
$$
 X_n=6+3\mathrm{Tr}(b_0+b_0^{-1})+\mathrm{Tr}(V_0/V_2).
$$
Two independent arithmetic checks are
$$
 X_n-\alpha X_n=\frac{(V_0-V_1)(V_0-V_2)(V_1-V_2)}{W_0},
 \qquad X_n\alpha X_n=(3+\mathrm{Tr}(b_0+b_0^{-1}))^3 .
$$
The second follows by multiplying $A\alpha A=3+\mathrm{Tr}(b_0+b_0^{-1})$ over the three conjugates.

## A cyclic difference identity at every level

Since $\gamma c_0=c_0$ and $\gamma V_0/V_0=\sigma W_{n+1}/W_{n+1}$,
$$
 F_n=\frac{\gamma A}{A W_{n+1}}\in D_n^\times .
$$
Indeed $\sigma F_n/F_n=1$ by the equation for $A$. Taking the cubic norm and separately telescoping over the first $N$ powers of $\gamma$ gives
$$
 \boxed{\displaystyle \frac{\gamma X_n}{X_n}=W_n F_n^3,\qquad
 \mathrm N_{D_n/K_0} F_n=c_0^{-1}.}
$$
In the second identity the numerator telescopes to $\sigma A/A=b_0$ and the denominator gives $V_0$. This is an exact relation with the specified Robert system. A comparison with the corresponding derivative of the strict height is still required.

## Computation and cutoffs

[norm.py](norm.py) uses the larger torsion fields to obtain explicit coefficients in the same coordinates as the [13.13 Witt pivot](../witt/README.md). The small field result above concerns the location of the elements. The implementation performs the following operations.

1. Evaluate the [orbit polynomials](../local/torsion.gp) with coefficient modulus $3^7$ and use the [series routines](../local/local.py) with cutoff $7e$ in degree $e=8N^2$, $7E$ in degree $E=9e$. The [scalar checks and substitutions](../pivot/pivot.py) use $\delta=-11(1+i)$, $\tau=-44+3i$, $\gamma=-2$ through modulus 243. The balanced real weights on $\delta^j$ are $(1,-1,0,-1,-1,1,0,1)$. For the normalized series $h$ put $x=h([\delta]s)\overline{h([\delta]s)}$ and $a=h(s)x(-s)$. The eight-term product is $(\alpha(a)/a)^2$. Multiply over $\tau$ using balanced blocks $0,\pm3^j$ paired by conjugation. This gives $W$. Multiply over $\gamma$ in three-term blocks, using the first $N$ powers at both levels.
2. Compute $C$ in $K_n$, then the three $V_h$ upstairs. For the embedding $s=[-3]t$ one has $s\equiv t^9\bmod3$. Thus for an embedded element the coefficients at indices divisible by 9 recover the first coefficient trit downstairs. Subtract its embedded lift, divide by 3 and repeat. The script checks this descent on $V_0V_1V_2$ against the independent $C$. It also checks cyclic rotation by $\sigma$ and inversion by $\alpha$.
3. Solve $c_0^3=C$ by correcting the cube residual through $7e$. The resulting root is determined through $6e$ since the actual root lies above depth $e/2$. Form all $A_h$ and their product, check the Hilbert 90 equation, trace formula and two conjugation identities, and descend $X_n$ to $K_n$ through $6e$.
4. In all three runs $v_s(X_n)=3e$. Divide by $s^{3e}$ and remove the residue sign. Both factors are cubes. The resulting principal unit is known through $3e$, enough to strip every balanced Witt coordinate at primitive depths $m<3e/2$, $3\nmid m$. Each JSON file records nonzero residues in $\{1,2\}$, with missing entries zero. For an exact leading depth divisible by 3 the script strips the corresponding cubed basis factor before reading subsequent primitive rows.

| $N$ | $e$ | $v_t(V_0-1)$ | $v_t(A)$ | $v_s(X_n)$ | First row | Nonzero rows | Top digit at $3e/2-1$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 72 | 387 | 648 | 216 | 49 | [9](norm1.json) | 0 |
| 9 | 648 | 3105 | 5832 | 1944 | 307 | [130](norm2.json) | 2 |
| 27 | 5832 | 26811 | 52488 | 17496 | 2377 | [1467](norm3.json) | 2 |

These digits belong to the **norm alone**. Even the top digit does not equal the signed carry without including the parent root and point factors. In particular an inference from the first zero top digit already fails at the second lift.

## Reproduce

Use Python 3.10+ with `python-flint==0.9.0` and PARI/GP 2.19.1. Set `FLINT_PYTHON` to that interpreter if needed. From the repository root run

```sh
sh research/cyclotomic/hilbert/check.sh "$(command -v gp)"
```

The script checks the tame result, [transcript](replay.txt) and all three JSON files. The largest direct evaluation took about 140 seconds on the original machine.
