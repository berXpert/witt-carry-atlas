# Chapter 19 after RR39 · How much arithmetic information does a measurement contain?

**Verdict. The fifteen-unit laboratory has an independently predictive
dimension formula for a finite family. A general Riemann–Roch law
for Witt measurements remains open.** The decisive advance came in
RR21–25, when the right side was computed from local carry data before
the joint census. RR26–38 explain what this number leaves out.
[RR39](rr39/README.md) predicts a change of sign in the transition
and separates lost conditions from new ones.

[Chapter](README.md) · [Roadmap](ROADMAP.md) · [RR38 classification](rr38/README.md) · [Forecast comparison](rr38/assessment.txt)

## Which information is counted?

Fix the 56 fifteen-unit silent histories, the common ternary change
of parameter and an offset c. Let $X_c=G_c\sqcup R_c$ be the distinct
joint observations through $6561+c,10935+c$. For a set A write
$C_d(A)$ for polynomial readings of degree at most d and $H_A(d)$
for their dimension. The answer counts independent ternary readings.
There are $3^{H_A(d)}$ possible such functions. It says neither how
many original histories merged nor whether a specific target is one
of these functions.

Use the [compatibility complex](rr21/README.md) in degrees zero
and one, with S the homogenized polynomial ring and I the homogeneous
vanishing ideal. The arrow takes the difference of local lifts.
$$
\mathcal M_{c,d}=\left[C_d(G_c)\oplus C_d(R_c)
\longrightarrow [S/(I_{G_c}+I_{R_c})]_d\right].
$$
The [exact sequence](rr21/formal/README.md) makes this arrow onto
with kernel $C_d(X_c)$. Its Euler characteristic is sensitive to the
measurement. The earlier word complex has Euler characteristic
$N_d-|W|$ for a fixed ambient polynomial budget and word set, so it
cannot serve this purpose by itself.

## The formula and its independent inputs

Write $B=1+t+t^2$ and $D_c(t)=\sum_d\delta_{c,d}t^d$. At the twelve
tested offsets $24,27,\ldots,57$ the result is
$$
\boxed{\displaystyle
\chi(\mathcal M_{c,d})=H_{X_c}(d)=
\underbrace{[t^d]\frac{(1+t)^2B^{c/3-1}}{1-t}+H_{R_c}(d)}
_{\text{local geometry}}
-\underbrace{[t^d]D_c(t)}_{\text{arithmetic compatibility cost}} .}
$$

Exactness alone would merely name a missing dimension. The independent
content is the following calculation.

1. Grid pivot equations give two signs and $c/3-1$ free trits.
   Their reduced monomials give the first term, including the
   cumulative factor $1/(1-t)$.
2. Pull the jets back to the residual carry charts. Reduce powers by
   the sign, trit and Boolean equations. The dimension of the resulting
   degree-bounded span gives $H_{R_c}(d)$. The [RR25 predictor](rr25/predict.py)
   supplies the parent boxes for [RR39](rr39/predict.py).
3. Compute the cost by restricting grid equations to the same charts
   and reducing modulo their multiples. This uses local linear algebra
   and the arithmetic of the common substitution. It needs no measured
   joint rank. The following compressed description collects the
   verified transitions. The first two polynomials come from the
   [RR21 monomial bases](rr21/forecast.txt).

$$
\begin{aligned}
D_{24}&=1+4t+4t^2+t^3,\\
D_{27}=D_{30}=D_{33}&=1+5t+9t^2+8t^3+4t^4+t^5,\\
D_{36}=D_{39}=D_{42}&=D_{33}+(t+t^2)(1+t)B^2,\\
D_{45}=D_{48}&=D_{42}+(t+t^2)(1+t)B^3,\\
D_{51}&=D_{48}+t+t^2,\qquad D_{54}=B D_{51},\\
D_{57}&=D_{54}+t(1+t)B(1-t-t^2).
\end{aligned}
$$

At [30](rr22/README.md) the residual adds a zero section. At
[36](rr23/README.md) two equally large charts grow, but only the
one sharing the grid direction adds compatibility cost. At
[45](rr24/README.md) twelve displacements increase both local
spaces by equal amounts. At [51 and 54](rr25/README.md) a new
linear class and its homogenizing multiple precede a full ternary
product. The correction $BD_{c-3}-D_c$ agrees at 36 and 45 and
vanishes at 54. Repeating the previous correction would have given
26 instead of 28 in degree two. This failure matters for extrapolation.

| Cut | Cubic grid | Cubic residual | Cost | Joint readings |
|---|---:|---:|---:|---:|
| 24 | 193 | 30 | 1 | 222 |
| 27 | 256 | 79 | 8 | 327 |
| 36 | 521 | 115 | 16 | 620 |
| 45 | 921 | 169 | 29 | 1,061 |
| 51 | 1,276 | 182 | 29 | 1,429 |
| 54 | 1,483 | 323 | 56 | 1,750 |
| 57 | 1,711 | 350 | 55 | 2,006 |

At 57 each residual site lifts uniquely. The arithmetic equations
still change. The [frozen forecast](rr39/forecast.txt) separates
the three lost and two new cubic conditions. Independent direct
ranks agree through degree four. The [paired check](rr39/verify.py)
verifies all 39 rows through degree 38 using regenerated sites.

The [retrospective check](rr38/assessment.py) recomputes the grid
term and the transition polynomials and checks the 276 pre-RR39
degree rows using the archived local residual dimensions. That
comparison is a consistency check. The predictive evidence comes
from the earlier frozen forecasts and separate audits. RR21 used
27 for calibration and 24 as a neighboring test. The checks share
the history selection and integer ghost implementation. Some
structural explanations, including the sufficient subset at 54,
were found after prediction.

## What the later series contributes

| Cycles | Contribution to Chapter 19 |
|---|---|
| RR1–8 | Separate descent, target recovery and dimension. [RR8](rr8/README.md) needs degree four for the leading trit across signs even though many cubics are available. |
| RR9–20 | [RR9](rr9/README.md) gives the full dimension sequence on 26,376 sites. The later dual tests describe equations and their supports. The 415 missing cubic constraints and the eight gluing conditions count different spaces. |
| RR21–25 | Supply the independent arithmetic forecasts and conditional transition rules above. |
| RR26–28 | Determine how few observations preserve the defect. [RR28](rr28/README.md) gives 184 sites at actual 45 versus 182 in the control despite identical costs. |
| RR29–34 | Analyze restriction and joint realization. [RR34](rr34/README.md) derives a minimal cubic from slope cancellation even when the module dimensions agree. |
| RR35–38 | Separate intrinsic module data from coordinates. Three types become five when both the grid and the first cutoff are marked. This refines the realization cokernel, a different object from $D_c$. |

## What would close the gap?

The local computation still depends on chart descriptions specific
to this family. A family theorem needs explicit hypotheses on raw
carry data, a derivation of the charts and transition terms under
those hypotheses, and a proof valid beyond the listed cutoffs.
A proposed defect defined by subtracting the observed global rank
would fail the independence test. A target-recovery theorem would
additionally have to decide membership after descent.

The [RR39 graph criterion](rr39/README.md) gives a uniform step
when the grid adds a line and the residual adds two graph functions
with zero product. A family theorem still needs to derive which
extensions occur and how to compute their costs from the carries.
[RR40](ROADMAP.md#rr40--proposed-next-test) tests that issue at 60.

---

## Historical assessment after RR20 and subsequent updates

**Update after [RR37](rr37/README.md).** Even with every grid
observation fixed, the same three module types remain. The 108
support orbits show that the module loses information about the
placement of optional observations. The joint effect of pointwise
fixation and preservation of every paired cutoff remains open.

**Update after [RR36](rr36/README.md).** The three module types
persist when coordinate changes must preserve the grid ideal.
The selected readings leave room to modify the ambient maps,
including a construction that respects each paired cutoff. The
result allows grid permutations. Pointwise preservation is open.

**Update after [RR35](rr35/README.md).** Each zero-slice size at
actual 45 determines one coordinate orbit. The count of degree-one
directions whose linear multiples span dimension three distinguishes
all three profiles. Whether these same identifications respect the
grid is open. The general arithmetic defect law remains open too.

**Update after [RR34](rr34/README.md).** The carry charts and minimum
incidences now predict the extra cubic at 64 parents. Opposite slopes
have the same square, removing the difference that otherwise propagates
a quadratic relation. The resulting local criterion concerns the
presentation of the cokernel. A general defect formula is still open.

**Update after [RR33](rr33/README.md).** Multiplication detects a
difference that the Hilbert series misses. The 64-parent modules need
one additional cubic relation. The 66-parent modules need none. This
distinction survives linear coordinate changes. Deriving the difference
directly from carry equations remains open, as does the general identity.

**Update after [RR32](rr32/README.md).** Every tested minimum has
local obstruction classes that no child polynomial realizes in the
same degree. The compulsory half gives a common quotient by direct
interpolation. Additional terms occur only through degree three.
At actual 45 the 64- and 66-parent zero slices have different RR31
kernel series yet the same cokernel series. The exact sequence
separates polynomial realizability from the choice of local equations.

**Update after [RR31](rr31/README.md).** The intersection of the
three slice kernels survives in the joint quotient. At actual 45
the common parent obstruction over all minima has basis
$U_0U_{27}, ZU_0U_{27}$. Matching these readings globally costs
two and one additional degrees respectively. This provides a
concrete obstruction to combining local equations at fixed degree.
Its relationship to arbitrary tuples of local readings remains open.

**Update after [RR30](rr30/README.md).** All seven profiles have
kernels inside the same ten-dimensional graded module at both
parents. At 36 and in the control the kernels are generated by their
linear parts. At actual 45 new quadratic generators are necessary.
The signs give identical kernel pieces from degree three onward.
This describes the lost classes explicitly in these two transitions.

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
