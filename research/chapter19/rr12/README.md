# RR12 · Minimum support in all thirteen directions

[Chapter 19](../README.md) · [Forecast](forecast.md) · [Lower bounds](bounds/README.md) ·
[Witnesses](rows.txt) · [Independent review](review/README.md) · [Lean](formal/README.md)

Base `4418171b19f03284e98757802b870412baf89a27`. Forecast `abd3273`
preceded the calculation. All results concern the 26,376 observations
in the [fifteen-unit RR8 image](../rr8/image/README.md).

**Six directions require thirty points.** A basis of the remaining
quotient can be chosen with at most 24 points per test, yet a single
test realizing a prescribed combination can require six more.
The extra cost occurs exactly when A and C are both nonzero.

## What is minimized

A test assigns ternary weights to observations and annihilates every
polynomial of total degree at most three. Its support counts distinct
sites with nonzero weight after cancellation. Write G for the four
affine spaces and R for the other 132 points. With $u=U_{27}$,
take the weighted sums on R of
$$
 (U_9 u^2,\ U_9 u,\ U_0 u)
$$
as the coordinates $(A,B,C)$. By [RR11](../rr11/README.md) their
common kernel in the test space consists of plane sums and twelve-point
tests and their linear combinations. Minimize over **all** representatives
of each triple. Multiplication by a unit preserves support, so the
26 nonzero triples give 13 cases with first nonzero entry one.

| ABC | R sites in witness | G sites in witness | Exact minimum |
|---|---:|---:|---:|
| `001` | 16 | 8 | 24 |
| `010` | 12 | 8 | 20 |
| `011` | 16 | 8 | 24 |
| `012` | 16 | 8 | 24 |
| `100` | 9 | 6 | 15 |
| `101` | 19 | 11 | 30 |
| `102` | 19 | 11 | 30 |
| `110` | 12 | 8 | 20 |
| `111` | 19 | 11 | 30 |
| `112` | 19 | 11 | 30 |
| `120` | 12 | 8 | 20 |
| `121` | 19 | 11 | 30 |
| `122` | 19 | 11 | 30 |

The [rows](rows.txt) follow the table in order and use the
[RR10 weight format](../rr10/README.md#using-the-tests).
The [forecast](forecast.md) got seven cases right. It assumed the
threshold for gaining a new independent coordinate would also cover
all combinations with earlier coordinates.

## Why the six combinations cost more

For C nonzero, eight of the fourteen residual groups have nonzero
first moment of u. Each needs two observations because its total
weight vanishes. The four grid blocks likewise cost eight sites.
When A is nonzero as well, two separate obstructions appear.

* **Residual.** Among groups with $s=-x$, the ones with nonzero
  first moment satisfy $U_9=(1-(B/C)^2)(x-s)-(B/C)V_0$.
  Both $(x-s)u^2$ and $V_0 u^2$ sum to zero on that sector. To obtain A,
  some group with zero first moment must have nonzero second moment.
  Zero mass and zero first moment on at most two sites would force
  zero second moment. This raises the residual cost to 19.
* **Grid.** Subtract $(B/C)(U_0-V_6)$ from $U_9$. This removes B
  and preserves A in the residual pairings. With at most ten grid
  sites, interpolation in the adjusted coordinate forces its grid
  pairing with $u^2$ to vanish. Global cubic cancellation would
  then force A to vanish too. Thus the grid costs at least 11.

The [full proof](bounds/README.md) derives both bounds and specifies
the finite identities checked on the residual projection. For the
other seven directions the [RR11 support bounds](../rr11/README.md#4-why-shorter-completions-cannot-work)
already suffice.

## Constructing witnesses

The [generator](construct.py) uses directed differences on lines
parallel to the vector increasing u and decreasing $V_{27}$.
Write H for RR11 row 413, with triple $(2,0,0)$ and support 15.

**C zero.** Twice H gives 100. For B nonzero start with RR11 row
414, translate by $2AB$ times the line direction and multiply
weights by B. Translation changes the first coordinate of the
starting row by twice the shift. All translated points remain
on the image in these three cases.

**C nonzero.** First build $(0,b,1)$ with $b=B/C$. Use both signs
$x,t=\pm1$ and set $u=xt$. The following rules use offsets as in RR11.

* On R take $V_{-2187}=xs$, $V_0=xw$, $U_{18}=0$ for both signs s
  and all ternary w. For $s=1$ put $m=w$ and $V_{27}+u=-x$.
  For $s=-1$ put $m=-b-w$ and $V_{27}+u=-xw^2$. Skip zero m.
  The indicated point is unique and has weight $-mt$.
* On G take each sign d with $U_0-V_6=xd$. Set $y=1$ if $d=b$
  and zero otherwise. Among the eight free coordinates set
  $V_9=xy$, $V_{27}=-x(1+y)-u$ and the other six to zero.
  Use weight $dt$.

This gives 16 residual and eight grid sites. For nonzero A add
$(2A/C)H$ before multiplying the entire result by C. Of the five
three-point lines of H, two residual lines and one grid line already
carry opposite nonzero weights on two sites. Adding a constant
nonzero weight on such a line cancels one site and introduces one,
leaving its support unchanged. The two untouched lines add three
points each. This realizes $19+11=30$.

A tempting shortcut was to translate all 24-point witnesses.
The image is not closed under that translation. Adjusting the
equal-sign residual intercept to retain membership in a trial for
111 broke the $U_0 u V_{27}$ moment. The line addition above avoids
that problem and meets both lower bounds.

## Reproduction and scope

Run `bash research/chapter19/rr12/replay.sh` from the repository root.
The construction is direct and uses no exhaustive support search.
The [review](review/README.md) checks membership, distinct sites,
pairings and all 5,456 monomials per row directly. The replay matches
the thirteen costs against the lower bounds. [Lean](formal/README.md)
proves the translation identities and solves the four grid moment
equations. The image calculations and minimum-support proofs are
external to Lean.
