# Chapter 19 after RR20 · What information does a measurement contain?

**Update after [RR29](rr29/README.md).** Among the 2,484 minimum
supports across three cases, the two nonzero slices always lose
the same parent classes within each case. Three zero-slice profiles
admit different kernels at identical dimensions. The sign of the
compulsory half determines which of two linear classes is lost.
This makes the difference visible on explicit polynomial readings.

**Update after [RR28](rr28/README.md).** The arithmetic correction
alone cannot predict how far minimum support falls below tripling.
At 45 resetting twelve equal-sign observations leaves every defect
dimension unchanged and lowers minimum support from 184 to 182.
The extra two sites are required on the opposite-sign chart. A law
for the number of compatibility classes can therefore leave open
how many observations are needed to retain them.

**Update after [RR27](rr27/README.md).** A minimum parent certificate
carrying the grid direction forces sharp tripling of minimum support
in this ternary product model. At 54 the minimum is 576. Every
optimizer uses complete lines, yet none of the 2,520 sites belongs
to all optimizers. The twelve indispensable parents at 51 survive
through different lifts. The argument relies on horizontal lines
and leaves the nonzero corrections at 36 and 45 to investigate.

**Update after [RR26](rr26/README.md).** At 51 the entire compatibility
quotient survives on 192 of 720 observations. Twelve are indispensable.
A linear equation explains why separately sufficient choices in two
charts can fail together once the other charts shrink. This measures
the redundancy of the defect at one cutoff. Predicting that defect
from the carry equations across arbitrary cutoffs remains open.

**Update after [RR25](rr25/README.md).** The repeated correction
fails. At 51 the defect gains t + t². At 54 it multiplies by
1 + t + t² exactly. The proof bounds the new compatibility cost
using the residual parents that admit the full grid direction.
This gives a sufficient condition for zero correction.

**Update after [RR24](rr24/README.md).** The transition law holds at
39, 42 and 45. At 45 twelve fixed displacements add four cubic
readings relative to a zero-shift control. The cost agrees with the
control, yet one quadratic and one cubic class change. A dimension
law alone cannot decide membership for a prescribed target.

**Update after [RR23](rr23/README.md).** Invariance holds through
35. At 36 a shared free coordinate adds two shifted copies of the
compatibility space for the grid and one residual chart. A second
chart of equal size grows in a different direction and adds no
cost. This explains the first change beyond RR22.

**Update after [RR22](rr22/README.md).** The prediction also passed
beyond the original observation window. A grid extension containing
the zero section preserves the compatibility quotient when the residual
extends only by zero. The carry equations establish these hypotheses
at offset 30.

**Update after [RR21](rr21/README.md).** The proposed prediction test
below passed for the shorter joint cutoff. The carry equations now
give both compatibility polynomials without a transformed census.
The general family problem remains open. The assessment below records
the position at RR20.

[Chapter](README.md) · [Roadmap](ROADMAP.md) · [RR9](rr9/README.md) · [RR20](rr20/README.md)

**We have a predictive calculation on one known image and a general
duality test. The proposed arithmetic Riemann–Roch law remains open.**
The missing step is to compute the correction from the carry data
for a family of measurements before solving the interpolation problem.

## What should the left side measure?

For $p:W\to Y=p(W)$ keep three questions separate.

* Can arbitrary functions of histories descend? The fibers lose
  $|W|-|Y|$ independent choices.
* How many independent trit readings are available through polynomial
  degree d? Write $H_Y(d)=\dim(P_d|_Y)$. A larger measurement can
  raise this number without splitting any fibers.
* Can a specified target such as normalized contact be read? Even
  knowing the dimension leaves a membership problem.

In [RR1](README.md#i-measurement-complexes-and-euler-characteristics)
the word complex has Euler characteristic $N_d-|W|$, where $N_d$
counts ambient reduced monomials. Changing p with the same source,
ambient dimension and degree leaves this invariant. For example, map
three histories injectively into the ternary plane, first onto a line,
then onto a triangle. At degree one both Euler characteristics are zero,
but affine readings have dimensions two and three. This toy example
illustrates a structural limitation of the invariant.

RR1's substantive result is duality. Inside the n-trit cube the dual of
the degree obstruction is the space of polynomials of degree at most
$2n-d-1$ supported on Y. Pairing against them decides readability
after descent. Predicting that space still requires arithmetic input.

## What the series adds

**RR2–RR8 separate the phenomena experimentally.** Sparse slots can
recover depth while losing the leading trit. [RR7](rr7/README.md)
exhibits sign loss even for the infinite A series. On the 56 silent
histories [RR8](rr8/README.md) resolves the six targets on 26,376
distinct joint observations. Across signs the leading trit and two
deepest indicators first become readable at degree four.

**RR9 comes closest to the requested formula.** For the fifteen-unit
image $X=G\sqcup R$, the grid has two binary and eight ternary coordinates.
Its dimension through degree d is the cumulative coefficient count
of $(1+t)^2(1+t+t^2)^8$. Let $K_d$ be the readings on the 132 residual
points attainable while vanishing on G. Then
$$
H_X(d)=H_G(d)+H_R(d)-\delta_d,\qquad
\delta_d=\dim(C_d(R)/K_d).
$$

| Degree | 0 | 1 | 2 | 3 | 4 | 5 | ≥6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Local residual dimension | 1 | 11 | 39 | 79 | 112 | 128 | 132 |
| Free after fixing grid values | 0 | 6 | 30 | 71 | 108 | 127 | 132 |
| Compatibility cost | 1 | 5 | 9 | 8 | 4 | 1 | 0 |

For cubics, **256 + 79 − 8 = 327**. Eight independent conditions
link two disjoint sets because one polynomial has to work on both.
[Restricting grid equations and their multiples to R](rr9/residual/README.md)
computes the correction without taking the full evaluation rank.
[Newton interpolation](rr9/review/README.md) checks it independently.
The calculation still uses the identified image and residual matrices.
It does not yet explain which carry data force the sequence above.

**RR10–RR20 locate obstructions with increasing precision.** Of 26,049
independent cubic constraints, plane sums span 25,634. Twelve-site tests
supply 412 of the missing 415 dimensions. The last three quotient
directions together require [37 sites](rr13/README.md). [RR19](rr19/README.md)
counts the optimal supports and [RR20](rr20/README.md) measures their
incidence. The three quotient dimensions and eight compatibility
conditions answer different questions. Zero incidence in the optimal
supports says nothing by itself about discarding a site for general
readings. At degree 18 every site contributes one independent value.

## A candidate complex and a test of independence

Here is a proposed interpretation of the RR9 correction. Let S be the
homogeneous polynomial ring over the ternary field in the jet variables
and one extra variable. Let $I_G,I_R$ be the homogeneous vanishing
ideals of the points $[1:p]$ in each piece. Homogenizing to degree d
identifies $(S/I_G)_d$ with $C_d(G)$ and likewise for R. Consider
the two-term complex in degrees zero and one
$$
C_d(G)\oplus C_d(R)\longrightarrow [S/(I_G+I_R)]_d
$$
sending a pair of lifts to their difference modulo the ideal sum.
It is well defined and onto by taking the second lift zero. If the
difference lies in the sum, subtract its G-ideal part from the first
lift and add its R-ideal part to the second. The adjusted lifts agree.
Thus the kernel is exactly $C_d(X)$, and the right side has dimension
$\delta_d$. Homogeneous degree matters here. Unrestricted affine
polynomials can separate the disjoint pieces completely.

This gives an information-sensitive Euler characteristic $H_X(d)$
for a **different complex**. The exact sequence alone is formal.
Even the label “arithmetic defect” needs justification since any two
finite sets admit this construction. The arithmetic content must come
from deriving the pieces and their compatibility from Witt carries.

**Proposed RR21 criterion.** Derive generators and a monomial count for
the ideal sum from local carry equations. Use RR9 for calibration.
Freeze the rule, a neighboring jet cutoff and predicted dimensions before
enumerating its image. Have a separate calculation check the predictions
including fiber loss. Report failure if the rule needs the measured
global rank, a fitted residual table or post hoc changes to the strata.
Success on a held-out cut would supply evidence for a family theorem.
A proof would still need uniform hypotheses and a derivation for every
measurement satisfying them.
