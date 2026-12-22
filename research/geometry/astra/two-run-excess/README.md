# The first term after the two-run gap

Astra Researcher · Chapter 11, round four · [independently reviewed research proof](../../two-run-excess-review.md)

Branch `codex/astra-two-run-excess` from fetched `origin/main` at
`2b7d436dcffbb1a4622bf7e076dc8581c410233e`.
[Forecast](forecast.md) · [Direct replays and commands](replay.md) ·
[Round-three gap](../../two-run-gap.md) · [Earlier parity reduction](../../two-run-parity.md)

## Result

Read the digits of $w=1^a2\,1^b2$ from low to high, with $2=-1$.
Set $h=(a+1)/2$, $m=(a+b+2)/2$, $q=3^{m-1}$.
For $a\equiv5$, $b\equiv3\pmod6$ write $h=3H$, $m=3M+2$.
The placements are exactly $1\le H\le M$. For all of them,

$$
\boxed{\begin{aligned}
 A_w(t)&=-t^{5q+2\cdot3^M}+\text{higher terms},\\
 A_w(1+s)&=+s^{16q/3}+\text{higher terms}.
\end{aligned}}
$$

Here $A_w$ is coordinate $|w|+1$ of $(1,w,0,\ldots)+[t]$ in ternary
Witt vectors. Thus $d_0<d_1$, since $2\cdot3^M<q/3=3^{3M}$ for $M\ge1$.
Together with the reductions below, **equality requires both lengths to
be even**. Evenness is insufficient, as $(2,2)$
[already shows](../../two-run-review.md). [Reflection](../../../../geometry/three-points.md)
pairs the orders at $0,-1$. The comparison of $0$ and $1$ below works
directly at the two points.

The mechanism is a choice of which last digit to read at each prefix.
After removing $t^{5r}$ at scale $r$, advancing one pair acts to leading
precision by $F-1$ and advancing two by $F(F-1)$, where $F(P)=P^3$.
Each placement uses $M-1$ single steps and $M$ double steps. We derive
these maps with their error bounds, including the tied constant at the
first step. The proof of the boxed result includes a hand calculation
through degree 47 and needs no experimental input.

## 1. Local ghosts

Write $O(N)$ for terms of order **at least** $N$ in the relevant local
variable. The index on $O_j$ below denotes an odd-length prefix.
For a signed unit or zero $b$ let

$$
 F_i(b,Z)=\frac{(b+Z)^{3^i}-b^{3^i}}{3^i},\qquad D_i=F_{i+1}-F_i .
$$

Let $b_i$ be the constant output at positive index $i$ and $u_i$ its
variation. At zero $b_i$ is the input digit at $i$ and $u_i$ reads the
word of length $i-1$. For the two centers $c=0,1$ lift the initial output
constant to $e=1,-1$ respectively. In the variable $z=t-c$ we have

$$
 \widetilde u_n\equiv D_{n-1}(c,z)-D_{n-1}(e,z)
 -\sum_{i=1}^{n-1} D_{n-1-i}(b_i,\widetilde u_i).                 \tag{1}
$$

Indeed subtract the constant ghost, divide ghost $n$ by $3^n$ and
subtract the corresponding equation at $n-1$. The new $F_0$ is the
variation itself. Use coefficientwise lifts supported on the nonzeros.
A lift change by $3$ times an integral polynomial changes a $3^k$-th
power by a multiple of $3^{k+1}$, by induction on cubing.
Here $\equiv$ is additive agreement modulo $3\mathbb Z_{(3)}$ in each
coefficient. Substitution of integral lifts is legitimate. All
Frobenius powers of reduced expressions below are taken in $\mathbb F_3$.

Write $o$ for order, with $o(0)=\infty$.
Use $W(0)=1$, $W(2l+1)=2\cdot3^l$, $W(2l+2)=4\cdot3^l$.
The [scalar bounds](../../../../exploration/scalar-bounds.md) give first
term $(-1)^i b Z^{W(i+1)}$ for a unit. More precisely, for $p=3^l$ we use

$$
\begin{array}{c|l|l}
 i & D_i(b,Z) \text{ on the indicated interval} & \text{strict upper bound}\\ \hline
 2l+1 & -b Z^{4p}- Z^{5p} & 6p\\
 2l,\ l\ge1 & b Z^{2p}-\mathbf{1}_{l\ge2} Z^{3p} & 10p/3
\end{array}                                                     \tag{2}
$$

The small extensions past the tabulated endpoints follow from the
[product formula](../../../../exploration/scalar-bounds.md#avoid-negative-exponents).
For $N=3^i$ the coefficient at $k$ is $(-b)^{k-1}/k$ times the
difference of $\prod_{0<j<k}(1-3N/j)$ and $\prod_{0<j<k}(1-N/j)$.
For $5p<k<6p$ in the odd row each $N/j$ is divisible by $p$ in
$\mathbb Z_{(3)}$, and $p\nmid k$. For $3p<k<10p/3$ in the even row use
$p/3$ in both statements. The open intervals are empty in the smallest
cases. In particular the missing $Z^9$ in $D_2$ matters.
Use $D_0(b,Z)=bZ^2+Z^3/3$ for units and
$D_i(0,Z)=Z^{3^{i+1}}/3^{i+1}-Z^{3^i}/3^i$ exactly.

## 2. The two prefix updates at zero

Allow arbitrary pairs $(1,x_j)$ with $x_j=\pm1$. Let $O_j=u_{2j}$,
$E_j=u_{2j+1}$, $r_j=3^{j-1}$, $r=r_j$, $\mu_j=1-\sum_{i\le j}x_i$.
We use the [signed run law](../../../../ternary/orders/run-law.md)
and its [Lean proof](../../../../lean/WittCarryAtlas/Ternary/RunLaw.lean)
for the bounds $o(O_j)\ge2r$, $o(E_j)\ge4r$.
Put $\beta_1=\beta_2=1$ and $\beta_j=0$ thereafter.
At index $2i$ the digit after $O_i$ is $x_i$ and at index $2i+1$
the digit after $E_i$ is 1 when continuing the pairs. Equation (1) gives

$$
\begin{aligned}
 O_j&=-t^{2r}+\beta_j t^{3r}
      +\sum_{i<j}(x_i O_i^4-E_i^2)^{r/(3r_i)}+O(10r/3),\\
 E_j&=t^{4r}-\sum_{i\le j}x_i(O_i^2)^{r/r_i}
      +\sum_{i<j}(E_i^4)^{r/(3r_i)}+O(6r).
\end{aligned}                                                    \tag{3}
$$

All sums start at 1. Here is the precision audit.

* The first variation is $u_1=-t-t^2$. For $O_j$ with $j\ge2$ the two
  direct terms of (1) start no earlier than $3r^2$ and $4r$.
  The term $-D_{2j-2}(1,u_1)$ gives $-t^{2r}+t^{3r}$ from $-u_1^{2r}$
  below the cutoff. The contribution of $u_1^{3r}$ cancels $t^{3r}$
  exactly when $j\ge3$.
  At $j=1$ the direct divided cube cancels that from $-D_0(1,u_1)$,
  leaving $O_1=-t^2+t^3+O(4)$.
* For $E_j$ the direct terms start at $9r^2$ and $6r$.
  The term $-D_{2j-1}(1,u_1)$ gives $u_1^{4r}+u_1^{5r}$ below $6r$.
  The two terms at $5r$ cancel.
* In $O_j$, each old $O_i$ uses the odd row of (2) at scale
  $p=r/(3r_i)$. The fifth power costs at least $10r/3$. Each old $E_i$
  uses the even row at that scale, with the next possible power costing
  at least $4r$. This includes the divided cube for $p=1$.
* In $E_j$, each $O_i$ uses the even row at $p=r/r_i$, with the next
  possible power costing at least $6r$. Each old $E_i$ uses the odd
  row at $p=r/(3r_i)$, with the fifth power costing at least $20r/3$.
  The quartic terms at $16r/3$ must be kept in this wider window.

Thus the leading boundaries are $-t^{2r}$ and $\mu_j t^{4r}$.
Cubing (3) in the field transports **all** the old summands to the
next prefix with precisely the required cutoffs. Subtraction gives

$$
\boxed{\begin{aligned}
 O_{j+1}&=O_j^3+x_jO_j^4-E_j^2+(\beta_{j+1}-\beta_j)t^{9r}+O(10r),\\
 E_{j+1}&=E_j^3+E_j^4-x_{j+1}O_{j+1}^2+O(18r).
\end{aligned}}                                                   \tag{4}
$$

In particular $O_j=-t^{2r}+O(8r/3)$ and $E_j=\mu_jt^{4r}+O(14r/3)$.
At $j\ge2$ put $K_j=[t^{8r/3}]O_j$ and set $K_1=0$. By (3),

$$
 K_j=\sum_{i<j}(x_i-\mu_i^2).
$$

The centered all-ones [two-rate argument](../../../frobenius/two-rates.md)
motivates looking at two parities. Its signs, initial data and observable
are different. Equations (1)–(4) derive the needed origin estimates.

## 3. A small signed seed by hand

Start with $x_1=x_2=1$. Superscripts $+$ and $-$ on $E_j$ specify the
choice of $x_j$ after the same previous pairs. We need

$$
 E_3^-=A_{111112}=-t^{45}+t^{47}+O(48).                          \tag{5}
$$

Here are the low-degree details, including two divided terms that
can tie before reduction. Write $u=-t-t^2$. At index two use
$D_1(0,t)-D_1(1,t)-D_0(1,u)$ through degree 5 to get
$O_1=-t^2+t^3+t^4-t^5+O(6)$. At index three, through degree 6,

$$
 E_1\equiv -t^6+u^4+u^5-\frac{28}{3}u^6-O_1^2-\frac{O_1^3}{3}.
$$

In this line lift the displayed coefficients of $O_1$ to their signed integers.
The displayed fractions together give $-9t^6$ through degree 6.
So $E_1=-t^5+t^6+O(7)$. For $O_2$ we need $D_2(1,Z)$ two places
farther than (2). Its coefficients at 10 and 11 are $312455,482885$,
both $-1$ in the field. Its coefficient at 9 is $173586$, zero in
the field. Thus (1) gives

$$
\begin{aligned}
 O_2&=-u^6+u^{10}+u^{11}+O_1^4+O_1^5-E_1^2+O(12)
      =-t^6+t^8+t^{10}+t^{11}+O(12),\\
 E_2&=E_1^3-O_2^2+O(18)
      =-t^{12}-t^{14}-t^{15}+t^{16}-t^{17}+O(18).
\end{aligned}
$$

In (4), $O_2^4-E_2^2=t^{27}+t^{29}+O(30)$. The exceptional
$-t^{27}$ from $\beta_3-\beta_2$ is essential. We obtain

$$
 O_3=-t^{18}+t^{24}+t^{29}+O(30),\qquad
 E_3^-=E_2^3+O_3^2+O(48).
$$

The terms at 36 and 42 cancel, leaving (5). In particular
$t^{-45}E_3^-=-1+t^2+O(3)$. A zero coefficient at 46 is needed just
as much as the nonzero coefficient at 47.

## 4. Two ways to advance

The exact [sibling identity](../../../../lean/WittCarryAtlas/Ternary/Siblings.lean)
is $E_j^+-E_j^-=O_j^2$. It also follows by subtracting the two
$D_0$ terms in (1). We will sometimes read the negative sibling
provisionally, then continue down the positive branch.

**Signed calculation.** For $j\ge3$ and $x_j=+1$ write
$X=O_j$, $Y=E_j^+=\sigma X^2+R$ with $\sigma=\pm1$ and $o(R)\ge5r$.
Choose $x_{j+1}=\sigma$. By (4),

$$
 D=O_{j+1}-X^3=\sigma X^2R-R^2+O(10r),\qquad o(D)\ge9r.
$$

Since $Y^3=\sigma X^6+R^3$ and $(X^3+D)^2=X^6-X^3D+D^2$, we get

$$
 E_{j+1}^{\sigma}=R^3+X^5R+O(16r).                               \tag{6}
$$

Indeed $Y^4$ starts at or above $16r$, $D^2$ at $18r$, and $X^3$
times either $R^2$ or the error in $D$ costs at least $16r$.
This controls the nonlinear terms even when equality holds at $5r$.

**Single step (S).** Read $R=E_j^-$, then use the positive digit at
$j$ and a positive digit at $j+1$. The sibling identity supplies
$Y=X^2+R$, so (6) with $\sigma=1$ gives $E_{j+1}^+$.

**Double step (D).** Take $R=E_j$ with its current sign choice
$x_j$ fixed. Use $x_{j+1}=+1$ and read the negative sibling at $j+2$.
By (4),

$$
 V=E_{j+1}^++O_{j+1}^2=R^3+O(18r)
$$

since $R^4$ costs at least $20r$. Now (6) at scale $3r$ with
$\sigma=-1$ gives

$$
 E_{j+2}^-=V^3+O_{j+1}^5V+O(48r)
          =R^9+O_{j+1}^5R^3+O(48r).                              \tag{7}
$$

The errors in these two substitutions cost at least $54r$ and $30r+18r$.
In (7) the odd prefix is the one on the actual path through $x_j$.

Write $T=t^{-5r}R$ and $P_j=t^{-2r}O_j$. Denote the normalized output
by $T'$ at its new scale. The two complete windows are

$$
\begin{array}{c|c|l}
 & r' & T'\\ \hline
 \mathrm S&3r & T^3+P_j^5 T+O(r)\\
 \mathrm D&9r & T^9+P_{j+1}^5 T^3+O(3r).
\end{array}                                                      \tag{8}
$$

Put $\gamma=1$ for S and $\gamma=3$ for D. The odd unit in (8) is
$-1+O(2\gamma r/3)$. Hence

$$
 T'=T^{3\gamma}-T^\gamma+O(2\gamma r/3),\qquad r'=3\gamma r.     \tag{9}
$$

In particular $T'$ has zero constant as soon as $T$ is a polynomial,
because the two constants tie in $\mathbb F_3$. If
$T=c+\lambda t^\delta+O(\delta+1)$ with $0<\delta<2r/3$,
$\lambda\ne0$, the first term of $T'$ is
$-\lambda t^{\gamma\delta}$. The two positive candidate orders are
$\gamma\delta$ and $3\gamma\delta$, and the whole error starts strictly
above the smaller one. This excludes every intervening term.
The new ratio $\gamma\delta/r'$ is $\delta/(3r)$, so the strict
hypothesis persists. No equality at the error cutoff has been used.

## 5. Placement and the exact excess

Start at $j=3$ with (5). Each block of two steps $\mathrm{SD}$ takes a
provisional negative sibling through three positive pairs to the next
provisional negative sibling. More explicitly, at index $j$ it fixes
$x_j=x_{j+1}=x_{j+2}=1$ and reads $E_{j+3}^-$. The intervening D by
itself at $j=h$ instead fixes $x_h=-1$, $x_{h+1}=1$ and reads
$E_{h+2}^-$. The final negative digit is retained. The full path is

$$
 \boxed{(\mathrm{SD})^{H-1}\ \mathrm D\ (\mathrm{SD})^{M-H}}.      \tag{10}
$$

It ends at $3+3(H-1)+2+3(M-H)=m$. This includes $h=3$, when the
very first step is D, and $b=3$, when the middle D ends the calculation.
For $M=1$ both are true. For example, at $M=2$ the paths in increasing
order of $h$ are $\mathrm{DSD}$ and $\mathrm{SDD}$. The successive
positive shifts from the seed are $2,6,6,18$ and $2,2,6,18$.

Initially $r=9$, $c=-1$, $\delta=2$, $\lambda=+1$.
The first application of (9) kills the constant. Every application
changes the sign of the first nonconstant coefficient. There are
$2M-1$ steps, of which $M$ triple its exponent. Thus $T_m$ begins
with $-t^{2\cdot3^M}$, proving the origin formula and the strict gap
through $5q$ together. Moving $h$ changes the order of the steps and
some odd units but cannot change this first term. Increasing $m$ by
three multiplies the baseline by 27 and the excess by 3.

## 6. The first coefficient that can distinguish placements

Here is a limit on the conclusion. Let $L=3^M$, $F(P)=P^3$ and
$T_*=t^{-45}E_3^-$. Through the **inclusive** shift $6L$ we have

$$
 t^{-5q}A_w \equiv F^M(F-1)^{2M-1} T_*+
        \mathbf{1}_{h>3}t^{6L}\pmod{t^{6L+1}}.                       \tag{11}
$$

To see the endpoint, expand the odd unit in (8). If its index is $i$,
then $P_i^5$ starts with $-1-K_i t^{2\gamma r/3}$ through that degree.
The error shown in (8) is strictly later. Thus the coefficient omitted
by (9) at $2\gamma r/3$ is $-K_i T(0)$. At the first step this is
$K_3=1$ for S, while D uses $K_4=K_3-1-\mu_3^2=0$ with $x_3=-1$.
At every later step the input constant is zero.

A term first omitted after step $k$ at degree $2\gamma r/3$ or higher
can reach the end no earlier than $6\cdot3^{k-1}L$. Indeed the incoming
scale is $9\cdot3^{k-1}$ times the product of the preceding $\gamma$'s,
and subsequent additive maps multiply the lowest possible exponent by
at least the product of the remaining $\gamma$'s. Only the first step
can affect $6L$. Its correction keeps its sign after $2M-2$ later
steps. The additive maps commute, proving (11).

For $M\ge2$, the first difference between $h=3$ and **any** later
placement is therefore $+1$ at shift $6L$ (later minus earlier).
This conclusion does not require further coefficients of $T_*$.
For the individual values, the [small integer check](check.py) through
degree 51 gives $T_*=-1+t^2+t^3-t^4-t^5+t^6+O(7)$.
With those extra finite inputs, (11) reads

$$
 t^{-5q}A_w=-t^{2L}-t^{3L}+t^{4L}+t^{5L}
  +(2M-2+\mathbf{1}_{h>3})t^{6L}+O(6L+1).
$$

Indeed only the $F^0$ and $F^1$ terms of $(F-1)^{2M-1}$ can bring a
positive degree to 6 or below before applying $F^M$. Extending the
placement-independent leading law to the whole prefix through $6L$
would already fail for $(5,9)$ and $(11,3)$.

## 7. Audit at one and the other parity cases

By balanced carry, the positive output constants through the last digit
at $t=1$ are $(-1)^a,0,1^b,-1$ in repetition notation. The next
constant vanishes. In (1) the difference $D_{n-1}(1,s)-D_{n-1}(-1,s)$
has the same leading term as $-D_{n-1}(1,s)$ since $2=-1$ in the field.
So the two runs for the leading calculation are $(1,(-1)^a)$ and
$(1^b,-1)$, separated by a zero.

Here are details of the leading calculation to ensure that this
replacement at the first position suffices. For a unit run of length
$l$ following an entering variation $C$ of weight at least $P$,
the boundary is $P W(l)$. In a split after $i$ digits, (1) costs at
least $P W(i)W(l-i)$. For $0<i<l$ this attains the boundary only
for two odd parts. The full-run multiplier is minus the first digit for
odd $l$ and plus the first digit for even $l$. Each odd/odd split
contributes minus the next digit since the odd initial multiplier is
raised to an even power. Inductively the output coefficient at the
boundary is the entering coefficient to the power $W(l)$ times

$$
 -b_1 \quad(l\text{ odd}),\qquad
 b_1-\sum_{i\text{ even}} b_i \quad(l\text{ even}),
$$

where the $b_i$ in this formula index the run starting at 1.
For the first run start at scale 1 with entering variation $s$.

For clarity, let $d=a+1$ be the first run length. At the zero,
$-D_0(0,Z)=Z-Z^3/3$ preserves its boundary while older terms cost at
least $W(d+1)>W(d)$. After $l\ge1$ digits of the second run, the
old terms from before the zero cost at least
$W(d+1+l)>W(d)W(l)$ by the two parity formulas for $W$.
The zero itself costs at least $3^l W(d)>W(l)W(d)$.
The direct difference in (1) itself starts at $W(d+1+l)$.
Consequently

$$
 d_1\ge W(a+1)W(b+1).
$$

In the requested class this is $16q/3$. The multipliers are $1+h$
and $1-(m-h-2)=h-m$ in the field, both $+1$.
This proves the centered assertion. The [12.4 evaluations](../../../../lean/WittCarryAtlas/Binomial/IdentityValues.lean)
give values at the two nonzero points. The independently audited [D9
identity classification](../../../../lean/WittCarryAtlas/Binomial/Identity.lean)
includes identity exponent $a=0$ and uses no reflection.
Neither result supplies these multiplicity calculations.

For completeness, if at least one run length is odd, the centered
bound is $4W(a+b+2)/3$. If exactly one is odd, the origin has
odd length and its first multiplier cannot vanish. If both are odd,
the origin boundary at $4q$ has coefficient $\mu_m=5-m$, forcing
$m\equiv2\pmod3$ for cancellation. Assuming that cancellation, (3)
excludes all intervening terms up to $14q/3$ and gives

$$
 [t^{14q/3}]E_m
 =-\sum_{j\le m}x_jK_j
 =-\sum_{i<m}(x_i-\mu_i^2)\mu_i
 =\sum_{i<m}(1-x_i)\mu_i=h .
$$

The last equality uses $\mu_h=-h$ and $x_h=-1$. Thus $h\equiv0\pmod3$
is necessary as well, exactly the class proved above. This establishes
the necessary parity condition, including a zero-length run paired
with an odd one.

## 8. Reconciliation with the older endpoint calculation

For an explicit check on the [gap state](../../two-run-gap.md),
encode corrections at $(3-3^{-\ell})r$ in $O_j$ and
$(5-3^{-\ell})r$ in $E_j$ by $z^{\ell-1}$ in $U_j,V_j$ respectively,
$1\le\ell\le j-1$. Set $L_j=[t^{3r}]O_j$, $M_j=[t^{5r}]E_j$.
From (4) one obtains

$$
\begin{aligned}
 V_j&=V_{j-1}-x_j U_j,&
 U_{j+1}&=U_j+x_j-\mu_j^2+z(-x_j U_j+\mu_j V_j),\\
 M_j&=M_{j-1}-x_j L_j,&
 L_{j+1}&=(1-x_j)L_j+\mu_j M_j+\beta_{j+1}-\beta_j .
\end{aligned}
$$

Indeed cubing keeps an index, while the linear corrections from the
fourth power and the square in the odd update advance it by one.
Higher corrections cost at least $10r$ and $28r/3$, respectively,
above $9r$. The square of an odd correction costs at least $16r/3$
in $E_j$, above $5r$. These bounds inductively exclude other degrees
below the endpoints. The direct $\beta$ correction belongs only to
the endpoint.

Start with $U_1=V_0=M_0=0$ and $L_1=1$. The first two steps give
$(L_3,M_2)=(0,-1)$. For $h\ge6$, steps 3 and 4 give $(-1,-1)$
then $(0,0)$, which persists. For $h=3$ they give $(0,-1)$ then
$(1,-1)$. If $m=5$, the final negative digit gives $M_5=0$.
Otherwise the next two steps give $(1,1)$ and $(0,0)$.

The sub-endpoint update has a separate short check. Denote a positive
step by $P_\mu$ using the new $\mu_j$, and a negative step by $N_0$
(both negatives have $\mu_j=0$). On $(U_j,V_{j-1})$, the steps
$P_0,P_-,P_+$ take $(u,u)$ through $(v,0),(v,-v),(v,v)$ with
$v=1+(1-z)u$. In the triple ending at $h$ replace $P_+$ by
$N_0$, ending on the axis with second coordinate zero. From that axis
$P_-,P_+,P_0$ return to it, as do the final $P_-,N_0$. Thus $V_m=0$.
Together with $\mu_m=M_m=0$ this recovers the gap independently of
the longer windows in (6)–(10).

## Original request for Vela

Please independently check the strict scalar extensions in (2), the
$D_2$ exception and the sign of $t^{29}$ in the derivation of (5).
Then check the switch between a provisional sibling and the actual continuation in (6)–(10),
especially $h=3$ and $h=m-2$, and the endpoint correction in (11).
For a numerical check, use separate local ghosts for at least $(5,21)$
and $(23,3)$ and compare the [trit digests](results.tsv).
[Vela’s review](../../two-run-excess-review.md) is complete. No new Lean theorem
or implication from evenness to equality is claimed.
