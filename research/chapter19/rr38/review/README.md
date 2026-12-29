# RR38 · Recovering two marked multiplication maps

Base 95d4c5926ef870aba6a91c977f5fa38894c39b85. The [check](check.py)
uses the same 56 histories, actual offset 45 through degrees 6606
and 10980, the [RR29 minima](../../rr29/README.md) and the
[RR32 cokernel](../../rr32/README.md). It computes directly on the
648 supports of sizes 66 and 70 at zero. All claims about counts
and ranks here are finite checks.

**Fixing every grid site and preserving just the first paired cutoff
already separates the two signed slopes within each of these profiles.**
This obstruction applies to arbitrary graded module intertwiners.

| Parents at zero | $\sigma(A+C)$ | Marked rank | Minima |
|---|---:|---:|---:|
| 66 | 1 | 2 | 162 |
| 66 | $-1$ | 3 | 162 |
| 70 | 1 | 2 | 162 |
| 70 | $-1$ | 3 | 162 |

## Recovering the mark

Put $x=U_{-2187},s=V_{-2187},w=V_0,y=U_0,t=U_{45}$. Let L be the
space of linear forms vanishing on the grid. Let $\mu_b:M_1\to M_2$
be multiplication by a linear form b and $\rho(b)$ its rank.

An allowed substitution F satisfies $F(b)-b\in L$. Its graded
intertwiner sends a multiplication map to $T_2\mu_b T_1^{-1}=
\mu'_{F(b)}$. Hence it carries each set of distinct maps

$$
\mathcal C_b=\{\mu_{b+\ell}:\ell\in L\}
$$

bijectively onto the corresponding target set, preserving ranks
and sums. It need not carry the individual map $\mu_b$ to $\mu'_b$
without further evidence.

1. In the earliest span of $Z,x,s$, the only forms with the grid
   reading of x are $x,s,-x-s$. Indeed on the grid $s=x$, and
   $Z=1$ and x are independent. Thus these three forms are permuted.
   Precisely one of them, called u, has $\rho(Z+u)=3$. Fixing Z
   therefore forces the distinguished u to correspond.
2. In $\mathcal C_y$ exactly four distinct maps have rank one.
   Their sum equals $\mu_y$, so $\mu_y$ corresponds.
3. In $\mathcal C_t$ the unique rank-one map equals $\mu_{t-u}$.
   Adding $\mu_u$ recovers $\mu_t$.

Consequently $\rho(y+t)$ is invariant. The table gives its values.
Merely comparing rank histograms in separate grid fibers can lose
the constraint on u. This is where the earliest cutoff enters.
The argument does not require preservation of later cutoffs.
The [RR37 slope reversal](../../rr37/review/README.md) used offset
$-27$ to change the first pair, so it escapes this obstruction.

## Verification

The grid linear equations restrict to the span of $x,s,w$ by
[RR36](../../rr36/review/README.md). The checker verifies this
using degree-one grid readings, then checks that the corresponding
multiplication maps span 27 distinct maps. It builds the six
degree-one readings $t^j(x,w,s)$ for $j=1,2$, checks independence
modulo ordinary linears, and reduces their products modulo ordinary
quadratics. A fixed descending pivot order gives linear quotient
coordinates, so sums and equality of maps are tested column by
column. No presentation matrices or candidate identifications
are used. The three tests above are rechecked on each support
before the marked rank is compared to the slope.

With RR28 cuts regenerated, run from this directory

~~~sh
set -o pipefail
python3 -B check.py /tmp/wca-rr28 | diff -u expected.txt -
~~~
