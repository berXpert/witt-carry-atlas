# 13.9 · The common unit from finite symbols and rational denominators

Vela · branch `codex/vela-exact-unit` · published base `090bb26da61645a82955aaa117df5be81a965ad0`.

Using the [least-period conventions](../normalization/README.md) for $E:y^2=x^3-1156x$, write $u=A^+/R^+$ for the plus quotient. It is the common scalar under the [projective comparison](../precision/README.md). Two fresh calculations give

| Quantity | Residue | Modulus |
|---|---:|---:|
| $A^+$ | 47 | $3^7=2187$ |
| $A^-$ | 69 | $3^6=729$ |
| $R^+$ | 1117 | $3^7$ |
| $R^-$ | 399 | $3^7$ |
| $u$ | 2 | $3^7$ |

Indeed $2\cdot1117=2187+47$ and $2\cdot399=729+69$. The minus comparison loses one more trit for recovering the scalar because $v_3(R^-)=1$. The [replay](replay.txt) reads no earlier residues or tables and uses no PARI functions. The previously published digits were known to the author. These results extend the exact layer test from level 10 to 13. The earlier [24-trit GP comparison](../precision/README.md#testing-the-scalar-further) still goes farther numerically.

## A denominator formula with a precision bound

Put $P=(-2,48)$, $Q=(-16,120)$ and $D\in\{P,Q,P+Q\}$. Write $x_j=x(jD)$ and $e_j=\sqrt{\operatorname{den}(x_j)}$ with positive reduced denominator. Let $z=\log_E(D)$, $B=h_\eta(D)$ in the [Bernardi convention](../heights/README.md), and take $m=2\cdot3^t$ with $t\ge0$. Then
$$
\boxed{\;\frac B3\equiv\frac{\log_3(e_{3m}/(3e_m))}{12m^2},\qquad
       \frac{z^2}9\equiv\frac1{9m^2 x_m}\pmod{3^{2t+2}}.\;}
$$
Both approximations use rational $x$-coordinates alone. In particular no evaluation of a sigma series or selection of an elliptic logarithm sign is necessary.

To prove this, $2D$ reduces to infinity at 3 because the reduced group has exponent two. At 2 and 17 each component group has exponent two by the [local translation argument](../scalar/README.md#local-factors-from-the-equation). Hence the height formula applies at both multiples. Write $\tau=-x/y$ at $mD$ and $s=v_3(\tau)\ge t+1$, using the formal logarithm isometry. In the [formal expansions](../heights/README.md#global-denominator-and-local-series)
$$
 \frac{mz}{\tau}=1+O(3^{4s-1}),\qquad
 \log_3\!\frac{\sigma(mD)}{\tau}=O(3^{4s-1}).
$$
Here $O(3^r)$ denotes $3^r\mathbf Z_3$. The first correction coefficients at degree four are $2a/5$ and $5a/12$ respectively, where $a=-1156$. For each degree $d=4j\ge8$ the possible denominator loss is at most $2\lfloor\log_3(d+1)\rfloor$ trits. This is at most $d/2$ for $d\ge8$, so those terms have valuation at least $4s$. The same estimates hold at $3mD$ with $s$ increased by one.

Consequently $\log_3(\sigma(mD)/(mz))=O(3^{4s-1})$. Subtract the Bernardi formulas at $3mD$ and $mD$, weighted by their squared multiples, to obtain
$$
 4m^2 B=\log_3(e_{3m}/(3e_m))+O(3^{4s-1}).
$$
The division by $12m^2$ costs $1+2t$ trits, leaving at least $2t+2$. For the other congruence use $\tau^2=x_m^{-1}(1+a/x_m^2)^{-1}$, so the relative error is in $3^{4s-1}\mathbf Z_3$. Since $z^2/9$ is integral this is more than sufficient.

The script takes $t=3$. Duplication followed by triplications computes $x_{54}$ and $x_{162}$ from $-2,-16,2178/49$. Explicitly
$$
x(3D)=x-\frac{8(x^3+ax)(x^6+5ax^4-5a^2x^2-a^3)}{(3x^4+6ax^2-a^2)^2},
$$
by the chord and tangent law. The program verifies nonsingular reduction at both bad primes and uses $\log_3(v)=\tfrac12\log_3(v^2)$ for units. Working modulo $3^{14}$ before division leaves seven trits. The sum through degree 30 suffices since $j-v_3(j)\ge(j+1)/2$ for $j\ge31$.

For the three quadratic values $h=(B/3)(D)$ and $w=(z^2/9)(D)$ define
$$
 d(a,b,c)=ab-(c-a-b)^2/4,\quad Y=d(h),\quad J=Y-d(h+w).
$$
The replay gives $h=(546,1102,1254)$ and $w=(2173,1618,94)$, with $d(w)=0$ modulo $3^7$. By the [Frobenius coefficient argument](../heights/README.md#independent-frobenius-calculation),
$$
 c_F\equiv\frac{\binom{2i}i}{\binom{2j}j\,289^{j-i}},\qquad
 i=(9^3-1)/4,\quad j=3i+1,
$$
where the **ratio** is taken modulo $3^7$ after exact rational cancellation. For $F\omega=3c_F\eta$ and $L=\log_3(4)/3$ this gives
$$
 (Y,J,c_F,L)\equiv(824,277,1289,664),\qquad
 R=L^{-2}(2Y+6J/c_F,\ 2Y-2J/c_F).
$$
The two coordinates follow from the mixed determinant with the same normalization as in 13.6.

## Exact symbols through conductor 4,782,969

The [level-32 normalization and quadratic twist identity](../vela/README.md#exact-arithmetic-input) are common mathematical inputs. For a fresh computation the script uses $T_5=-2$ on the base curve, verifiable by counting its eight points over $\mathbf F_5$. It imposes reversal, conjugation, the triangular relation and the normalized path from infinity to zero together with this Hecke equation. A Farey neighbour with denominator at most half the original gives each edge recursively. The system has rank 48 modulo 101 and hence rank 48 over the rationals. The lifted entries in $[-2,2]$ satisfy **every equation over the integers**. This certifies uniqueness without a height assumption on the solution.

[moments.cpp](moments.cpp) uses nearest-integer continued fractions to sum the twisted paths. If $b=3^{n+1}$, the $j$th symbol is one quarter of the sum of the 64 signed normalized base paths ending at $4^j/b+v/136$ for $v\in(\mathbf Z/136)^\times$. Conjugation makes signs on the bottom row of an edge immaterial. The code reduces $4^j$ modulo $b$ using period one before forming that fraction. All layers $1\le n\le13$ use every $0\le j<3^n$, checking integral division, augmentation, Fricke reflection and the three-lift relations from level two on. For the binomial moments $M_i=\sum_j\binom ji\Theta_n[j]$ this gives $M_0=0$ and $3^n\mid M_1$. Set $k=\lfloor n/2\rfloor$. Then
$$
 A^{\mathrm{sign}(n)}\equiv(-1)^{k+1}M_2/3^k\pmod{3^{n-k}}
$$
with plus at odd $n$. Indeed the linear correction in the reciprocal of the opposite factors multiplies $M_1$ by an integer before division, so it disappears at precisely this precision. This uses the unreduced quotient and the [double-zero proof](../vela/README.md#why-the-double-zero-holds-at-all-levels). The output reports $M_2\bmod3^n$, with the exact divisibility test before the final reduction.

The maximum denominator is $136\cdot3^{14}$ and each starting numerator is below $272\cdot3^{14}<2^{31}$. Each new remainder has size at most half the previous divisor, so every path has at most 32 steps. Each row entry has absolute value at most $64\cdot32\cdot2/4=1024$. These bounds fit the sum and first moment in signed 64 bits and the second moment in signed 128 bits. Only bottom-row residues use unsigned wraparound, preserving them modulo 32.

## An exact target for the unit

We can express the missing information in terms of **one normalized elliptic unit**. Here $3$ is inert in $\mathbf Q(i)$, $E$ has CM by $\mathbf Z[i]$ over that field and good supersingular reduction with $a_3=0$. The setting of [Pollack–Rubin, §§1, 5 and 7](https://arxiv.org/pdf/math/0509604#page=14) includes this odd prime. Their Theorem 7.3 gives the signed characteristic ideals. In our convention $L^+=T^2 V(T)$ where $V(0)$ is a unit, so the plus ideal is exactly $(T^2)$. Its monic distinguished polynomial carries **no information** about $V(0)$.

More precisely, take the generator $\xi$ and map $\mu^+$ normalized as in [Theorem 7.2, equation (13) and its proof](https://arxiv.org/pdf/math/0509604#page=15). The image of $\xi$ is $\phi^+=h^+\mu^+$ and that proof identifies $h^+=-L^+_{\rm PR}$, including the sign. Let $\kappa=\Omega_{\rm PR}/\Omega^+$, where $\Omega^+$ is our least period, and use the same generator $4$. Thus $\kappa=1$ on taking the least period and $\kappa=2$ if using the full real integral. Changing the period rescales the normalized generator as well. Write $\epsilon$ for evaluation at $T=0$. In the free rank-one module generated by $\mu^+$ the exact criterion is
$$
 u=2\quad\Longleftrightarrow\quad
 \epsilon\!\left(\frac{\phi^+}{T^2\mu^+}\right)=-\,2R^+/\kappa .
$$
The notation means to divide the coordinate $h^+$ by $T^2$ before augmentation. Equivalently $\kappa\phi^+\equiv-2R^+T^2\mu^+\bmod T^3$. This requires only the second augmentation quotient in the cyclotomic variable, **with full 3-adic precision**. The calculation above verifies this criterion modulo $3^7$ via interpolation. A direct evaluation of the elliptic-unit image in this quotient from the rational points is still missing. Replacing $\xi$ by an arbitrary generator multiplied by $1+3^7$ preserves the characteristic ideals and that finite test while changing the augmentation. Such a replacement need not satisfy the specified interpolation normalization.

The [Perrin-Riou comparison](../precision/README.md#the-projective-argument) gives a common line. Likewise [Castella, Theorems 2.4.1 and A](https://web.math.ucsb.edu/`castella/Coates.pdf#page=6) gives leading terms up to a unit. Neither fixes the displayed augmentation. The rank-two CM [Calonge Fabregat preprint](https://arxiv.org/abs/2611.09192) assumes $p\equiv1\bmod4$, excluding 3. The [Chang–Xiao computation](https://arxiv.org/abs/2611.38422) concerns another curve, with its supersingular prime range starting at 7. The [19 December 2026 rank and finiteness announcement](https://github.com/openai/math/blob/main/history.md) explicitly leaves the general leading coefficient undetermined. No result here relies on that announcement.

[The arithmetic prefactor](../scalar/README.md) is $2\cdot4\cdot4/4^2=2$ before multiplication by the order of Sha. If one assumes the exact 3-adic BSD formula and finite Sha, $u=2$ is equivalent to $\#\mathrm{Sha}=1$. Even an independent proof of trivial Sha would still leave the exact analytic comparison to be proved. Without assuming BSD, the plus quotient has $u/2\in1+3^7\mathbf Z_3$. Thus $u/2$ is a square there by Hensel lifting and the exact remaining obstruction is $\log_3(u/2)$, which vanishes precisely at $u/2=1$ by injectivity on $1+3\mathbf Z_3$. Its divisibility by $3^7$ does not force vanishing.

## Reproduction

Run from the repository root with Python 3.9+ and a C++17 compiler providing `__int128` (Clang or GCC).

```sh
python3 -B research/cyclotomic/unit/check.py | diff -u research/cyclotomic/unit/replay.txt -
```

The compiler output is temporary. The code uses no network, database or prior numerical transcript. The analytic identification, Bernardi theory and Frobenius limit are external mathematical inputs. This is a computer-assisted finite check and a reduction of the exact problem. The exact common unit remains unresolved.
