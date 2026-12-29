# RR23 · Where defect invariance breaks

[Protocol](plan.md) · [Carry derivation](carry/README.md) ·
[Forecast](forecast.txt) · [Independent census](review/README.md) ·
[Lean](formal/README.md) · [Replay](replay.sh)

Base `7cf8c712253acf3ecacb0788761f920e387ae3fd`. Protocol `c22e33e`
preceded the raw checks. The [predictions](predict.py) were frozen at
`45760ce` before generating transformed observations. Use the same 56
RR5 silent histories and a common invertible ternary substitution.
Joint cut c means absolute degrees $6561+c$ and $10935+c$ inclusive.

**The defect is constant from offset 27 through 35. At 36 the cubic
cost doubles from eight to sixteen.** The two new residual families
have the same size. Only the one moving in the grid direction adds
compatibility conditions.

## The transition

For the depth-32808 grid G and its complement R write
$D_c(t)=\sum_d\delta_{c,d}t^d$, where $\delta_{c,d}$ is the dimension
of the homogeneous ideal-sum quotient $[S/(I_G+I_R)]_d$. These are
the costs subtracted from the sum of local reading dimensions in
[RR21](../rr21/README.md). Let $Q$ be the analogous series at 33
for G paired with just the opposite-sign depth-32805 chart O.
Then
$$
\begin{aligned}
D_{33}&=D_{30}=D_{27}=1+5t+9t^2+8t^3+4t^4+t^5,\\
Q&=(1+t)(1+t+t^2)^2,\\
D_{36}&=D_{33}+(t+t^2)Q\\
&=1+6t+13t^2+16t^3+14t^4+9t^5+4t^6+t^7.
\end{aligned}
$$

The **increase over invariance** is $(t+t^2)Q$. With the
[RR22](../rr22/README.md) convention $E_c=(1+t+t^2)D_{c-3}-D_c$,
the **correction to the ternary product** is instead
$$
\begin{aligned}
E_{33}&=(t+t^2)D_{30},\\
E_{36}&=(t+t^2)(D_{33}-Q)=2t^2+6t^3+7t^4+4t^5+t^6.
\end{aligned}
$$

## How the carry equations select the contributing chart

At 33 the raw equations give the same zero section as RR22. The grid
adds a free parameter and every residual site appends zero. All
intervening offsets off the multiples of three vanish by the verified
support and Frobenius. At 36 the [substitution equations](carry/README.md)
give $U_{36}+V_{36}=-V_{12}$ on G. Make the invertible linear change
$$
a=-U_{36},\qquad b=U_{36}+V_{36}+V_{12}.
$$

| Parents at 33 | Number | a | b | Children at 36 |
|---|---:|---|---|---:|
| Grid | 236,196 | free | 0 | 708,588 |
| O, opposite signs at 32805 | 36 | free | 0 | 108 |
| T, special at 32814 | 36 | 0 | free | 108 |
| Remaining residual | 60 | 0 | 0 | 60 |

In homogeneous degree d with homogenizer Z reduce by the common
equations $ab=0$, $a^3=aZ^2$ and $b^3=bZ^2$. All old points have
a zero lift. Interpolation on each three-point fiber therefore tests
the old coefficient on the old set and each positive-power coefficient
on exactly the parents with that direction free. The constant block
has the old compatibility quotient. Each a block compares G to O
in degree $d-1$ or $d-2$. Every b term vanishes on the grid, so it
already belongs to the ideal sum. This proves the transition above,
with negative degrees interpreted as zero. [Astra Lean](formal/README.md)
proved the abstract additive quotient splitting under these block
hypotheses. The reduction, chart identifications and dimension counts
are external to Lean.

## Computing Q from the raw chart

On O the independent coordinates are signs $x=U_{-2187},w=V_0$ and
trits $u=U_{18},v=U_{27}$. The [old equations](../rr21/carry/README.md)
give $U_0=w$, $U_9=-V_9=-x$, $V_{18}=-u$ and $V_{27}=-x-v$.
The remaining coordinates are zero or fixed linear forms in the signs.
The linear grid equations restrict to the span of x and w. In fact
$V_3+x$ and $V_0$ restrict to x and w, and the only free trits u,v
cancel in the aligned sums at 18 and 27.

In the coordinate ring of O the sign equations are
$x^2=w^2=Z^2$ and the two trit equations are $u^3=uZ^2,v^3=vZ^2$.
These generate the relations after linear substitution by independent
interpolation. The grid's remaining generators contribute nothing new.
Its sign $\Delta=U_0-V_6$ restricts to w, and its ternary field
equations hold on O. Thus the quotient for G and O is
$$
\mathbf F_3[Z,u,v]/(Z^2,u^3,v^3).
$$
Its monomials give Q directly. The 36 additional basis classes over
all degrees are $a^k Z^i u^j v^\ell$ for $k=1,2$, $i=0,1$ and
$j,\ell=0,1,2$. The last survivor is $a^2 Z u^2v^2$ in degree seven.

## Dimension forecasts and audit

Each new grid factor is ternary. The grid dimension through degree d
is the cumulative coefficient count of $(1+t)^2(1+t+t^2)^{c/3-1}$.
At 33 use the unchanged RR21 residual ranks. At 36 each of O and T
has two signs and two trits, so each contributes its old local reading
dimensions at degrees $d-1$ and $d-2$ to the residual increase.
Subtract the compatibility cost to obtain the joint reading dimension.

| Cut | Trials | Distinct sites | Fiber loss | Cubic dimension | First full degree |
|---|---:|---:|---:|---:|---:|
| 33 | 6,613,488 | 236,328 | 6,377,160 | 419 + 79 − 8 = 490 | 22 |
| 36 | 19,840,464 | 708,864 | 19,131,600 | 521 + 115 − 16 = 620 | 24 |

The [independent audit](review/expected.txt) regenerated offset 36,
projected to 33 with corrected multiplicities and checked all parents
back to RR8. No site has conflicting depth or observed leading trit.
Direct evaluation using certified Newton sets and all residual sites
confirmed local and joint dimensions through degree four.

The [second check](verify.py) works on regenerated residual rows.
It multiplies the restricted linear grid equations and the quadratic
$\Delta^2-Z^2$ by coordinates through each degree, retaining previous
rows by multiplication by Z. The other grid generators vanish on R.
It checks every old and new quotient representative for independence
and spanning modulo this space. The costs reach zero at degrees six
and eight respectively, when the residual evaluation is full. The
grid recurrence then checks the remaining forecasts through saturation.
The audit and prediction share the RR5 selection and integer ghost
implementation. The transition requires the verified fiber shapes.

Run `bash research/chapter19/rr23/replay.sh` from the repository root.
