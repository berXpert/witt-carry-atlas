# Looking four places back from the 27th power

At length fifteen **none of the 661,036 short-window ties is high**.
This is a finite exclusion with a written reduction. It leaves the
ordinary window and the zero-before-last cases separate. The same
calculation covers lengths thirteen and fourteen.

## What has to match

Use the [two-unit criterion](../highroot/README.md) before a first
exceptional zero. Consider the short window
$s=v0pab$ with three terminal units. Write $y=v0$, $z=yp$,
$x=d(v)$ and use
$$
T=A(v),\quad U=B(v),\quad X=A(y),\quad V=B(y),\quad M=A(z).
$$
Put $N=A(za)$, $S=A(s)$. Write $c$ for the delayed sign at $s$,
$E=A(sc)$. The [filter](short.py) checks that all candidates here
have $d(y)=x$, $3e(v)\ge4x$, $W_1(v)\ge6x$, $W_2(v)\ge12x$.
Use $O(j)$ for order at least $jx$.

By the [three-unit reduction](../converse/README.md#three-units),
the tests on $z,a$ are $e(z)\ge4x$ and $o(N)=4x$.
Indeed $d(z)=2x$, and these conditions give orders $(4x,6x)$ at
$za$ and $(6x,12x)$ at $s$ for either $b$. The atlas supplies
both child orders at $z$. All zeros on the paths have already
occurred by length twelve, where the equal-depth zero tests in
[the replay](results.txt) ensure the growth induction applies.

Thus the stem depth is $m=6x$. A high order requires
$$
o(E)=15x,\qquad D=S^2E-X^{27}=O(30).
$$
We will find a mismatch strictly before $30x$ in every case.

## Removing the first two signs

Set $c=[t^{4x}]N$ and $J=N-cM^2$, $r=o(J)>4x$.
When $z$ is tied, $a$ is fast, $c=a$ and $J$ is its delayed
child. Otherwise $c=-a$ and $J=B(z)$. Hence the atlas gives
$r$ in either case. Below we also see why $c$ is the delayed
sign at $s$.

We need the correction $C(z)-M^3=O(10)$. Apply the
[two shifts](../transfer/README.md#second-step--preserving-the-precision)
at $v$. The old discrepancy disappears by $W_2(v)$.
Below degree $10x$ the scalar contribution is
$-(T^9+520757 X^9)/3$ with compatible integral lifts and $X=T+U$.
The common ninth power disappears after division and reduction,
as do the terms with one or two factors of $U$. Three or more
factors have order at least $10x$ by $3e(v)\ge4x$.
The ghost-two reduction at $z$ reaches at least $12x$.
Also $W_3(v)\ge3W_1(v)\ge18x$ gives $W_2(y),W_1(z),W_0(za)\ge18x$
by the digit cutoffs. Thus $C(za)=N^3+O(18)$, since $B(za)$
has order $6x$.

The [unit identities](../unitstates/README.md) give
$$
\begin{aligned}
S &= M^3+L+O(10),\\
L &= (a-b)M^4+bcM^2J-bJ^2,\\
E &= J^3+cM^3L+O(16).
\end{aligned}
$$
Indeed $S=C(z)+aM^4-bN^2+O(10)$, and $B(s)=N^3+O(16)$
has leading coefficient $c$. Subtract $cS^2$ to get the last line.
The leading coefficient of $M=V-pX^2$ is $-p$ by the zero transition.

* For $b=-a$ the competition is between $3r$ and $14x$.
  Only $3r=14x$ can give $o(E)=15x$. The direct scan checks
  every such candidate and finds none with this delayed order.
* For $b=a$ the competition is between $3r$ and $10x+r$.
  Hence $r=5x$ is necessary. At degree $15x$ the coefficient
  of $E$ is $(1-bp)[t^{5x}]J$, forcing $a=b=-p$.

## A test at the prefix

On the remaining cases the filter checks $e(z)=4x$ and
$o(V)\ge3x$ using the atlas or the comparisons below.
Here $c=-p$ and $J=B(z)-pM^2$. The zero shift gives
$C(y)=U^3+O(6)$ using $W_1(v)\ge6x$ with both reductions
valid to this cutoff. The unit identity now gives
$$
J=U^3+X^5-X^2V+O(6).
$$
Since $M=-pX^2+O(3)$ and $r=5x$, we have
$S^2=X^{12}+O(15)$ and
$E=J^3+X^{10}J+O(16)$. Thus putting $K=J+X^5$,
$$
D=X^{12}(K^3+X^{10}K)+O(28).
$$
If $o(K)=5x+j$ with $0\le j<x$, the first mismatch is
**exactly** $27x+j$. At $j=0$ the two nonzero coefficients
are equal, so their sum remains nonzero in the ternary field.

Three cases cover the remaining rows of the finite scan.

1. **R.** The prefix $v$ ends in a unit and $3e(v)=5x$.
   We verify $W_0(v)\ge9x/2$, giving
   $V=T^3-TUX+O(4)$ by the zero identity, with order $3x$.
   Then
   $$
   K=U^3-X^5-X^2T^3+TUX^3+O(6)=U^3+T^5+O(6).
   $$
   The two terms linear in $U$ cancel. Terms containing
   $T^3 U^2$ or higher powers of $U$ are already beyond the cutoff.
2. **Z.** The prefix is $v=w0$ with $d(w)=e(w)=d(v)=x$,
   $e(v)=3x$. Write $P=A(w)$ and $Q=B(w)$.
   We check $W_1(w)\ge4x$, giving $C(v)=Q^3+O(4)$.
   Hence $V=Q^3+O(4)$ and $X=P+Q+O(3)$. Consequently
   $$
   K=-X^2(P-Q)^3+O(6).
   $$
   Here $j=3(o(P-Q)-x)$ whenever this is less than $x$.
3. **Later second order.** The prefix ends in zero with $e(v)>2x$
   and $o(V)>3x$. Now $J$ starts with $X^5$, so $j=0$.

In R and Z the prefix conditions themselves give $e(z)=4x$
and $r=5x$ for $a=b=-p$ by the displayed updates.
For a longer prefix satisfying the same window and order hypotheses,
the two prefix comparisons remain sufficient to find a mismatch.
It is open whether $K$ can vanish all the way through degrees below
$6x$ for such a prefix.

## Coverage

| Length | Short-window ties | Opposite signs requiring scan | Same signs R | Same signs Z | Later | Leading matches |
|---|---:|---:|---:|---:|---:|---:|
| 13 | 73,740 | 224 | 656 | 80 | 12,698 | 408 |
| 14 | 215,860 | 256 | 1,104 | 144 | 38,446 | 696 |
| 15 | 661,036 | 2,016 | 4,704 | 736 | 114,506 | 3,088 |

These are candidate counts after filtering, except for the total ties
and final leading matches. Leading matches are a subset of R and Z.
[Prefix tests](precursor.py) use all R and Z prefixes of lengths
five through thirteen. For lengths through eleven they also compute
the two extensions $p=1,2$ by the integer ghost engine, checking
the first mismatch of $S^2 E$ with $X^{27}$ directly. Every predicted
offset agrees. Across the entire prefix panel the maximum $j/x$ is
$4/9$, attained already at `2111011`. The two longest prefix levels
only check the prefix expressions. No assertion about every short
window at lengths sixteen and seventeen follows from these rows.
