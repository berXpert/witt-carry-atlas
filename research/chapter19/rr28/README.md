# RR28 · Equal arithmetic corrections give different support shortfalls

[Scope](plan.md) · [Opposite signs](bounds/README.md) · [Equal and mixed](review/README.md) · [Lean](formal/README.md) · [Ranks](expected.txt) · [Replay](replay.sh)

**The minimum residual supports are 38, 74, 74 and 184.** Tripling
overestimates the minimum by 40 at offset 36 and by 38 at offset 45.
Resetting twelve observations in the [RR24 control](../rr24/README.md)
restores the 40-site shortfall without changing any defect dimension.

| Cut | Residual sites | Opposite O | Equal E and mixed M together | Minimum and witness |
|---|---:|---:|---:|---:|
| 33 | 132 | 18 + 6 | 14 | [38](witnesses/witness-33.txt) |
| 36 | 276 | 54 + 6 | 14 | [74](witnesses/witness-36.txt) |
| 42 | 276 | 54 + 6 | 14 | [74](witnesses/witness-42.txt) |
| 45 | 708 | 162 + 8 | 14 | [184](witnesses/witness-45.txt) |
| 45 control | 708 | 162 + 6 | 14 | [182](witnesses/witness-45-control.txt) |

Base `c2b89475cdd9ddca209b1dd1464c5c4483367ac1`. Use the 56 silent
histories under common ternary substitutions through absolute degrees
$6561+c$ and $10935+c$. Hold the depth-32808 grid fixed. Minimize
over arbitrary subsets of distinct residual sites. Each witness row
lists U then V at offsets $-2187,-729,-243,-81,-27,0,3,\ldots,c$.

## What fails to triple

Write $D_c$ for the series of dimensions of the compatibility quotient
and $\mu_c$ for the fewest sites preserving it in every degree.
[RR23](../rr23/README.md) and [RR24](../rr24/README.md) give the same
correction $E_c=(1+t+t^2)D_{c-3}-D_c$ at both transitions.

$$
E_{36}=E_{45}=2t^2+6t^3+7t^4+4t^5+t^6.
$$

Yet $3\mu_{33}-\mu_{36}=114-74=40$ and
$3\mu_{42}-\mu_{45}=222-184=38$. The forced O half triples in
both cases. The additional twenty sites at the parent persist at 36,
while at 45 two more are necessary. Thus the correction polynomial
alone cannot predict the support shortfall.

## Why the bounds hold simultaneously

In each degree let C be the residual readings and K the readings
coming from grid equations. Restriction surjects on C/K. For a
necessary bound in a block grant all sites outside it. Subtracting
a matching K reading leaves any lost class represented by a reading
supported in that block. This gives disjoint lower bounds.

* On O, a dual functional in the last nonzero degree forces an entire
  half $xw=\pm1$, with $x=U_{-2187}$ and $w=V_0$. In the other half
  degree four forces all six combinations of x and $v=U_{27}$.
  At 45 the separate $h=U_{45}$ coefficient in the supported degree
  three quotient rules out even seven points. The [proof](bounds/README.md)
  checks both choices of half and explains the control.
* On E and M together, the [dual support calculation](review/README.md)
  excludes thirteen sites in the first three cases and the control
  by 118,776 completion tests. At actual 45 the two separate bounds
  already require eight and six.
* For simultaneous attainment take $xw=1$ on O. In the other half
  take all six pairs with $U_{18},U_{36},U_{45}$ zero where present.
  At actual 45 also take $U_{18}=U_{36}=0,\ h=v=-x$. On E require
  $2v=V_{27}$. On M require $x=-V_{-2187}$ and $v+V_{27}=0$.
  Omit the special chart. The [verification](verify.py) compares
  all five witnesses to the full costs through saturation at or
  before degree ten. This proves equality with the lower bounds.

## What the shift changes

At 45 set $U_{45}=V_{45}=0$ on E for the control. This changes
twelve sites. Although the displacement is on E, the extra support
is compulsory on **O**. In the actual witness removing the two extra
O sites loses one class each in degrees two and three. Restoring
either site recovers the quadratic class. Both restore the cubic.

The [RR27 slice argument](../rr27/README.md) still detects the old
grid versus O quotient Q. Indeed all three horizontal lifts exist
over O, so extracting the quadratic coefficient of a slice selector
shows that any equation vanishing on the projected slice is zero
modulo the grid and O equations. The missing guarantee concerns
$D_{c-3}-Q=2t+4t^2+3t^3+t^4$. The following are measured profiles
of the displayed witnesses projected from $a=-U_c$ to the parent.
Here D denotes the parent defect.

| Transition | Distinct parents at a = 0, 1, 2 | Profile at zero | Profile at each nonzero value |
|---|---|---|---|
| 33 → 36 | 38, 18, 18 | D | Q |
| 42 → 45 control | 74, 54, 54 | D | Q |
| 42 → 45 | 70, 57, 57 | $D-t^2-t^3$ | $Q+t$ |

These profiles illustrate the failure of full parent recovery in
each slice. Whether all minimizers give the same profiles is open.

## Evidence

Run `bash research/chapter19/rr28/replay.sh` at the root. The
[census](census.py) projects the integer ghost calculation of RR25.
The two lower-bound arguments share the [ternary operations](ops.py)
and census. The full reading ranks and costs are checked against
the earlier forecasts. [Astra Lean](formal/README.md) proves the
supported restriction criterion and addition of bounds on disjoint
charts. The concrete spaces, minima and comparison are finite
research results outside Lean.
