# Level seventeen · Eleventh sharp endpoint

Base `8c392b1bffd18d3e6e27932eeeead99c994b7263` · [Forecast](prediction.md) · [Minus](minus.txt) · [Descent](descend.txt) · [Plus](expected.txt)

For arbitrary initial zeros followed by 35 units attaining
orders $(258280326,516560652)$, let s be the second
leading sign and d the last digit. Then
$$
 d=s\quad\Longleftrightarrow\quad
 [sB_{35}-A_{35}^2]\ne0\text{ in }H^1(C_{666427019}).
$$
The sharp inclusive endpoint given s and the
[filtered discrepancy class](../synthetic/README.md)
is **666427018**. Exactly eight matching words attain it.
Take `2111e21`, ten alternating pairs starting with
22 then 11, `212`, one arbitrary unit and four copies of
a freely chosen unit. Here e is either unit.
The [delay theorem](../delay15/README.md) gives these
examples and their opposite-digit siblings.

The 508 matching signs in the minus comparison recover
the entire preceding exceptional set. In 124 of them
the leading products cancel. A recursive test resolves
all of them one pair earlier. Sixteen delayed histories
need yet another pair. The independent plus calculation
finds a longest refined gap of 3645.

This is a research proof with finite checks for the
stated family. It excludes interior zeros. Simultaneous
invertible substitution over the ternary field preserves
visibility by the chain rule. The coefficients and sparse
slots below use the original word parameter.

## Inherited windows

Shift the [tenth proof](../cost23/README.md#inherited-windows)
up one pair. Write $h(F)=\operatorname{ord}\partial F$
for $\partial=t\,d/dt$. All series below remove the
baseline powers. The table gives the local names for
the last reductions. Digits in formulas are signs and
the digit h is distinct from the function h.

| Units | Last pair | Responses | Baseline degrees |
|---:|---|---|---|
| 15 | | X,Y | 4374,8748 |
| 17 | $\alpha,\beta$ | A,B | 13122,26244 |
| 19 | i,h | P,Q | 39366,78732 |
| 21 | p,q | u,v | 118098,236196 |
| 23 | g,j | $X_*,Y_*$ | 354294,708588 |
| 25 | e,f | $A_*,B_*$ | 1062882,2125764 |

For the later rows use the tenth proof's own ledger.
The [last two maps](../compose/README.md) use intermediate
precision $666427019-430467210=235959809<17\cdot14348907-1$.
Opposite digits vanish. For matches the shifts total
516560652 with final polynomial baseline 114791256,
leaving 35075110. The ordinary first product ends by
$222142342-143489070-57395628=21257644$
since the other derivative starts at least at 23914844.
The earlier comparisons apply at triple weights.
Bounds from preceding endpoints grow by at most three,
and lower bounds of the form $k3^n-1$ by at least three.

* At $\rho=0$ compare $9565938+h(D_{29})+3l$
  with a lower bound of
  $\min(19131876+3l+h(D_{29}),38263752)$.
  Here $D_{29}$ denotes the first row-29 response
  and l the row-30 delay. Since $h(D_{29})\le7085884$,
  only $l\ge6141096$ needs testing.
  For $k=-1$ use $3188646+2361964$.
  At $k=1$ the three exclusions use
  $3(787324-531441)<1062882$,
  $2125764+787324<2952450$ and
  $9(262444-177147)<1062882$.
  In the alternating image the [reverse rule](../delay15/README.md#when-does-the-delay-propagate)
  sends offsets below 2047032 below 6141096.
  The two previous offsets 2125765 map to absolute
  degree $24\cdot1062882+1=25509169$, hence
  $l=h(D_{29})=6377293$.
  The result is $9565938+4\cdot6377293=35075110$.
* Otherwise orient $\rho=1$. For $q=-1$ the answer
  is $19131876+h(D_{29})$. For $q=1$ division by
  the first square leaves 15943234.
  At $i=-1$ compare $9w-9565938+3188646+h(x)$
  and $6377292+3w+h(x)$ with $w\le2125765$
  excluding 2125764. The earlier hit is by 15116557.
  The auxiliary estimate uses
  $19131876+15116557<6561\cdot5227$.
  The mixed derivative starts at least at
  $12754584+1062882+1594322$.
* At $i=1$ the same leading tests end at $h(D_{29})$
  or $6377292+h(x)$. Only $k=-1$ remains after
  the next division, with budget 9565942.

## Minus · A recursive comparison

Use the [tenth minus argument](../cost23/README.md#minus--three-different-responses-to-a-zero-constant).
For $a=-1$ compare $27w-13817466$, $3w-1062882$
and $354294+w$. The first two add at 531441 and
708588 is excluded. For $a=f=1$ use $708588+h(X_*)$.
For $a=1,f=-1$ the divisions have cost 28343520.
The scaled comparison is valid through 560439.

The [census](minus.py) tests all $2^{21}$ prefixes
with all four g,j extensions by [sparse recursion](../support/README.md),
independently of initial zeros. At $e=1$ the least
first delay slot of $L=v-gu^2$ is $81\cdot720=58320$.
The output uses the original labels at scale 729,
where 729 means no hit in the tested slots. Hence
$w=\operatorname{ord}Y_*\ge174960$.
The [81st-power comparison](../cost20/algebra.py)
through 414558 uses $81w-14171760$, $27w-4605822$
and $3w-354294$ against $118098+w$. At 177147 the
first three coincide, with sum divided by the leading
trit of $Y_*$ equal to $\lambda=u_0$. The tie at
236196 is excluded.

For $e=-1$ normalize to $L_0=1$. At $j=-1$
the bound is $236196+h(u)$. For $j=1$, after
the preceding constant tests and a further division
of cost 236196, the [multiplier formula](../cost22/README.md#one-more-slot)
gives $C\partial u+E\partial v$ with derivative
error starting at 236196. Below 118098 the multipliers
are
$$
 C=gu[D(u^2+L)-1],\qquad E=DL-1.
$$
Here D is the ninth proof's T. Only $D_0=-1$
needs attention. Then $C_0=0,E_0=1$.
Let $b=39366$ and index positive slots by
$3b(1-3^{-i})/2$ for $i=1,2,\ldots$.
Below $3b/2$ no product of positive slots enters, so
$$
 C_i=g\lambda(-D_i-v_i-(g-1)\lambda u_i).
$$
The [slot computation](descend.py) retains the available
entries of the [ninth recurrence](../cost22/minus.py)
instead of stopping at index 1. Each $D_i$ reads
through input slot $i+5$, by the two shifts in T
and one each for the first pair, $L_1$ and D.
We need only $i\le3$, within the ten available slots.

### When to move back one pair

Use b for the first input baseline degree of a generic
pair $P,Q$ with digits p,q giving $u,v$.
Write $W=Q-pP^2$, $w=W_0$, and $\lambda=P_0$.
Suppose C has zero constant and the indicated sparse
support below $3b/2$, and E has no positive term
below b. Put $R=C/t^b$.
From the [pair formulas](../delay15/README.md),
after division by $t^{2b}$ the new multipliers on
$\partial P,\partial Q$ modulo $t^b$ are
$$
 C'=pP[R(P^2+qW)+qEW^3],\qquad
 E'=q(RW+EW^3).
$$
Indeed $\partial u=t^b\partial(pP^4-qW^2)+O(t^{2b})$
and $\partial v=qt^{2b}W^3\partial W+O(t^{4b})$.
In particular with $c=C_1$ and $\epsilon=E_0$ the
criterion to **continue** is
$$
 c(1+qw)+q\epsilon w=0 .
$$
Otherwise the first derivative wins because
$h(P)<h(Q)$ and $h(P)<b$ at every input used.

On continuation $E'_0=qw(c+\epsilon)$ and
$E'$ has no positive term below $b/3$. Below $b/2$
the slots of R shift down one index to precisely
those for the new baseline $b/3$. The slots of
$P,Q$ have that same support. Thus
$$
 C'_i=p\lambda\big[C_{i+1}(1+qw)
 +c(-\lambda P_i+q(Q_i+p\lambda P_i))\big].
$$
Here the positive slots of the outer P multiply a
zero constant. These formulas preserve the hypotheses
for the next comparison. The error after division
starts at b, exactly three times the new baseline.
Consequently a subsequent hit below b is reliable.

### Results of descent

| Normalized case | First step ends | Second ends | Third ends |
|---|---:|---:|---:|
| $g=1,q=1$ | 1508 | 0 | 0 |
| $g=1,q=-1$ | 384 | 124 | 0 |
| $g=-1$ | 752 | 32 | 16 |

Indeed $w=-1$ for $g=1$, and $w=0$ otherwise.
The first row never continues, the second continues
exactly for $c=1$, and the third for $c=0$.
The [first check](minus.txt) lists the 172 continuing
prefixes with their orientation, g, first sign, p,q,c
and the full histogram. For all 508 matching cases
it verifies that the preceding 19 units and the p,q
extension, oriented by the opposite sign, pass the
previous exceptional test. This map retains the raw
21 digits and is injective since $g=1$ and the final
normalized $q=-1$ fix the orientation. The [previous
count](../cost23/minus.txt) is also 508, giving equality.

The [next checks](descend.txt) require at most three
divisions altogether. The successive first derivative
bounds are 29164, 9724, 3244, strictly below the
respective second derivative bounds 32804, 10934, 3644.
The maximum residual bound is
$2(39366+13122+4374)+3244=116968<118098$.
After the first division it is at most 38236 below
the cutoff 39366, and after the second at most 11992
below 13122. All comparisons fit the original budget
since $28343520+236196+116968<35075110$.

## Plus · Independent gap test

Apply the [tenth plus comparison](../cost23/README.md#plus--a-short-second-term)
at triple weights, with $r=t^{118098}$, $m=r^3$,
$U=Y_*-eX_*^2$, $H=B_*-aA_*^2$.
For $w=3\operatorname{ord}H$ compare $3w-3188646$,
$9w-12754584$ and $1062882+w$. The preceding delay
excludes 2125764. Without cancellation the bound is
$2125764+2125773+787324=5038861$. Only $w=1594323$
with $\lambda=1$ can cancel. A first positive gap in
$Z=H/t^{531441}$ below 118098 suffices.

* For $f=a$ use $h(A_*)=354294+h(X_*)\le616738$,
  giving gap at most 85297.
* Otherwise orient $U_0=-1,f=1$ with either $\lambda$.
  Now $\operatorname{ord}(H/(mr))=59049$.
  At $e=1$ use $3(87484-59049)<118098$.
* At $e=-1$ apply the [corrected comparison](../cost20/README.md#recovering-the-gap)
  through 177146. In the preceding notation,
  $E_1=(Y_*-X_*^2)/r+\lambda L+\lambda$.
  For $j=-1$ the hit $3h(u)-118098\le144354$
  differs from 59049 and 118098. The correction has
  no next term below 157464. At $j=1$ we require
  $\operatorname{ord}E_1=59049$.
* If $g=-1$ then $W=Q-pP^2$ has zero constant.
  Use the [same cancellation](../cost23/README.md#zero-constant-of-v)
  with $J=W/t^{19683}$ to obtain
  $Z=J^{27}+J^9\bmod r$. Thus the gap is at most
  $9(29164-19683)=85329$.

### Testing the nonzero sign

Take $g=1$. Keep the digits through p raw,
$\sigma=p-Q_0\ne0$, $\ell=P_0=X_0$,
$\lambda=\sigma\ell$, $W=\sigma(Q-pP^2)$
and q normalized. Then $W_0=-1$.
By the [nonzero-sign formula](../cost23/README.md#nonzero-constant-of-v),
the coefficients of $E_1/t^{39366}$ through 20910
vanish off multiples of three and at $3k$ are
$$
 \lambda W_{13122+k}
 +[3\mid k] (W+P^2)_{13122+k/3}
 +[k=0]\lambda(q-\sigma p).
$$
The target is first nonzero $k=6561$. For
$0<k\le6970$ the second summand is zero by sparse
support, since the second positive slot is 17496.
The [filter](filter.py) checks every 19-unit word
and both signs p. The constant fixes q or rules it
out. The remaining slots of W below 19683 give
all the tests up to $k=6560$, leaving 956 paths.

For the next terms set $t_0=t^{4374}$ and
$D=Y-\alpha X^2$, $I=B-iA^2$, $\gamma=D_0-i$.
Through 2596, exactly as in the preceding calculation,
$$
 F=(A-\ell)/t_0=(X^3-\ell)/t_0+\alpha X^4-\beta D^2,
 \qquad C=(I-\gamma)/t_0=(D^3-D_0)/t_0+i\ell F .
$$
For $6561\le k\le6970$ the coefficient is
$$
 [3\mid k] (\ell C_{k/3}+pF_{k/3})
 +p(i\ell F_{k-4374}+h\gamma C_{k-4374}).
$$
Indeed $(Q-\gamma)/t_0^3=C^3$ and
$(P-\ell)/t_0^3=F^3+i-h\gamma^2+t_0(i\ell F+h\gamma C)$
through 6970. The two input indices above are at
most 2323 and 2596.

The [test](plus.inc) fills row 15 through 2596,
row 13 through 1138 and row 11 through 652.
The shifts used are 1458 from row 13, and 486,972
from row 11. The [driver](scan.py) reuses the
[degree-814 reduction](../scale13/README.md) to
construct row 11 for each of 403 initial-zero
representatives, including the fixed point at 402.

### Precision audit

The histogram requires only values through 572 of both
row-11 responses. Treat every entry after that as arbitrary.
Row 13's first response can then change starting at
$486+573=1059$. The second stays fixed through 1457
since cubing needs only 485 and its other shift is 972.
This last statement concerns the true pair formula.
Here the code only needs the second through 1138.

For each subsequent pair $a,b$ let $v$ denote its incoming
second constant, $z=v-a$ the outgoing one, and $L=a\ell(1+bz)$.
A variation of the incoming first response contributes to
$aA^4-b(B-aA^2)^2$ with linear coefficient L on constants.
A second positive factor enters at least 486 indices later
on row 13 and 1458 later on row 15. Thus in row 15 through
2596 only the first response can change, starting at
$1458+1059=2517$, multiplied by the L entering row 15.
Cubing reads at most 865. In F the change is multiplied by
the L entering row 17 since the cube reads at most 2323.
The change of C is just $i\ell$ times that of F.
The displayed coefficient therefore gains the factor
$p i\ell(1+h\gamma)$ entering row 19, as the $k/3$
slots are too early. The first possible effect occurs at
$k-6561=2517-2187=330$. Whenever the second hit reaches
330 or later, the scanner checks that at least one of
the three factors vanishes. This also protects every
intermediate zero in the search.

The [output](expected.txt) reports the histogram of
$9(k-6561)$ for the second nonzero k, first with
zero initial zeros and then in aggregate. There are
209157 tests with first k equal to 6561. A preliminary
window of 270 additional indices left 806 unresolved.
Through 409 additional indices every test closes, with
those 806 at offset 405. Thus the Z gap is at most
$9\cdot405=3645$, before the correction at 59049.

## Limits and replay

The descent criterion is local to a pair with the
indicated sparse multipliers and precision. The counts
do not prove an induction in the unit length.
The plus bound uses separate finite data.

Run here with Python 3 and C++17. Reuse the existing
level-eight rows or regenerate them as shown.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B ../cost20/algebra.py
python3 -B minus.py | diff -u minus.txt -
python3 -B descend.py | diff -u descend.txt -
python3 -B ../scale13/rows.py "$work/rows"
python3 -B scan.py "$work/rows" | diff -u expected.txt -
~~~
