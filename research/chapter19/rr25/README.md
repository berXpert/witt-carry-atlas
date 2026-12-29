# RR25 · The correction vanishes at offset 54

[Protocol](plan.md) · [Raw carry charts](carry/README.md) ·
[Forecast](forecast.txt) · [Independent audit](review/README.md) ·
[Lean](formal/README.md) · [Replay](replay.sh)

Base `8d26ee916bb5d3e211b3650a6390351fcd10997d`. The [protocol](plan.md)
`c94d434` proposed repeating the correction. Raw carry analysis and
symbolic reduction instead predicted its disappearance. Those numbers
were frozen at `3cffd0d` before the transformed census. The result
concerns the same 56 RR5 histories under common ternary substitutions,
through absolute degrees $6561+c$ and $10935+c$ at cut c.

## Two distinct failures of the recurrence

Write $B=1+t+t^2$ and $D_c$ for the series of compatibility costs
between the depth-32808 grid G and residual R. In each degree the
cost is the dimension of the quotient by the sum of their homogeneous
vanishing ideals. Subtract it from the two local reading dimensions
to obtain the joint dimension. Define $E_c=BD_{c-3}-D_c$.

$$
\boxed{D_{48}=D_{45},\qquad D_{51}=D_{48}+t+t^2,\qquad D_{54}=BD_{51}.}
$$

Thus $E_{48}=(t+t^2)D_{45}$ and $E_{51}=(t+t^2)(D_{45}-1)$, while
$$
\boxed{E_{54}=0\ne E_{45}=E_{36}=2t^2+6t^3+7t^4+4t^5+t^6.}
$$

Even using the measured $D_{51}$, repeating the old correction
predicts quadratic cost $19+8+1-2=26$. The observed cost is 28.
The longer step $D_{54}=BD_{45}-E_{45}$ also fails, already in
degree one because it misses the change at 51. The actual series is
$$
D_{54}=1+9t+28t^2+56t^3+84t^4+100t^5+97t^6+
75t^7+45t^8+20t^9+6t^{10}+t^{11}.
$$

## The first change comes at 51

At 48 the [RR22 zero-section theorem](../rr22/README.md) applies.
At 51 the grid still appends a free opposite pair. Twelve residual
parents now have two possible lifts each. On the equal-sign
depth-32805 chart the new pair is $(-x,x)$. This combination produces
a new linear class. Take the five observations in the [formal note](formal/README.md).
Two have identical old coordinates and different $U_{51}+V_{51}$.
The other three lie on a line after forgetting the new pair, but
their $U_{51}$ values sum to one. Hence an affine residual equation
must have zero coefficients on both new variables. The grid kills
their sum, leaving one new class represented by $U_{51}$.

For a control replace the pair by zero on R and deduplicate.
The [RR24 comparison](../rr24/formal/README.md) maps the actual and
control quotients to a common quotient. The [check](verify.py)
finds kernel dimensions $(1,0)$ in degrees one and two and $(0,0)$
otherwise. It verifies that $U_{51}$ and its homogenizing multiple
$ZU_{51}$ survive. Thus the discrepancy lasts exactly two degrees.
Lean proves the five-point detection and conditional degree-one
quotient splitting. The chart realization and higher-degree results
are external.

## Why the full product holds at 54

Set $a=-U_{54}-V_{18}+V_6$ and $b=U_{54}+V_{54}+V_{18}-V_6$.
The [carry derivation](carry/README.md) accounts for the negative
offset −27 reaching 54, as well as contributions from 45 and 51.
The grid has free a with $b=0$. For the residual fibers write
$x=U_{-2187},s=V_{-2187},w=V_0$ and $D=V_{27}-sxU_{27}$.

| Parents at 51 | Count | Allowed $(a,b)$ | Sites at 54 |
|---|---:|---|---:|
| Opposite 32805 | 324 | $(a,0)$ | 972 |
| Special 32814 | 324 | $(0,b)$ | 972 |
| Equal 32805 | 24 | All pairs | 216 |
| Mixed $w=0,D\ne V_{51}$ | 36 | All pairs | 324 |
| Mixed $w=0,D=V_{51},x=-s$ | 6 | $(a,0)$ | 18 |
| Mixed $w=0,D=V_{51},x=s$ | 6 | $(a,a)$ | 18 |

**A sufficient condition for zero correction.** Suppose the extended
grid is $G\times\mathbf F_3\times\{0\}$ and the extended residual
lies between $F\times\mathbf F_3\times\{0\}$ and
$R\times\mathbf F_3^2$ for some $F\subseteq R$. Then, coefficientwise,
$$
B D(G,F)\ \le\ D(G',R')\ \le\ B D(G,R).
$$
Indeed enlarging the residual shrinks its ideal and can only increase
the quotient dimension. At both endpoints b disappears modulo the
grid ideal. At the upper endpoint every residual equation specializes
at $b=0$ to an equation on $R\times\mathbf F_3$, and every such
equation lifts independently of b. At either endpoint reduce by
$a^3=aZ^2$. Interpolation in a separates the three coefficients in
degrees d, d−1 and d−2, giving the factor B.

After the prediction freeze we found a sufficient F consisting of
the first, third and fourth rows of the table. All 384 parents admit
the grid line. Direct restriction of the grid equations gives
$D(G,F)=D(G,R)$ in every degree, checked through stabilization.
The bounds coincide. This explains why the special and diagonal
fibers cannot reduce the product and makes no minimality claim for F.

## Prediction and tests

| Cut | Trials represented | Distinct sites | Cubic dimension | First full degree |
|---|---:|---:|---:|---:|
| 48 | 1,607,077,584 | 57,396,336 | 1,089 + 169 − 29 = 1,229 | 32 |
| 51 | 4,821,232,752 | 172,187,604 | 1,276 + 182 − 29 = 1,429 | 34 |
| 54 | 14,463,698,256 | 516,563,172 | 1,483 + 323 − 56 = 1,750 | 36 |

The [predictor](predict.py) uses RR24 for the unchanged residual
at 48. It pulls the [RR21 chart polynomials](../rr21/predict.py)
back along the four mixed labels $(D/s,V_{51}/s)$ at 51. The other
charts retain their parameters, including the two free trits on each
moving chart from 36 and 45 and the fixed equal-sign displacement
at 45. At 54 append the parameters in the table. On the exceptional
mixed label the formula $b=-(1+sx)a$ handles both signs. Products
reduce by the sign, ternary and Boolean equations of the parameter
boxes. Independent interpolation makes coefficient comparison exact.

Starting with constants, multiply by coordinate readings and retain
new independent vectors at each degree. In parallel generate the
grid-vanishing readings from restricted linear grid equations and
the quadratic $(U_0-V_6)^2-Z^2$. The other grid generators vanish
on the residual. Multiplication of just the newly added vectors
suffices since previous products are already present. The rank
difference gives each cost. Once the grid-vanishing readings span
all residual functions the remaining costs are zero. Grid dimensions
come from cumulative coefficients of $(1+t)^2 B^{c/3-1}$.

The [independent census](review/expected.txt) uses exact multiplicities
for the free grid tails. It checks all parent shapes, depth and
observed leading-trit descent, and direct Newton ranks through degree
four. The second calculation evaluates the ideal generators on the
regenerated residual keys through stabilization, checks the controls,
and verifies the forecasts through full interpolation. Both methods
share the selected histories and integer ghost implementation.
Run `bash research/chapter19/rr25/replay.sh` from the repository root.
