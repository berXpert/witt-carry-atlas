# Cycle 2 · Task 3 · Testing degree four on the first triple

Vela · `codex/vela-14-cycle2` · base `66c214da9de19b35d6b8de25944065587bdbbb7b`

**Layers 2 and 3 suffice for the coefficient test.** A direct extension of
the [C14.75 Fourier calculation](../../signed/excessone/README.md#certifying-the-surviving-units)
would take 574,418,628,546,372 residue updates with the conservative
cutoffs below. This is a budget for one algorithm. The two target trits
of the original triple remain unknown.

## Control before extrapolation

Use the paired differences doubled as in C14.75. For $m=3^n$,
$Q=3m$ and $b=(m-2+(-1)^n)/4$, the target raw index is $i=b+H+3$.
The common offset contributes only to degree $m-1$ since
$\sum_{j<m}(1+T)^j=T^{m-1}$ over $\mathbf F_3$.
Thus require $H+3<m-1-b$ strictly. For row entries $R_j$ compute
$\sum_j\binom ji R_j$ modulo three. When all earlier trits vanish,
division by the opposite factor and normalization by units preserve
whether this trit vanishes.

| Conductor | $H$ | Sign | Layer | Raw index | Signed precision | Target trit |
|---:|---:|---|---:|---:|---:|---:|
| 602329208 | 1 | minus | 2 | 6 | 6 | 1 |
| 602329208 | 1 | plus | 3 | 10 | 20 | 1 |
| 232530200 | 3 | plus | 3 | 12 | 20 | 2 |
| 232530200 | 3 | minus | 4 | 26 | 60 | 0 |

All earlier trits vanish. In the last row the first unit actually occurs
at raw index 30. This is a genuine zero at the target, unlike trying
layer 2 there, where signed index 6 equals the precision.

## First original triple

The [first of eleven archived rows](../../signed/fixedrank/family.gp)
has the smallest mark and weight, $(\ell,p,n_{\rm triple})=(13,88499,1)$.
Here $q=266711$, $r=2700449$ and $M=2\ell p q^2 r=442007406363909630128846$.
Only 13 contributes, with $H=1$. By [C14.74](../../signed/excessone/README.md)
both signed degrees are at least four. Layer 1 has precision two. The
minus and plus tests at layers 2 and 3 use exactly the indices and
precisions of the first two controls. Two units would prove $(3,3)$
on this triple alone. A certified zero would exclude that pair.

**Period input.** Use the same Chi–Liu–Nie v2 Manin constant input and
cyclic isogeny argument as C14.75. For $y^2=x(x^2+Ax+B)$ both $B$ and
$A^2-4B$ are positive nonsquares, excluding additional rational 2-torsion
and a rational cyclic 4-isogeny. At good primes 3, 5, 17 the traces
$0,-4,-6$ give an irreducible Frobenius test for every candidate odd
isogeny prime in the [script](cost.py), using a distinct good prime from
the tested degree. Thus the minimal isogeny degree is at most two.
The minimalizing scale is two and the root number is positive.
Here the roots are **ordered differently** from the controls.
Writing $D=\sqrt{A^2-4B}$ and $v=(-A+D)/2$, they are $0<v-D<v$.
The real period before minimalization is
$\Omega_0=\pi/\operatorname{AGM}(\sqrt v,\sqrt D)$.
The minimal period is $2\Omega_0$. The doubled paired differences
therefore use multiplier $2/\Omega_0$ on the Fricke sums.

## Direct cost bound

Set $\eta=2\pi/\sqrt M$. With $J$ terms per residue and fixed-point
denominator $P$, the [Horner bound](../../signed/excessone/README.md#certifying-the-surviving-units)
on a doubled row entry is
$$
\frac{16e^{-\eta J}}{(1-e^{-\eta/Q})\Omega_0}
+\frac{8QJ(2J+2)}{P\Omega_0}.
$$
At $J=\lceil4\sqrt M\rceil$, $P=2^{80}$ each bound exceeds one for
both layers. This fails to certify rounding. With
$J=\lceil8\sqrt M\rceil=5318691005059$ and $P=2^{128}$ each term
is below $10^{-4}$. A future evaluation must also enclose the final
trigonometric sums and recover unique integers on the stated grid.

| Layer | $Q$ | $QJ$ updates |
|---:|---:|---:|
| 2 | 27 | 143604657136593 |
| 3 | 81 | 430813971409779 |

The layers could share coefficients up to the larger cutoff. Even one
eight-byte slot per coefficient would exceed 3.4 PB for a dense array.
The count excludes coefficient generation. A practical next test needs
a different way to obtain the two moments or a much smaller conductor.

## Replay

From the root with PARI/GP 2.19.1, Python 3.13.9 and python-flint 0.9.0:

```sh
FLINT_PYTHON=python3 sh research/signed/excessone/check.sh "$(command -v gp)"
python3 -B research/chapter14/family2/cost.py "$(command -v gp)"
```

The first command reuses saved Fourier accumulators for the controls.
The second re-extracts the four target trits, checks the new model in GP
and bounds errors in 192-bit Arb. Both passed. Neither generates the
large triple's Fourier coefficients or verifies the period theorem.
