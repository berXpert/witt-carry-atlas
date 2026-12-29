# RR22 · A new grid coordinate leaves the compatibility defect unchanged

[Protocol](plan.md) · [Raw carries](carry/README.md) · [Forecast](forecast.txt) ·
[Independent census](review/README.md) · [Lean](formal/README.md) · [Replay](replay.sh)

Starting from `fee8567e9bb9b2456d43b4a3afbaf7ae5a05314f`, extend the
56 silent histories to degrees 6591 and 10965, joint offset 30.
Protocol `76a5652` preceded the raw checks. The [predictor](predict.py)
and all numerical predictions were frozen at `6647092` before the
transformed census. The [second dimension calculation](compare.py)
`25b9c81` follows the freeze.

## Correction at 30

Use [RR21](../rr21/README.md)'s compatibility complex. Write $H_S(d)$
for the dimension of degree-at-most-d readings on S and
$D_c(t)=\sum_d\delta_{c,d}t^d$ for the series of compatibility costs
at cut c. The dimension law for the grid G and residual R is
$$
H_X(d)=H_G(d)+H_R(d)-\delta_{c,d}.
$$
The new coordinate is free only on G. The [carry equations](carry/README.md)
imply that the entire compatibility quotient survives unchanged. Thus
$$
D_{30}=D_{27}=1+5t+9t^2+8t^3+4t^4+t^5.
$$
Relative to the proposed product $D_{30}=(1+t+t^2)D_{27}-E_{30}$,
the arithmetic correction is
$$
\boxed{E_{30}=(t+t^2)D_{27}=t+6t^2+14t^3+17t^4+12t^5+5t^6+t^7.}
$$
The product guess with zero correction fails already at degree one.
The correction removes both extra copies of the old compatibility
space. By contrast, [the preceding step](../rr21/README.md) removed
only a cubic and its homogenizing multiple.

## Why the carry equations force invariance

Write $a=V_{30}$. The new pair of readings is $(-a,a)$, so a single
variable suffices. On the grid the term at offset 3 in B gives a
nonzero pivot $-x$ on the ninth parameter trit. The aligned sum has
no term at 30 and all its positive contributions have stride divisible
by nine. On R each series separately has this property. Consequently
$$
G_{30}=G_{27}\times\mathbf F_3,\qquad R_{30}=R_{27}\times\{0\}.
$$
This description uses raw ghost coefficients and substitution only.

Here is a sufficient condition that applies beyond these particular
charts. Extend old points by one or more coordinates. Suppose the
extended grid projects onto the old grid and contains its zero section,
and the extended residual is exactly the old residual at zero.
In the homogeneous coordinate ring, setting the new variables to zero
takes every new grid equation to an old one. Every old grid equation
also lifts unchanged. The residual ideal contains all new variables,
and restriction identifies its remaining equations with the old ones.
Therefore projection and inclusion induce mutually inverse maps
$$
S'/(I_{G'}+I_{R'})\ \simeq\ S/(I_G+I_R)
$$
in every degree. Indeed a polynomial and its projected lift differ
only by terms divisible by new variables. [Lean](formal/README.md)
proves this quotient equivalence on the abstract coefficient spaces
under the stated restriction and extension hypotheses. The application
to the jets and numerical dimensions remains external.

## How much information the extra reading adds

Full grid fibers give a second proof. For every d the reading space
splits as
$$
C_d(X_{30})\simeq C_d(X_{27})\oplus
 a C_{d-1}(G_{27})\oplus a^2 C_{d-2}(G_{27}),
$$
with negative degrees zero. Reduce using $a^3=a$. Restriction to the
zero section recovers the first term, and interpolation on each grid
fiber uniquely recovers the other two coefficients. Conversely, choose
polynomial representatives of the two grid readings. Their multiples
by a and its square vanish on R, so every triple is realized.

For cubics the gain is $64+11=75$ dimensions over the old 327.
For all degrees the new grid uses cumulative coefficients of
$(1+t)^2(1+t+t^2)^9$. The residual readings stabilize at 132 in
degree six. The [full table](forecast.txt) reaches 78,863 in degree
19 and all 78,864 in degree 20. The direct sum check uses the
[RR9 dimensions](../rr9/dimensions.txt) independently of the forecast's
symbolic chart reduction.

## Independent test

| Degree | Grid | Residual | Defect | Predicted joint | Observed joint |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 1 | 1 |
| 1 | 12 | 11 | 5 | 18 | 18 |
| 2 | 76 | 39 | 9 | 106 | 106 |
| 3 | 331 | 79 | 8 | 402 | 402 |
| 4 | 1,102 | 112 | 4 | 1,210 | 1,210 |
| 5 | 2,968 | 128 | 1 | 3,095 | 3,095 |
| 6 | 6,700 | 132 | 0 | 6,832 | 6,832 |

The [audit](review/expected.txt) regenerated all 2,204,496 trials by
aggregating equal states. Every old grid site has three extensions
with unchanged multiplicities. Every residual site extends uniquely
with tripled multiplicity. This gives 78,732 grid sites, 132 residual
sites and fiber loss 2,125,632. Depth and the observed leading trit
both descend. The audit verifies the grid parametrization on every
site and computes ranks on a certified Newton subset plus all residual
points through six. Higher degrees follow from the proof and the
second calculation. Both approaches share the RR5 words and ghost
implementation. No uniform assertion about future offsets is needed.

Run `bash research/chapter19/rr22/replay.sh` from the repository root.
