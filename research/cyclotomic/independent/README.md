# 13.9 · The unit for $E_{34}$ and the remaining primary parts

[Finite symbols and denominators](../unit/README.md) · [CM descent](../five/README.md) · [Good-prime sweep](../primary/README.md) · [Lean rigidity](../rigidity/README.md) · [Replay](replay.txt)

**The common unit is determined modulo $3^{27}$, with exact equality still open.** In the least-real-period convention, define $u=A^+/R^+$. Its interpretation as the common scalar uses the [13.8 vector and height identifications](../precision/README.md#the-projective-argument). The plus quotient makes sense independently. Here $A^\pm$ are the signed quadratic coefficients and $R^\pm$ the signed regulators on the full rational basis.

| Pair modulo $3^{27}=7\,625\,597\,484\,987$ | Plus | Minus |
|---|---:|---:|
| Analytic $A$ | 3,806,032,294,667 | 2,819,723,186,229 |
| Arithmetic $R$ | 5,715,814,889,827 | 5,222,660,335,608 |

The pure Python calculation below and [PARI/GP](crosscheck.gp) agree on all four entries. The plus regulator is a unit, so $A\equiv2R$ determines a unique scalar modulo $3^{27}$. Both products require reduction modulo $3^{27}$ to compare the representatives. In particular $v_3(u-2)\ge27$. A separate [finite-layer calculation](../unit/README.md) reaches seven plus trits and six minus trits with a denominator-only arithmetic check. These calculations share the curve, interpolation and period conventions. The new lift and the good-prime sweep also use the earlier level-32 Manin solver. No analytic input enters the regulator, and no regulator enters the analytic calculation.

**Arithmetic bounds.** [Kim–Kurihara's finite-layer inclusion and the quadratic moment computation](../primary/README.md) give vanishing of the whole $p$-primary subgroup at 165 good primes $5\le p\le1000$. The [independent CM argument](../five/README.md) proves vanishing at 5 again and gives a class group bound for every $p\ge5$. Including the previous results at [2](../scalar/README.md) and [3](../selmer/README.md), the only unresolved prime through 1000 is **17**. There $\dim_{\mathbf F_{17}}\mathrm{Sha}[17]\le15$ unconditionally. The stronger vanishing statement at 17 requires the [specified Dedekind GRH assumption](../five/README.md#the-ramified-prime-17). A rank bound does not control exponents. No bound on the entire order of Sha is inferred.

## Why exactly 2 is plausible and what is missing

The [arithmetic prefactor](../scalar/README.md) is $2\cdot4\cdot4/4^2=2$. The first 2 counts the real components, the two 4s are finite Tamagawa numbers and the denominator is the torsion order squared. The full real period would give prefactor 1. The earlier basis proof removes a possible index square. None of these calculations forces the unit of an analytic characteristic series.

In the [normalized elliptic-unit description](../unit/README.md#an-exact-target-for-the-unit) the remaining equality is a comparison of the $T^2$ coordinate of the normalized elliptic-unit image with $-2R^+/\kappa$, with $\kappa$ the stated period ratio. [Pollack–Rubin, §7](https://arxiv.org/pdf/math/0509604#page=15) identifies the relevant generator via interpolation. The ideal $(T^2)$ alone forgets its leading unit. In particular even the known entire signed determinant relation under the 13.8 inputs is invariant under multiplying $A$ by $1+3^{27}$. The missing evaluation from the rational points would have to break that invariance.

If Sha is finite and the **exact** supersingular 3-adic BSD formula holds, then $u=2\#\mathrm{Sha}$. Under both assumptions the [odd-square gap](../rigidity/README.md) now gives
$$
 \#\mathrm{Sha}=1\qquad\text{or}\qquad
 \#\mathrm{Sha}\ge (2\cdot3^{27}-1)^2=232598948012129736371620729.
$$
This is a conditional lower bound on a nontrivial candidate. In particular it cannot prove triviality. The [Lean theorem flexible](../rigidity/Unit.lean) allows every finite continuation of the measured scalar among twice odd squares avoiding all the primes excluded here. The theorem `stream` gives a different sufficient condition via small rational representatives at successive precisions. We have no such height bound on this curve. Increasing precision alone cannot close the argument.

## Independent analytic computation

[lift.py](lift.py) implements a weight-two moment lift in the spirit of [Pollack–Stevens](https://math.bu.edu/people/rpollack/Papers/Overconvergent_modular_symbols_and_padic_Lfunctions.pdf#page=27). We detail the action, contraction and cutoff since high numerical agreement cannot verify a choice of sign or a division.

**Starting masses.** Let $M(D)$ be the normalized real symbol of the level-32 curve on an oriented cusp path $D$, with $M(\infty\to0)=1$. It is computed over the rationals by [13.3](../vela/README.md#exact-arithmetic-input) and is integral on every edge. Write $3D$ for scaling both endpoints by three. Fix $\alpha^2=-3$, and put
$$
 S(D)=M(D)-\alpha^{-1}M(3D),\quad
 \beta_{j,r}=\begin{pmatrix}1&j\\0&3^r\end{pmatrix},\qquad
 \mu_D(j+3^r\mathbf Z_3)=\alpha^{-r}S(\beta_{j,r}D).
$$
The trace relation for $T_3M=0$ gives $\sum_{j=0}^2S(\beta_{j,1}D)=\alpha S(D)$. Indeed the first sum is $-M(3D)$ and scaling the three paths in the second sum gives three translates of $D$. This gives compatible masses. Their valuations are at least $-(r+1)/2$. Integrating any function given by an integral restricted power series is well defined by finite sums. The error between successive sums at depths $r,r+1$ has valuation at least $r-(r+2)/2$. This tends to infinity and is always at least $-1$. In particular, writing every moment as $x/3+y/\alpha$, both $x,y$ are 3-integral by the distinct integral and half-integral valuations.

**Transport.** For $H=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ use $z|H=(b+dz)/(a+cz)$. A matrix $\gamma\in\Gamma_0(96)$ sends the path $D$ to $\gamma D$ and pulls the test function back by $z\mapsto z|\gamma^{-1}$. To see this on residue classes, factor $\beta_{j,r}\gamma=\gamma'\beta_{k,r}$ with $k\equiv j|\gamma\bmod3^r$. The upper left entry of the product is a unit at 3, and solving for $\gamma'$ gives an integral determinant-one matrix with lower left divisible by 96. Hence the masses agree by invariance of $S$. The compatibility of integrals follows by the same error estimate on each disc.

Take one edge $g(0\to\infty)$ per projective bottom row modulo 96. There are $48\cdot4=192$. For each $j=0,1,2$, split $\beta_{j,1}D$ into signed determinant-one Farey edges $e$. For the representative $g$ of $e$, apply the preceding rule with $\gamma=eg^{-1}$. The test function on that representative is evaluated at $z|H$ with
$$
 H=g e^{-1}\beta_{j,1}.
$$
The outer multiplier is $\alpha^{-1}$ by the mass definition. The script checks $\det H=3$, $3\mid c,d$ and $3\nmid a$, as well as both coordinate equations on the starting masses.

For powers $1\le r\le36$ compute the coefficients $C_{rk}$ of $(z|H)^r$ in powers of $3z$ by multiplying by $b+(d/3)(3z)$ and dividing by $a+(c/3)(3z)$. All are integral at 3. With signed sums over the edges and their $j$ understood, the two coordinate updates are
$$
 x'_r=-\sum_{k\ge0} C_{rk}3^k y_k,\qquad
 y'_r=\sum_{k\ge0} C_{rk}3^k x_k/3.
$$
The masses $x_0=3M(D)$ and $y_0=-M(3D)$ are kept exact. The program first updates $y$ and then uses this new $y$ to update $x$. On differences with masses fixed, the first update preserves precision and the second gains at least one trit. Truncating after $k=36$ discards multiples of $3^{36}$ even after division. Consequently the fixed point modulo $3^{36}$ is unique, and the program checks stabilization of both arrays including an extra pass. This avoids enumerating $3^{54}$ cyclotomic positions.

**Twist and parameter.** For each of the 64 units $u\bmod136$ let $D_u=(\infty\to u/136)$, $w=z+u/136$ and $\psi=(136/\cdot)$. Form the twisted integral
$$
 \frac18\sum_u\psi(u)\int_{w\in\mathbf Z_3^\times}
 \frac{\log_3^2(w)}{2\log_3^2(4)}\,d\mu_{D_u}(z).
$$
At depth $r$, a residue $w\equiv a$ corresponds to $j+u/136\equiv a\bmod3^r$. Thus $(j+u/136)/3^r=a/3^r+u'/136$ with $u'\equiv3^{-r}u\bmod136$. Multiplication by $3^{-r}$ preserves $\psi$ since $\psi(3)=1$. The same substitution works on the scaled path in $S$. This proves the factor $1/8$ by the level-32 twist formula, including the imprimitive subtraction. At a primitive character the latter term disappears. The resulting distribution therefore agrees with the root function in [13.8](../precision/README.md#the-projective-argument) by the order-$1/2$ uniqueness argument there.

The quadratic binomial test differs from the displayed square test by a linear term whose integral vanishes by the [exact double zeros](../vela/README.md#why-the-double-zero-holds-at-all-levels). By [Pollack splitting](../normalization/README.md#which-signs) the integral equals $A^+/3+\alpha A^-/3=A^+/3-A^-/\alpha$. Thus read $x,-y$ in that order. The first digit split multiplies by $1/\alpha$, giving $-y,-x/3$ from the inner moments.

**Precision.** On each retained disc the logarithm is $\log_3(v)+\log(1+rz)-\log(1+tz)$ for a unit $v$ and $r,t$ divisible by three. The constant is divisible by 3, and coefficient $i>0$ has valuation at least $i-v_3(i)$. For the square, degree $k\ge37$ costs at most $2\lfloor\log_3 k\rfloor$ trits relative to $k$, leaving at least 31 before the divisions by 9 and 3. Indeed this bound increases between powers of three, and at the next power 81 it is already 73. The ordinary logs are summed through 72, since $i-v_3(i)\ge(i+1)/2$. Replacing a unit by its residue modulo $3^{36}$ preserves its log to that precision. The retained coefficients and moments are computed modulo $3^{36}$ before division. The script reports only 27 trits.

## Arithmetic calculation and replication

[regulator.py](regulator.py) uses the [Bernardi and Frobenius derivation](../heights/README.md) with both multiples 2 and 4. It evaluates the formal series through $j=16$ and logs through 62 at precision $3^{31}$. Omitted formal degrees $d\ge68$ have valuation at least $d-2\lfloor\log_3 d\rfloor>31$. The divisions by 9 and 27 leave at least 28 trits. For Frobenius the ratio at $j=13$ gives $2j+1=27$ trits by the earlier bound. The script checks the next ratio as well.

To avoid a linear scan to $3^{27}$, use blocks of length $B=3^9$ in the unit factorial. Let $\prod_{1\le i<B,\,3\nmid i}(i+X)\equiv a+bX+cX^2\bmod X^3$. For $q$ complete blocks substitute $X=kB$ with $0\le k<q$. Since $B^3=0\bmod3^{27}$ and $a$ is a unit, their product is
$$
 a^q\left(1+B(b/a)s+B^2\left((c/a)t+(b/a)^2(s^2-t)/2\right)\right),
 \qquad s=\sum k,\quad t=\sum k^2.
$$
Multiply the remaining incomplete block directly. Tests compare short products with literal enumeration. This computation retains the original Frobenius normalization independently of PARI.

## Requesting a different precision

Use `python3 -B research/cyclotomic/independent/check.py --trits 7` for a short run. The code computes $A$ and $R$ independently, divides by the unit $R^+$, and only then checks the overlap with the 13.8 archive. It prints the determinant even if a new digit breaks proportionality. The default replay checks the reported numbers against a fixed transcript. The requested precision $k$ can be any positive integer subject to resources.

* Choose the first $n\ge k+3$ with $n-2\lfloor\log_3(n+1)\rfloor-3\ge k$. Use moments through $n$ modulo $3^n$ and logs through $2n$. Over degrees $j\ge n+1$, the minimum of $j-2\lfloor\log_3 j\rfloor$ is at least $n-2\lfloor\log_3(n+1)\rfloor$. This follows because its sole downward steps occur at powers of three, each by one, and successive values at powers of three increase in this range. Thus the discarded terms still vanish after the three possible lost trits.
* Set $L=\max(k,10)+4$ for the heights. Sum through $\lceil L/2\rceil$ in the formal series and $2L$ for the unit log. Each omitted degree $d$ exceeds $2L$ and $2\log_3 d\le d/2$ there. For Frobenius use index $\lfloor k/2\rfloor$ and blocks of length $3^{\lceil k/3\rceil}$. The latter makes high precisions increasingly expensive.

The compatible quotients give an algorithmic description of a 3-adic number at any requested finite precision. This does not decide whether its difference from 2 vanishes identically.

## Reproduce

From the repository root with Python 3.10+, C++17 with 128-bit integers and the pinned Lean, run

```sh
sh research/cyclotomic/independent/check.sh
sh research/cyclotomic/independent/check.sh --gp "$(command -v gp)"
```

The second command additionally verifies the number-field data, the two exceptional second layers and the 27-trit PARI comparison at working precisions 38 and 43. The first reproduces the scalar with no GP dependency. Only the second checks the field certificates used in CM descent. No full BSD formula or infinite identity is checked by the code.

All work began at published `090bb26da61645a82955aaa117df5be81a965ad0`. See the [handoff](../../HANDOFF.md) for the independent branches. The integration branch is `codex/vela-13-9`.
