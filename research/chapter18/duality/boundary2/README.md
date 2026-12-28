# D2 · When a cube changes a noncube reading

Base `e6419552126ddee2522d81a361bdd2993674d310` on
`codex/astra-18-dual2`. [Predictions](prediction.md) committed as
`d16bc0e` before replay. All cutoffs are exclusive, over the ternary field.

For both [C18.97 controls](../../formal20/README.md) the missing cube
in the second response changes the class of the first response after
21 at degree **2674**. It changes the discrepancy after 21 and the
first response after 212 at **4132**. These are first changes in the
classes, even when the individual classes are visible earlier.

## Why these windows are valid

Take w = `21111212211` or `021111212211`. Let p, q be the actual
A, B of w below 1458, 1944. Use the Start state at m = 81 from
[Delay19.reconstruct](../../../../lean/WittCarryAtlas/Binomial/Delay19.lean)
and its general theorem `pair` for 21. With k = 2916 and t = 4374,
we have 27m ≤ k = 36m and t = 54m ≤ 3(k−12m).
The required input cuts k−18m and k−12m are precisely those above.
Define

$$
 Y=q+p^2,\qquad X=p^3-p^4+p^5-Y^2,\qquad V=Y^3+Y^4.
$$

Thus X agrees with A(w21) below 2916 and V with B(w21) below 4374.
Since X and the actual response start at 1458, squaring gains 1458
degrees of agreement. The single unit identity gives
$T=A(w212)=V+X^2$ below 4374. The trigger at w21 is 2, so
$E=2V-X^2=-T$ there. The [earlier reconstruction](../../formal19/README.md)
used only p below 974 and q below 1460 for T below 3890. Extending
those short inputs by zeros has no such guarantee in the wider window.

## The correction map and its transpose

Hold all other inputs fixed. Omit D from q, where D is any combination
of cube monomials of degrees 1458, 1461, …, 1941. Write Δ for corrected
minus omitted. The omitted side evaluates the same polynomial formulas
on formal inputs. There is no assumption of a second word. Then

$$
 \Delta Y=D,\quad \Delta X=YD\pmod{t^{2916}},\quad
 \Delta V=0,\quad \Delta T=-XYD\pmod{t^{4374}}.
$$

Indeed $(Y-D)^2-Y^2=YD+D^2$ and $D^2$ starts at or beyond 2916.
As Y starts at 972, the changes of the cube and fourth power start
at least at 4374 and $3\cdot972+1458=4374$ respectively.
The difference of squares in T is $2X\Delta X-(\Delta X)^2$.
The square of the change starts at least at 4860. Multiplying the
discarded error in ΔX by X cannot affect degrees below 4374.
These are exact linear changes on this space of D.

For X and T respectively let $(G,N)=(Y,2916),(-XY,4374)$.
For a [polar reading](../README.md) with coefficients $b_i$,
the transpose on this cube space has coordinates

$$
 c_j=\sum_{0\le i<N,\ 3\nmid i} b_i G_{i-j},
 \qquad j=1458,1461,\ldots,1941
$$

with negative indices zero. This follows by collecting the coefficients
of D in the product. It gives a functional on cube inputs, which
a dual of the original cube quotient would annihilate.

For these controls Y starts at (972,2) and has first noncube (1216,2).
X starts at (1458,1). Its cube term $p^3$ has only cube degrees,
while all other terms have order at least 1944. Thus in XY the
terms involving a noncube of X start at least at 2916. The first
noncube is (2674,2) from the leading X times the first noncube of Y.
The two G have first noncube degrees h = 1216 and 2674, with
coefficients 2 and 1. Hence the column at j has first noncube
at j+h if j+h < N, and vanishes in the quotient otherwise.
The distinct first positions prove independence for j = 1458 through
1698 in steps of three. Both maps have rank 81 with kernel spanned
by j ≥ 1701. In particular the first affected polar row reads only
the 1458 input coefficient, up to that scalar. Its value is intrinsic
on the difference with earlier noncube slots zero, since both degrees
are even. This argument uses the fixed word parameter for the input
comparison.

## Finite evidence

[Replay](check.py) recomputes the C18.97 comparison from the nine
units preceding 11, with input A below 488 and B below 650. It checks
A below 974 and B below 1460, recovering D = $t^{1458}$ as the sole
correction to B in that range. Higher input slots come from w itself.
Direct integer ghosts check every corrected coefficient of Y below
1944, X below 2916, V and T below 4374. Each of the 162 omitted
basis columns is checked against every polar row. The table gives
actual / omitted for the single C18.97 correction.

| Reading | No prefix | One zero | Difference |
|---|---:|---:|---:|
| X at 2430 | 1 / 2 | 1 / 2 | 2 |
| X at 2674 | 2 / 0 | 1 / 2 | 2 |
| T at 3888 | 0 / 2 | 2 / 1 | 1 |
| T at 3889 | 2 / 2 | 2 / 2 | 0 |
| T at 4132 | 2 / 1 | 0 / 2 | 1 |

The first raw changes at 2430 and 3888 are cubes. The first noncube
of T stays at 3889. The guess that a cube invisible there remains
invisible throughout the wider window fails at 4132. This is outside
the [leading carry theorem](../../synthetic/README.md) at M = 243,
which reaches at most 3806 exclusive after 21.

From the repository root, using standard Python and the existing
[integer ghosts](../../arcs/check.py), compare with [expected.txt](expected.txt).

```sh
python3 research/chapter18/duality/boundary2/check.py | diff -u research/chapter18/duality/boundary2/expected.txt -
```

The window uses existing Lean results. The difference and rank arguments
are paper proofs conditional on the stated leading data. The word data
and C18.97 corrections are finite external checks for two controls.
Their kernel verification and a classification for further prefixes
remain open.
