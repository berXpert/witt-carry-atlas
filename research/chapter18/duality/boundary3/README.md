# D3 · More readings before the old comparison fails

Base `25564c69e6aa8b944d64029ba515f2f858da51b7`,
`codex/astra-18-dual3`. [Window proof and forecasts](prediction.md)
committed at `58cd145` before replay. Use exclusive cuts throughout.

For both [D2 controls](../boundary2/README.md), joint rank on the same
162 cube directions rises from 81 to 82 when T includes degree **4375**.
It reaches 162 through 4615. The comparison by multiplication by
$-p^3$ first fails modulo cubes at **4618**, after the rank is full.
With synchronized cuts, X alone still gives every linear reading of
the pair.

## Comparison on actual words

Use w = `21111212211` or `021111212211`. The [window proof](prediction.md#wider-window)
shows that for actual p, q = A, B of w below 1782, 2268, respectively,
and the earlier responses H and J defined there, the formulas

$$
\begin{aligned}
Y &= q+p^2,\\
X &= p^3+H-p^4+p^5-p^2q^2-p^4q-Y^2,\\
V &= Y^3+J+Y^4,\\
T &= V+X^2
\end{aligned}
$$

recover A(w2) below 2268, A(w21) below 3240, B(w21) and A(w212)
below 4698. In each control H begins at (2916,2), cancelling the
leading (2916,1) of the two mixed terms together. J begins at
(4374,1) and is essential in V. The discrepancy after 21 is $-T$
as in D2. Extending the D2 input cuts by zero has no justification
in this window.

## Changes on omitting cubes

Hold p,H,J fixed and replace q by q−D, with D supported on
$I=\{1458,1461,\ldots,1941\}$. Write Δ for corrected minus omitted.
Only the corrected side is identified with a word. With the above cuts,

$$
 \Delta X=YD+D^2,\qquad
 \Delta V=D^3+Y^3D,\qquad
 \Delta T=\Delta V-X\Delta X.
$$

Indeed the mixed terms in X change only from degree
$972+972+1458=3402$ onward. Expanding the fourth power in V
leaves additional terms $YD^3-D^4$ starting at least at 5346.
The square of ΔX starts at least at 4860. An error at 3240
in ΔX is multiplied by X of order 1458, so the T comparison is valid.

In V all changes are cubes. At 4374 the coefficient is
$D_{1458}^3+2D_{1458}=0$. For D equal to the single C18.97 omission
$t^{1458}$, Y has no terms strictly between 972 and 1134, so
the next possible change in the displayed ΔV is at least 4860.
No change is seen in the proven window. For $D=t^{1461}$ the first
raw change in V is (4377,2).

The raw change in X contains a quadratic term. In the cube quotient
it disappears. Its product with X in ΔT also disappears, since
$X=p^3+O(t^{1944})$ and $1944+2916>4698$. Thus for
$4374\le N\le4698$ and $K=N-1458$,

$$
 [\Delta X]_K=[YD]_K,\qquad [\Delta T]_N=[-XYD]_N.
$$

These maps on D are linear. The raw formulas need no linearity assumption.

## Rank, adjoints and synchronized precision

Y and XY have first noncube terms (1216,2) and (2674,2) by D2.
Column j therefore starts modulo cubes at j+1216 in X and j+2674
in T, when retained. Distinct starts are independent. The joint rank is

$$
 \#\{j\in I:j+2674<N\}=\min(162,\lceil(N-4132)/3\rceil).
$$

This holds both with X fixed below 2916 and with X below K. In the
fixed case T detects additional directions starting with j = 1701.
In the synchronized case the kernels coincide at each N. Explicitly,
read successive X slots j+1216, subtract contributions from the
previously recovered digits, then divide by 2. This recovers every
D coefficient needed by T. In dual terms, for noncube readings
$\alpha_i,\beta_i$ of X,T with their respective cuts the joint
transpose has coordinates

$$
 c_j=\sum_i\alpha_iY_{i-j}-\sum_i\beta_i(XY)_{i-j}
$$

using zero for negative indices. The triangular recovery gives a
linear expression for every such row using synchronized X alone.

## First failure of the D2 multiplier

Use synchronized cuts for this comparison. The defect is

$$
 \Delta T+p^3\Delta X
 =D^3+Y^3D-(X-p^3)YD\pmod{t^{4698}}.
$$

Here $(X-p^3)D^2$ is beyond the cut. The first term of $X-p^3$
is (1944,1) from $-p^4-Y^2$. Its first noncube occurs at 2431.
Indeed V has no noncube below 4132 by Y's first noncube and the
cube nature of J. D2 gives the first noncube of T at 3889. Since X
starts at (1458,1), the first noncube of its square is shifted by
1458 with multiplier 2, by splitting X into cube and noncube terms.
This gives (2431,1) for X. Thus the first noncube of $(X-p^3)Y$
comes from $1944+1216=3160$, before $2431+972=3403$.

For $D=t^{1458}$ the raw defect starts at (4374,1) and its first
noncube is (4618,1). No D can produce an earlier noncube defect.
The [D2 multiplier](../ROADMAP.md#why-observing-both-outputs-still-gives-rank-81)
therefore survives through degree 4617 on this input space. Its
failure at 4618 is compatible with triangular recovery.

## Replay and limits

From the repository root run

```sh
python3 research/chapter18/duality/boundary3/check.py | diff -u research/chapter18/duality/boundary3/expected.txt -
```

[Code](check.py) · [Expected output](expected.txt). The existing
[integer ghosts](../../arcs/check.py) check all corrected slots
through the specified windows. Direct reconstruction checks the
difference formulas on each of 162 columns and one mixed D per
control. All 325 exclusive T cuts are checked by the column starts.
These are external finite checks. The argument uses the earlier
auxiliary estimate on paper. No claim is made for omitted word
realizability, later noncube effects in V, other histories or a new
Lean theorem.
