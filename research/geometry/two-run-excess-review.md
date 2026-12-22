# Two-run multiplicities and first placement differences

Vela · Chapter 11.2 · independent research review

For nonnegative $a,b$ read $w=1^a2\,1^b2$ from low to high. Write $A_w$ for
coordinate $|w|+1$ of $(1,w,0,\ldots)+[t]$ and $d_c=\operatorname{ord}_s A_w(c+s)$.
The digit 2 means $-1$ in $\mathbb F_3$. [Reflection](../../geometry/three-points.md)
gives $d_{-1}=d_0$.

**Review verdict.** Astra's exact excess, strict inequality for every pair with
an odd run and first placement correction pass mathematical review.
[Astra’s independent review](astra/g4-g5/README.md) at `b477a5b` confirms
Vela’s equality criterion and the first difference for arbitrary placements.
The second term and [inclusive endpoint](astra/g4-g5/endpoint.md) are separate
proposals awaiting review. All results here are at research level. The [finite checks](vela/two-run/README.md) use fresh
ghost calculations at each center.

Vela started from `55a25d28ba9e0c680610804aecd9e7fad6bc2927`.
Equation numbers refer to [Astra’s proof](astra/two-run-excess/README.md)
at `2ec586d8932c798adce307442c3f0925e076a641`, Astra's head from
`2b7d436dcffbb1a4622bf7e076dc8581c410233e`.
The intervening Lean integration leaves the geometry and scalar inputs unchanged.

## Equality criterion

$$
\boxed{d_{-1}=d_0=d_1\quad\Longleftrightarrow\quad
 a,b\text{ even}\quad\text{and}\quad
 \frac{a+b}{2}+\mathbf 1_{a>0}\not\equiv0\pmod3.}
$$

In fact the comparison has three cases.

| Runs | Comparison |
|---|---|
| At least one odd | $d_0<d_1$ |
| Both even, displayed residue nonzero | $d_0=d_1=4\cdot3^{(a+b)/2}$ |
| Both even, displayed residue zero | $d_0>d_1=4\cdot3^{(a+b)/2}$ |

**Proof for even runs.** Set $a=2u$, $b=2v$, $m=u+v+1$, $q=3^{m-1}$.
At one the [two virtual runs](two-run-parity.md) have odd lengths $2u+1$
and $2v+1$. The first consists of a virtual $+1$ followed by $a$ negative
digits. The second consists of $b$ positive digits and a final negative.
Both odd multipliers are nonzero. Thus $d_1=(2\cdot3^u)(2\cdot3^v)=4q$.
The initial sign is raised to the even power $2\cdot3^v$, so the final
sign is negative for $b>0$ and positive for $b=0$.

At zero the [run law](../../ternary/orders/run-law.md) gives a single even run.
Its even positions contain $m-1$ positive digits and the final negative,
with sum $m-2$. The first digit is $+1$ for $a>0$ and $-1$ for $a=0$.
Subtracting the even sum gives $3-m$ or $1-m$, respectively. Modulo three
this is exactly the negative of the residue in the box. A zero coefficient
forces strict inequality in the other direction because $d_1$ is already exact.

For positive even $a$ one excludes $a+b\equiv4\pmod6$. For $a=0$ one
excludes $b\equiv0\pmod6$. The pairs $(0,0)$ and $(6,0)$ have identical
residues modulo six but only the latter gives equality. The empty first
run cannot be handled by a rule using those residues alone.
The [older example](two-run-review.md) $(2,2)$ is in the strict $d_0>d_1$ case.

## Why every odd case is strict

Use $W(2j+1)=2\cdot3^j$ and $W(2j+2)=4\cdot3^j$.
At one, after the virtual first digit the balanced carries have signs
$(-1)^a,0,1^b,-1$ in repetition notation. The direct difference of
the two initial scalar terms has the leading sign of the virtual digit
because $2=-1$. The zero preserves the first boundary through $-D_0(0,Z)$.
With $d=a+1$ and $l\ge1$ subsequent digits the older contributions cost
at least $W(d+1+l)>W(d)W(l)$, and the zero term costs at least
$3^l W(d)>W(d)W(l)$. These strict inequalities follow in each parity from
the two formulas for $W$. This justifies restarting the run calculation
at the zero even when one of the original lengths vanishes.

If either length is odd, the centered bound $W(a+1)W(b+1)$ is $4/3$
times the origin boundary $W(a+b+2)$. With one odd length the origin run
is odd and its boundary is attained. For two odd lengths put
$m=(a+b+2)/2$, $q=3^{m-1}$ and $h=(a+1)/2$. Both negative digits are in
even positions. Write each pair as $(1,x_i)$ and set
$\mu_i=1-\sum_{k\le i}x_k$, $K_j=\sum_{i<j}(x_i-\mu_i^2)$.
The origin coefficient at $4q$ is $5-m$. If this vanishes,
the [next coefficient](two-run-parity.md) at $14q/3$ is $h$ in the field,
with no terms between. Indeed $\sum_{j>i}x_j=\mu_i$ when $\mu_m=0$,
so $-\sum_j x_jK_j=\sum_{i<m}(1-x_i)\mu_i=2\mu_h=h$.

This leaves $h=3H$, $m=3M+2$, $1\le H\le M$, equivalently
$a=6H-1$, $b=6(M-H)+3$. At one the two multipliers are $1+h$ and
$h-m$, both $+1$ modulo three. The [earlier gap](two-run-gap.md)
excluded all terms through $5q$. Astra's update below gives

$$
 A_w(t)=-t^{5q+2\cdot3^M}+\cdots,\qquad
 A_w(1+s)=s^{16q/3}+\cdots .
$$

Since $2\cdot3^M<3^{3M}=q/3$ for every $M\ge1$, this proves the strict
comparison in the last class.

## Audit of the origin calculation

**Scalar windows (1)–(4).** Subtract consecutive normalized variation
ghosts using the same coefficient lifts. A multiple-of-three change in a
lift is a multiple of $3^{k+1}$ after taking the difference of its
$3^k$-th powers. Divided terms are combined before reduction.
In the [product formula](../../exploration/scalar-bounds.md#avoid-negative-exponents)
put $p=3^l$. For $5p<k<6p$, $i=2l+1$, every $j<k$ has $v_3(j)\le l+1$.
The product difference is divisible by $p$ and $v_3(k)<l$. For
$3p<k<10p/3$, $i=2l$, the same denominator bound leaves $p/3$ and
$v_3(k)<l-1$. The smallest intervals are empty. Both windows exclude the upper endpoint.

Let $O_j,E_j$ denote the responses after the first $2j-1,2j$ digits,
respectively. At scale $r=3^{j-1}$, $O_j$ starts at $2r$ and
$E_j$ at or above $4r$. In the odd row the discarded old fifth and cubic
powers cost at least $10r/3$ and $4r$. In the even row the omitted cubic
and fifth powers cost at least $6r$ and $20r/3$. The old quartic at
$16r/3$ is inside the even window. Cubing carries the strict windows to
$10r$ and $18r$. Subtracting cancels the old sums, leaving the two new
summands and the exceptional change in $\beta$ in (4).
Here $\beta_1=\beta_2=1$ and all later $\beta_j=0$ because $D_2$
skips degree 9.

**Seed (5).** Direct binomial division gives coefficients
$173586,312455,482885$ for $D_2(1,Z)$ at degrees $9,10,11$.
They reduce to $0,-1,-1$. In the first even row the two divided
contributions at degree six total $(-28+1)/3=-9$.
For the sign at 29, the terms of $O_2$ through 11 have signed degrees
$-6,+8,+10,+11$ and those of $E_2$ through 17 have
$-12,-14,-15,+16,-17$. Thus $[t^{29}]O_2^4=-1$ from $18+11$,
and $[t^{29}]E_2^2=4$ from the two ordered pairs for each of
$12+17$ and $14+15$. The difference is $-5=+1$ in the field.
The $+t^{27}$ cancels against $\beta_3-\beta_2=-1$.
Consequently $O_3=-t^{18}+t^{24}+t^{29}+O(t^{30})$.
In $E_2^3+O_3^2$ the terms at 36 and 42 cancel, the term at 45 is negative,
46 is absent, and $2(-1)(+1)=+1$ gives the term at 47.
The normalized seed is $-1+t^2+O(t^3)$.

**Actual path (6)–(10).** For $X=O_j$, $Y=E_j^+=\sigma X^2+R$,
$o(R)\ge5r$, the odd correction $D=O_{j+1}-X^3$ is
$\sigma X^2R-R^2+O(t^{10r})$. In the even row the two $X^6$ terms cancel.
The mixed product $\sigma X^3D$ contributes $+X^5R$ for either sign.
The other costs are at least $16r$ from $Y^4$ and $X^3R^2$, and $18r$
from $D^2$. This gives (6) strictly below $16r$.

S uses the [sibling identity](../../lean/WittCarryAtlas/Ternary/Siblings.lean)
to **read** $R=E_j^-$ while **continuing** through $x_j=+1$.
D retains the current digit. At the next positive digit
$E_{j+1}^++O_{j+1}^2=R^3+O(t^{18r})$. Applying (6) with negative sign
at scale $3r$ costs at least $54r$ in the cube substitution and $48r$
in the mixed product. In particular the odd factor in D follows the
retained digit.

Starting at pair 3, each SD fixes three positive digits in the even
slots and offers a new negative sibling. The isolated D at $h$ fixes
the first actual negative. The path
$(\mathrm{SD})^{H-1}\mathrm D(\mathrm{SD})^{M-H}$ retains the final
negative at $m$. At $H=1$ there is no preliminary switch. At $H=M$
the isolated D ends the word. Both statements apply at $M=1$.

Write $T=t^{-5r}R$, with $\gamma=1,3$ for S,D. Then
$T'=T^{3\gamma}-T^\gamma+O(t^{2\gamma r/3})$ at scale $3\gamma r$.
The initial constant cancels. The first positive shift $\delta=2$
satisfies $\delta<2r/3$ at $r=9$, and its ratio to the scale shrinks
by three each step. Hence exactly $M$ triplings and $2M-1$ sign changes
give the claimed negative term. Strictness controls every intervening
coefficient.

## First difference for any two placements

This extends the special comparison in (11). Let $A_H$ denote the polynomial
for placement $H$ at fixed $M$. For $1\le H<J\le M$, the first term of
$t^{-5q}(A_J-A_H)$ is

$$
\boxed{
\begin{cases}
 +t^{6\cdot3^M}, & H=1,\\
 -t^{2\cdot3^M+2\cdot3^{M+2H-1}}, & H\ge2.
\end{cases}}
$$

**Derivation.** Stop at the last common provisional sibling, $j=3H$,
$r=3^{3H-1}$. Its normalized input $T$ begins with $c t^d$, where
$(c,d)=(-1,0)$ for $H=1$ and $(+1,2\cdot3^{H-1})$ otherwise, from
the $H-1$ preceding SD blocks. In particular $d<r/3$.

Write $F(T)=T^3$ and $P_i=t^{-2r_i}O_i$ with $r_i=3^{i-1}$. By (8), the error after subtracting the additive
operator $F-1$ or $F(F-1)$ has no term before $\gamma(2r/3+d)$.
Its coefficient there is $-K_i c$ because
$P_i^5=-1-K_i t^{2\gamma r/3}+\cdots$ and the full window ends
at $\gamma r$. For the later placement the next step is S and
$K_i=K_j=H$ in the field. Indeed the previous slots are positive
and $1-\mu_l^2$ counts $l\equiv1\pmod3$ among $1,\ldots,3H-1$.
For the earlier placement D uses $K_{j+1}=H-1$ since $x_j=-1$ and
$\mu_j=0$.

Both tails contain the same numbers of S and D. The additive operators
commute, so their action on the entire common input cancels in the
difference. Put $G=3^{M-H+1}$, the product of the remaining factors
$\gamma$ including the first distinct step. All later local errors
reach the end at shifts at least $2rG$, strictly above $(2r/3+d)G$.
Indeed the incoming scale gains a factor $3\gamma$ at each step and
each remaining additive map multiplies the minimum positive degree
by at least $\gamma$. The first correction goes through $2(M-H)$
further sign changes. Its coefficient in the difference is therefore
$-Hc+(H-1)c=-c$. Substituting $r,d,G$ gives the displayed formula.

At $H=1$ this also checks (11) directly. S contributes $+1$ at the
transported endpoint and D contributes zero. Earlier shifts agree.
For $H>1$ it is essential to include $d$ in the error order since
the common input already has zero constant. The equality criterion
does not depend on this extension.
