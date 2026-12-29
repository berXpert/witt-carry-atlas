# RR8 · Minimum degrees for intrinsic recovery

[Chapter 19](../README.md) · [Forecast and budget](forecast.md) ·
[Full image](image/README.md) · [Formulas and lower bounds](degrees/README.md) ·
[Planes and ranks](planes.md) · [Lean](formal/README.md) · [Replay](replay.sh)

Base `ecfaf9316319dca86c21c05302c0503b7379ed51`. Forecast `508f6d3`
preceded construction of the complete image.

**Quartics are necessary and sufficient for the leading trit and
the last two depth indicators when a single polynomial must work
across signs.** With the two signs supplied, cubics suffice in
equal-sign sectors and quadratics suffice at opposite signs.

## What is being minimized

Use all 56 silent histories from the [RR5 census](../rr5/ghost/rows.txt).
Read $U=A(f)$ through degree 6588 and $V=B(f)$ through degree 10962
inclusive, with one common invertible ternary substitution. Interpolate
on distinct reachable observations. The targets are the five functions
$I_h$ indicating the first nonzero graph degree and the leading
coefficient L in the observed parameter. If the original coefficient
is $L_0$ and the leading term of f is $et$, then $L=e^h L_0$.
Reversal changes L exactly at 32805.

The entries below are **minimum total polynomial degrees** over the
ternary field. With signs supplied we allow separate polynomials on
each sector. Without them $x=U_{4374}$ and $s=V_{8748}$ remain
available as ordinary degree-one inputs. Zero denotes the identically
zero function in sectors where the depth never occurs.

| Signs | 32805 | 32808 | 32814 | 32832 | 32856 | L |
|---|---:|---:|---:|---:|---:|---:|
| Supplied, equal | 2 | 1 | 1 | 3 | 3 | 3 |
| Supplied, opposite | 1 | zero | zero | 2 | 2 | 2 |
| One polynomial across signs | 2 | 2 | 2 | 4 | 4 | 4 |

The [RR7 query counts](../rr7/linear.md) measure how many linear
readings a decoder uses. Here the decoder itself must be a polynomial.
The forecast overestimated both maximum indicator degrees by two and
correctly predicted the two worst-case trit degrees.

## What the full image adds

The [image calculation](image/README.md) covers 13,122 choices per
history, counting both orientations and eight ternary coefficients.
These 734,832 trials yield [26,376 distinct observations](image/rows.txt)
with no conflicting targets. The RR6 lower-bound sample contained 348.
All 26,028 additional observations have depth 32808 and trit 1.
The entire depth-32808 set consists of four disjoint affine spaces
of dimension eight, two per equal-sign sector. Together they contain
26,244 points. Only 132 observations remain outside them.

| Sign sector | Distinct observations per sector | In RR6 sample |
|---|---:|---:|
| $(1,1)$ or $(2,2)$ | 13,161 | 147 |
| $(1,2)$ or $(2,1)$ | 27 | 27 |

## Where degree four enters

Consider the 36 observations at depths 32832 and 32856. Here
$u=U_{6588}$ and $v=V_{10962}$ range freely, and the other slots
are linear in x and s. Put $d=xv-su$. Then
$$
I_{32832}=d^2=u^2+v^2+xsuv,\qquad I_{32856}=1-d^2,
$$
$$
L=d-xs(1-d^2)=d-xs+xs(u^2+v^2)+uv.
$$
At fixed signs these are quadratics. When x and s also vary, the
terms $xsuv$ and $xs(u^2+v^2)$ cannot be removed by changing the
polynomial on the reachable set. Two signed sums on 16 and 12 points
annihilate every cubic and detect these terms separately.
[Explicit formulas](degrees/README.md) extend the quartics to the
whole image and give matching lower bounds in each sign sector.

## What plane sums miss

Every contained affine plane stays within one sign sector. All six
targets therefore pass every plane test. Yet on the pooled image
the cubic dual imposes **two independent constraints**. A linear
combination of the six targets admits a cubic exactly when the
coefficients of the last two indicators agree and the coefficient
of L is zero. Such a combination already admits a quadratic.

The [filtered rank computation](planes.md) independently checks
this on all observations. The dimensions of the target space
readable at degrees zero through four are 1, 1, 4, 4, 6. The
corresponding dimensions of all polynomial readings are
1, 17, 94, 327, 890. The plane comparison concerns the six targets.

[Lean](formal/README.md) proves the two cubic obstructions and the
quartic identities on the four-coordinate restriction. Realization
by substituted histories, the full-image formulas and the filtered
ranks are external calculations. The reference heads come from RR5.
