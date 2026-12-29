# RR24 · The transition law survives a fixed shift

[Protocol](plan.md) · [Carry charts](carry/README.md) ·
[Frozen forecast](forecast.txt) · [Independent audit](review/README.md) ·
[Lean comparison](formal/README.md) · [Replay](replay.sh)

Base `18630e9e95dcf5c1471b2d12c3a88f8fb7226104`. Protocol `268c683`
preceded the raw checks. The [predictions](predict.py) were frozen at
`13dac0f` before generating transformed observations. Use the same
56 RR5 silent histories and one common change of parameter. Offset c
retains the jets through degrees $6561+c$ and $10935+c$.

**The compatibility cost stays fixed at 39 and 42. At 45 its cubic
coefficient rises from 16 to 29.** Twelve observations have a fixed
nonzero displacement. It changes the compatibility equations even
though their number agrees with the shared-direction prediction.

## Law and correction

Write $D_c$ for the series of dimensions of the homogeneous ideal-sum
quotient of the grid G and residual set R. In degree d the dimension
of joint polynomial readings is $H_G(d)+H_R(d)-[t^d]D_c$.
Put $B=1+t+t^2$. The [RR22 zero-section argument](../rr22/README.md)
applies at 39 and 42. With $Q_{42}$ the cost for G paired just with
the opposite-sign depth-32805 chart O at 42, we obtain
$$
\begin{aligned}
D_{39}=D_{42}&=D_{36},\qquad Q_{42}=(1+t)B^3,\\
D_{45}&=D_{42}+(t+t^2)Q_{42}\\
&=1+7t+18t^2+29t^3+36t^4+35t^5+26t^6+14t^7+5t^8+t^9.
\end{aligned}
$$
In fact the verified vanishing of intermediate offsets gives invariance
from 36 through 44. Relative to $E_c=BD_{c-3}-D_c$, the first two
corrections are $(t+t^2)D_{36}$. At the next multiple of nine,
$$
\boxed{E_{45}=E_{36}=2t^2+6t^3+7t^4+4t^5+t^6.}
$$
Indeed $Q_{42}=B Q_{33}$, so $D_{42}-Q_{42}=D_{33}-Q_{33}$ by
[RR23](../rr23/README.md). Persistence beyond these steps is open.

## The obstruction to using the old proof directly

At 45 change variables to $a=-U_{45}$ and $b=U_{45}+V_{45}+V_{15}$.
The [raw calculation](carry/README.md) gives the following fibers.

| Parents at 42 | Count | a | b |
|---|---:|---|---|
| Grid, depth 32808 | 6,377,292 | free | 0 |
| O, opposite 32805 | 108 | free | 0 |
| Special 32814 | 108 | 0 | free |
| Equal 32805 | 24 | $U_{27}-V_{27}$ | 0 |
| Mixed with $V_0=0$ | 36 | 0 | 0 |

Twelve of the 24 equal-sign parents have nonzero a. The old points
contain a parallelogram with just one displaced corner, so no affine
function of the old coordinates removes the shift.

First place these twelve lifts at zero as a control. RR23 then splits
the compatibility quotient into the old part and two copies for G
and O shifted by degrees one and two. All b terms vanish on G.
On O the signs x and w are killed by grid equations, and their
squares kill the square of the homogenizer Z. The three ternary
coordinates $U_{18},U_{27},U_{36}$ are free. The old aligned sums
and the new zero pairs at 39 and 42 add no relations on these three
coordinates. As in RR23 the quotient has basis the products of
$1,Z$ with powers zero through two of each trit. This gives $Q_{42}$.

## Why the shift cancels in the dimension

Let C be the residual readings and K those coming from grid equations.
Then the cost is $\dim C-\dim K$. Compare their dimensions to the
control in each degree.

| Degree | 0 | 1 | 2 | 3 | 4 | 5 | ≥6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Gain in C | 0 | 0 | 2 | 4 | 3 | 1 | 0 |
| Gain in K | 0 | 0 | 2 | 4 | 3 | 1 | 0 |

Here is the symbolic calculation used **before** the census. For either
space W on the old residual, write $N_j(W)$ for its degree-j readings
vanishing on O. Let s be the fixed a values on the equal-sign chart
extended by zero elsewhere. The gain in degree d is
$$
\dim\big(W_d+sN_{d-1}(W)+s^2N_{d-2}(W)\big)-\dim W_d.
$$
Negative degrees give zero. Indeed reduce powers of a and b to at most
two and discard ab. Project onto the positive-power coefficients on
the two freely moving charts. The image is unchanged by the shift.
In the kernel, each a coefficient must vanish on O, and b terms
contribute nothing. For K the constant and both a coefficients come
from grid equations separately by interpolation on every grid fiber.
This proves the formula for both choices of W.

The two added spaces are supported where both offset-36 variables
vanish. Specializing those variables to zero preserves O and the
grid and discards no fixed shifts. Every old polynomial lifts
unchanged. Thus the ranks of the added spaces modulo W can be computed
at 27: a supported relation at 42 restricts to one at 27, and lifting
a relation at 27 preserves zero on all moving fibers. At 30, 33,
39 and 42 only grid coordinates were added. The predictor uses the
[RR21](../rr21/README.md) symbolic coefficients, eliminating the O
block first to generate each N. At six the old K already fills all
132 old sites, settling the tail. This step uses no transformed rows.

## A change of equations invisible to the dimension count

The following comparison was made **after** the freeze. In each
degree let I be the grid equations and $J_0,J_1$ the control and
actual residual equations. Both quotients by $I+J_i$ project onto
the quotient by $I+J_0+J_1$. [Lean](formal/README.md) proves these
surjections and identifies each kernel as the image of the other
residual ideal. Thus the signed cost change is the difference of
the two kernel dimensions. Equal dimensions suffice for the law.

Both kernels have dimension one in degrees two and three and zero
elsewhere. Write $x=U_{-2187}, y=V_{-2187}, w=V_0, r=U_0$,
$u=U_{27}, v=V_{27}$. Set
$$
P=vw+(u+x)r-(x+y)w,\qquad L=a(r-w).
$$
On the control L vanishes. On the actual residual $P+L$ vanishes.
Indeed P restricts to $w(v-u)$ on equal 32805 and is zero elsewhere.
The [evaluation check](verify.py) verifies both identities and that
P survives modulo K on each side in degrees two and three. Hence L
and $P+L$ witness the two different kernels, with Z multiples in
degree three. Equal costs do not imply identical equations.

## Tests and limits

| Cut | Trials | Distinct sites | Cubic dimension | First full degree |
|---|---:|---:|---:|---:|
| 39 | 59,521,392 | 2,126,040 | 638 + 115 − 16 = 737 | 26 |
| 42 | 178,564,176 | 6,377,568 | 771 + 115 − 16 = 870 | 28 |
| 45 | 535,692,528 | 19,132,584 | 921 + 169 − 29 = 1,061 | 30 |

The [audit](review/expected.txt) certifies the free grid tails from
the elementary substitution matrices and counts all trials by exact
multiplicities. It checks lift shapes, target descent and Newton ranks
through degree four, including the control at 45. At 45 the control
has cubic dimension 1,057. The shift adds four joint readings.

The second check regenerates C and K from the residual keys and grid
generators through stabilization. It checks grid ranks by the ternary
product recurrence. For the kernel on side i evaluate on both residual
lists together, add K supported only on side i, and subtract the rank
of the opposite list and the dimension of the added K. Projection to
the opposite list shows the remainder is exactly the claimed kernel
dimension. The carry application, ranks and polynomial witnesses
remain external to Lean. Both computations share the raw histories
and integer ghost implementation.

Run `bash research/chapter19/rr24/replay.sh` from the repository root.
