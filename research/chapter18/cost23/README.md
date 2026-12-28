# Level sixteen · Tenth sharp endpoint

Base `b85259a319712dd2c74fefabb4c9c45bf1ab2a34` · [Forecast](prediction.md) · [Minus census](minus.txt) · [Plus gaps](expected.txt)

For arbitrary initial zeros followed by thirty-three units with
orders $(86093442,172186884)$, write s for the second leading
sign and d for the last digit. Then
$$
 d=s\quad\Longleftrightarrow\quad
 [sB_{33}-A_{33}^2]\ne0\text{ in }H^1(C_{222142343}).
$$
The sharp inclusive endpoint given s and the
[filtered discrepancy class](../synthetic/README.md)
is **222142342**. Exactly eight matching words attain it.
Use `2111e21`, append nine pairs alternating 22 and 11
starting with 22, then `121`, one arbitrary unit and
four copies of a freely chosen unit. The digit e is
either unit. The [delay theorem](../delay15/README.md)
gives the lower bound and opposite-digit controls.

**Opposite signs do not propagate.** Of 508 vanishing
constants, 356 have opposite signs, 144 have zero
second baseline coefficient and eight have matching signs.
The last eight are exactly the previous exceptions
extended by their next pair. Four have equal-order products
that add. All resolve by the preceding derivative
inequality. Independently, every plus gap closes early.

This is a research proof with finite checks, excluding
interior zeros. Visibility is invariant under simultaneous
invertible substitutions over the ternary field by the
chain rule. The slot and coefficient calculations use the
original word parameter.

## Inherited windows

Shift the [ninth proof](../cost22/README.md) by one pair.
Write $\partial=t\,d/dt$, $h(F)=\operatorname{ord}\partial F$.
The letters in the proof remove the baseline monomials.
Digits in formulas are signs. In words 2 denotes $-1$.

| Units | Last pair | Responses | Baseline degrees |
|---:|---|---|---|
| 13 | | X,Y | 1458,2916 |
| 15 | | A,B | 4374,8748 |
| 17 | i,h | P,Q | 13122,26244 |
| 19 | p,q | u,v | 39366,78732 |
| 21 | g,j | | 118098,236196 |

The digit h used beside i is distinct from the function h.
Each application of the [unit formulas](../delay15/README.md)
cubes the baseline. For instance set $T=t^{13122}$,
$W=Q-pP^2$, $G=pP^4-qW^2$. Then
$$
 u=P^3+TG+T^2P^5+O(T^3),\qquad
 v=W^3+qT^2W^4+O(T^3),\quad
 \partial v=qT^2W^3\partial W+O(T^4).
$$
For the later comparisons we retain the ninth proof's
digits and notation in its own ledger.

The [last two maps](../compose/README.md) have intermediate
precision $222142343-143489070=78653273<17\cdot4782969-1$.
Opposite digits vanish. For matches the total shift is
172186884 and the baseline of the final polynomial is
38263752, giving a budget of 11691706. The ordinary
first-product case ends by
$74047450-47829690-19131876=7085884$
since the other derivative begins at least at 7971614.

The following are the tripled cutoffs in the
[ninth comparisons](../cost22/README.md#precision-ledger).
Upper bounds from preceding endpoints grow by at most
three, differential lower bounds by at least three.

* At $\rho=0$ compare $3188646+h(D_{27})+3l$ with a
  lower bound $\min(6377292+3l+h(D_{27}),12754584)$
  on the other product. Here $D_{27}$ is the first
  normalized response at row 27 and l the row-28 delay.
  Only $l\ge2047032$ needs testing since
  $h(D_{27})\le2361964$. For $k=-1$ use
  $354294+262444$ tripled as an upper bound.
  The three exclusions at $k=1$ use
  $3(262444-177147)<354294$,
  $708588+262444<984150$ and
  $9(87484-59049)<354294$. On the alternating
  image the [reverse rule](../delay15/README.md#when-does-the-delay-propagate)
  sends offsets below 682344 below 2047032.
  The two previous offsets 708589 map to absolute
  degree $24\cdot354294+1=8503057$, giving
  $l=h(D_{27})=2125765$. Hence
  $3188646+4\cdot2125765=11691706$.
* Otherwise take $\rho=1$. For $q=-1$ the answer
  is $6377292+h(D_{27})$. For $q=1$ division by
  the first square leaves 5314414. At $i=-1$
  compare $9w-3188646+1062882+h(x)$ and
  $2125764+3w+h(x)$ with $w\le708589$
  excluding 708588. The earlier hit is by 5038861.
  The auxiliary estimate uses
  $6377292+5038861<2187\cdot5227$,
  and the mixed derivative starts at least at
  $4251528+354294+531440$.
* At $i=1$ the same leading tests end at $h(D_{27})$
  or $2125764+h(x)$. Only $k=-1$ remains, with
  budget 3188650 after the next division.

## Minus · Three different responses to a zero constant

For $a=-1$ in the [inherited minus argument](../cost22/README.md#minus--the-first-term-after-a-vanishing-constant),
compare $27w-4605822$, $3w-354294$ and $118098+w$.
The first two add at 177147 and 236196 is excluded.
For $a=1,f=1$ the bound is $236196+h(X_{21})$
where $X_{21}$ denotes the first row-21 response.
At $f=-1$ the cumulative cost is 9447840,
leaving the scaled comparison valid through 186813.

The [sparse census](minus.py) uses all 524288
nineteen-unit histories with their four g,j extensions.
The slots are independent of the initial zero count.
At $e=1$ the smallest surviving first delay slot
is $27\cdot720=19440$. The labels in the output
are the original slot numbers at scale 729, with
729 meaning silence through the tested slots.
Thus for $w$ the normalized second order at row 21
we have $w\ge58320$. The [81st-power comparison](../cost20/algebra.py)
through 138186 compares $81w-4723920$,
$27w-1535274$ and $3w-118098$ with $39366+w$.
At 59049 the first three orders agree. Dividing their
leading sum by the leading trit gives $\lambda$.
The tie at 78732 is excluded.

For $e=-1$ apply [one more slot](../cost22/README.md#one-more-slot)
at tripled weights. After the previous constant tests
take $L=v-gu^2$, $L_0=1$ and $j=1$.
The opposite digit $j=-1$ has already ended by
$78732+h(u)$. In the notation of that comparison
the next division costs 78732. Its output on
$\partial u,\partial v$ has the following coefficients
through offsets below 39366:
$$
 \mathcal A=gu[D(u^2+L)-1],\qquad
 \mathcal B=DL-1 .
$$
Here D is the ninth proof's T, with a new letter
to distinguish it from $t^{13122}$. The derivative
error starts at 78732. Only $D_0=-1$ needs attention.
Set $\lambda=u_0=P_0$. Then $\mathcal B_0=1$
and $\mathcal A$ has zero constant. Its next slot
is at 13122 with coefficient
$$
 c=g\lambda\big(-D_1-v_1-(g-1)\lambda u_1\big),
$$
where index 1 here denotes that next slot.
The next possible offset after it is 17496 by
the [sparse recursion](../support/README.md).
The scanner records c including the factor $g\lambda$.

### Opposite and delayed cases

If $g=1$ then $v_0=-1$. For $q=1$ the first
derivative of G loses its leading term:
$$
 \partial G=pP(P^2+qW)\partial P+qW\partial Q,
 \qquad W_0=-1 .
$$
Since $h(Q)>h(P)$ this gives
$h(u)>13122+h(P)$, while $h(v)=26244+h(P)$.
Thus the second product wins for all 356 such histories,
including 48 with the next first slot zero.

If $g=-1$ then $v_0=W_0=0$. The first product
begins at $26244+h(P)$ because the next first
slot is nonzero in all 144 cases. The other product
is later by the formula for $\partial v$. Neither
argument requires a choice of initial zero count.

### Matching cases

The [eight previous failures](../cost22/minus.txt) were
oriented by a sign $\tau$ with first constant 1. Append
$\tau,\tau$ to each raw word. The new orientation uses
$-\tau$, giving $g=1$, $\lambda=-1$, $p=q=-1$
and $W_0=-1$. These are all eight remaining histories,
as checked by equality of the two word sets.
If b is the earlier first multiplier, the new c
equals $1-b$ for these eight. Omitting the prefactor
$g\lambda=-1$ would incorrectly predict cancellation.

At order $h(P)$ the two derivatives after removing
$T,T^2$ respectively have multipliers on $\partial P$
$$
 p\lambda(1+qW_0)=\lambda,\qquad
 qW_0^3p\lambda=-\lambda.
$$
Terms with $\partial Q$ are later since
$h(P)\le9724<10934\le h(Q)$. The combined multiplier
is $\lambda(c-1)$, nonzero both for $c=0$ and
for $c=-1$. The order after the divisions is
$26244+h(P)\le35968<78732$. This is within the
budget since $9447840+78732+35968<11691706$.
Thus the opposite-sign condition from the ninth level
fails here but the derivative is still visible early.

The [integer controls](direct.txt) test the eight
unprefixed words independently at row 19. They strip
39366 and 78732 respectively, with absolute precision
through 116000. The second derivative therefore has
37268 available offsets beyond its baseline. They
test the leading sum with the first derivative shifted
by 13122. The controls give trit 2 at 34442 for
$c=0$ and trit 2 at 34322 for $c=-1$. The bound for arbitrary leading zeros uses
the strict derivative inequalities above.

## Plus · A short second term

Apply the [ninth plus comparison](../cost22/README.md#plus--no-pair-of-products-meets)
at triple weights. Write $r=t^{39366}$ and $m=r^3$.
Use $L=v-gu^2$, row-21 responses $X_*,Y_*$,
$U=Y_*-eX_*^2$, row-23 responses $A_*,B_*$
with digits e,f, and $H=B_*-aA_*^2$.
For $w=3\operatorname{ord}H$ compare $3w-1062882$,
$9w-4251528$ and $354294+w$. The previous delay
excludes 708588. Without cancellation the bound is
$708588+708591+262444=1679623$. Only $w=531441$
with $\lambda=1$ can cancel. Set $Z=H/t^{177147}$.
By the ninth-power comparison a first positive offset
below 39366 suffices.

For $f=a$, $h(A_*)=118098+h(X_*)\le205582$ gives
a gap at most 28435. Otherwise reverse signs as needed
to put $U_0=-1,f=1$. This preserves gaps and allows
either $\lambda$. Write $S=H/m$. The target is
$\operatorname{ord}(S/r)=19683$. For $e=1$ the
seventh comparison bounds the gap by
$3(29164-19683)<39366$.

For $e=-1$ we have $(Y_*)_0=L_0=1$. Define
$$
 F=gu^4-jL^2,\quad z=(Y_*-X_*^2)/r,\quad
 E_1=z+\lambda L+\lambda,\quad R=(L^3-1)/r.
$$
The [corrected comparison](../cost20/README.md#recovering-the-gap)
through 59048 yields
$$
 S/r=E_1^3/r+\lambda r(jL-R^2-z^2),\qquad
 z=(L-u^2)^3/r+\lambda F\pmod r.
$$
For $j=-1$ the first derivative of $E_1$ occurs
at $h(u)$, so $3h(u)-39366\le48126$ supplies a term
distinct from 19683 and 39366. The correction begins
at 39366 or later with no next term below 52488.
This excludes a long gap. For $j=1$ the target requires
$\operatorname{ord}E_1=19683$.

### Zero constant of v

Here $g=-1$ and $W_0=0$. The [zero-sign calculation](../cost22/README.md#vanishing-row-17-second-sign-g--1)
applies with $J=W/t^{6561}$, since the comparison
of $3\operatorname{ord}v-39366$ with $\operatorname{ord}v$
forces $\operatorname{ord}W=6561$ and $\lambda=-1$.
Writing $u=-1+TC$, one gets
$$
 E_1=t^{19683}(J^9+J^3)-T^2 C^2+O(t^{32805}).
$$
The term $-rC^6$ from cubing and dividing by r cancels
$+rC^6$ from the correction. Indeed $R=C^3$ and
$L=z^2$ modulo $t^{19683}$. Thus $Z=J^{27}+J^9$
modulo r. Since $h(W)=h(P)\le9724$, the first gap
of Z is at most $9(9724-6561)=28467$.

### Nonzero constant of v

Here $g=1$, $v_0=W_0=-1$. In this subsection keep
the input digits through p and the rows through P,Q
raw, writing $\sigma=p-Q_0$ for the sign change,
$W=\sigma(Q-pP^2)$, $\ell=X_0=P_0$ and
$\lambda=\sigma\ell$. The digit q is normalized.
As in the [preceding nonzero case](../cost22/README.md#nonzero-row-17-second-sign-g--1)
we have through 7128
$$
 E_1/T=((v+u^2)/T)^3+\lambda(v+1)/T .
$$
The coefficients are zero off multiples of three.
At $3k$ through $k=2376$ they are
$$
 \lambda W_{4374+k}+[3\mid k] (W+P^2)_{4374+k/3}
 +[k=0]\lambda(q-\sigma p).
$$
Indeed $P,W$ have positive gap at least 4374 and
$(v+u^2)/T=(W+P^2)^3/T-\lambda(\sigma pP^4-qW^2)$
through 2376.

To evaluate the formula put $t_0=t^{1458}$ and
write $\alpha,\beta$ for the digits at 14,15.
Define $D=Y-\alpha X^2$, $I=B-iA^2$, $\gamma=I_0$,
$A_1=(A-\ell)/t_0$ and $C_1=(I-\gamma)/t_0$.
Through 918,
$$
 A_1=(X^3-\ell)/t_0+\alpha X^4-\beta D^2,\qquad
 C_1=(D^3-D_0)/t_0+i\ell A_1 .
$$
Through 2376 the quotient $(P-\ell)/t_0^3$ is
$$
 H_1=A_1^3+i-h\gamma^2+t_0(i\ell A_1+h\gamma C_1).
$$
Thus $(P^2-1)/t_0^3=-\ell H_1$ and
$(Q-\gamma)/t_0^3=C_1^3$ at this precision.
The series indexed by k becomes
$$
 \ell C_1^3+pH_1+\sigma C_1^9+
 (\sigma p-1)\ell H_1^3+\lambda(q-\sigma p).
$$
The constant determines at most one unit q.
The first possible positive slots before 1945 are
1458 and 1944 by the sparse gaps 486 and 648.
The [scanner](next.inc) checks those two slots
then every remaining coefficient as needed.
When the first nonzero k is 2187, the next k
is always at most 2376. Hence the Z gap is at
most $9(2376-2187)=1701$, well before the correction
at offset 19683. No further correction was needed.

## Coverage and replay

The [driver](scan.py) uses row 13 through offset 918,
row 11 through 432 and row 9 through 270. In the first
pair from row 9 the shifts are 162 and 324. In the
second only 486 enters. Thus degree 594 suffices from
the [degree-814 representatives](../scale13/README.md).
The 403 representatives cover the fixed point after
402 initial zeros and all earlier states. For each
representative the test starts from all 512 nine-unit
prefixes. The [histogram](expected.txt) gives the
unprefixed control first, then all 118885 tests passing
the first-k condition. The four longest unprefixed
cases record the first sixteen raw digits, p, the sign
change and h. The minus census uses only sparse slots,
independent of the leading zeros. Neither test gives
an induction in the unit count.

Run here with Python 3, C++17, threads and GMP. Reuse
the level-eight rows or regenerate them as shown.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B ../cost20/algebra.py
python3 -B minus.py | diff -u minus.txt -
python3 -B ../scale13/rows.py "$work/rows"
python3 -B scan.py "$work/rows" | diff -u expected.txt -
c++ -std=c++17 -O3 control.cpp $(pkg-config --cflags --libs gmp) -o "$work/ghost"
python3 -B direct.py "$work/ghost" | diff -u direct.txt -
~~~
