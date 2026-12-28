# Level eighteen · Twelfth sharp endpoint

Base `0aec704783e6d29f52bb326d5c75494f7816f732` · [Forecast](prediction.md) · [Descent](descend.txt) · [Plus](expected.txt)

For arbitrary initial zeros followed by 37 units attaining
orders $(774840978,1549681956)$, let s be the second leading
sign and d the last digit. Then
$$
 d=s\quad\Longleftrightarrow\quad
 [sB_{37}-A_{37}^2]\ne0\text{ in }H^1(C_{1999281047}).
$$
The sharp inclusive endpoint given s and the
[filtered discrepancy class](../synthetic/README.md)
is **1999281046**. Exactly eight matching words attain it.
Take `2111e21`, eleven alternating pairs starting with
22 then 11, `121`, one arbitrary unit and four copies of a
freely chosen unit. Here e is either unit. The
[delay theorem](../delay15/README.md) supplies the examples
and opposite-digit siblings.

The 2816 matching signs in the minus comparison recover
the preceding exceptional set. Of these, 28 need a third
descent. Delayed signs are easier to resolve before
division, using up to six slots. The largest refined plus
gap is 12393. Two vanishing coefficients let us retain
the degree-814 data despite the longer gap.

This is a research proof with finite checks, excluding
interior zeros. Simultaneous invertible substitution over
the ternary field preserves visibility by the chain rule.
The coefficient calculations use the original parameter.

## Inherited comparisons

Shift the [eleventh proof](../cost24/README.md#inherited-windows)
up one pair. Use normalized responses with their baseline
powers removed, and $h(F)=\operatorname{ord}\partial F$
where $\partial=t\,d/dt$. In the final reductions use
the following local names. The digit h beside i is
distinct from the function h. Write digits as signs.

| Units | Last pair | Responses | Baseline degrees |
|---:|---|---|---|
| 17 | | X,Y | 13122,26244 |
| 19 | $\alpha,\beta$ | A,B | 39366,78732 |
| 21 | i,h | P,Q | 118098,236196 |
| 23 | p,q | u,v | 354294,708588 |
| 25 | g,j | $X_*,Y_*$ | 1062882,2125764 |
| 27 | e,f | $A_*,B_*$ | 3188646,6377292 |

Use the preceding ledger's names for later rows.
The [last two maps](../compose/README.md) require
$1999281047-1291401630=707879417<17\cdot43046721-1$.
Opposite digits vanish. For matches the shifts total
1549681956 with final polynomial baseline 344373768,
leaving 105225322. The ordinary first product ends by
$666427018-430467210-172186884=63772924$,
before the other derivative at 71744534 or later.
The earlier comparisons apply at triple weights.
Endpoint upper bounds grow by at most three and
lower bounds of the form $k3^n-1$ by at least three.

* At $\rho=0$ compare $28697814+h(D_{31})+3l$
  with a lower bound of
  $\min(57395628+3l+h(D_{31}),114791256)$.
  Here $D_{31}$ denotes the first row-31 response
  and l the row-32 delay. Since $h(D_{31})\le21257644$,
  only $l\ge18423288$ needs testing.
  For $k=-1$ use $9565938+7085884$.
  At $k=1$ the three exclusions use
  $3(2361964-1594323)<3188646$,
  $6377292+2361964<8857350$ and
  $9(787324-531441)<3188646$.
  In the alternating image the [reverse rule](../delay15/README.md#when-does-the-delay-propagate)
  sends offsets below 6141096 below 18423288.
  The two previous offsets 6377293 map to absolute
  degree $24\cdot3188646+1=76527505$, hence
  $l=h(D_{31})=19131877$ and
  $28697814+4\cdot19131877=105225322$.
* Otherwise orient $\rho=1$. For $q=-1$ the answer
  is $57395628+h(D_{31})$. For $q=1$ division by
  the first square leaves 47829694.
  At $i=-1$ compare $9w-28697814+9565938+h(x)$
  and $19131876+3w+h(x)$ with $w\le6377293$
  excluding 6377292. The earlier hit is by 45349645.
  The auxiliary estimate uses
  $57395628+45349645<19683\cdot5227$.
  The mixed derivative starts at least at
  $38263752+3188646+4782968$.
* At $i=1$ the same leading tests end at $h(D_{31})$
  or $19131876+h(x)$. Only $k=-1$ remains after
  the next division, with budget 28697818.

## Minus · Separating the delayed signs

Use the [eleventh comparison](../cost24/README.md#minus--a-recursive-comparison).
For $a=-1$ compare $27w-41452398$, $3w-3188646$
and $1062882+w$. The first two add at 1594323 and
2125764 is excluded. For $a=f=1$ use $2125764+h(X_*)$.
For $a=1,f=-1$ the divisions cost 85030560 and
the comparison is valid through 1681317.

The [census](minus.py) uses every 23-unit word with
each of the four g,j extensions, by [sparse recursion](../support/README.md)
independent of the initial zero count. At $e=1$ the least
first delay slot of $L=v-gu^2$ is $243\cdot720=174960$.
Label 729 means silence through the tested slots.
Hence $w=\operatorname{ord}Y_*\ge524880$.
The [81st-power comparison](../cost20/algebra.py)
through 1243674 uses $81w-42515280$, $27w-13817466$
and $3w-1062882$ against $354294+w$. At 531441
the first three agree, with leading sum divided by
the leading trit equal to $\lambda=u_0$. The tie at
708588 is excluded.

For $e=-1$ normalize $L_0=1$. At $j=-1$
the bound is $708588+h(u)$. At $j=1$, after
the preceding constant tests and a further division
of cost 708588, use the previous proof's
$C\partial u+E\partial v$ with error starting at 708588.
Only $D_0=-1$ remains, so $C_0=0,E_0=1$.
Put $b=118098$, $W=Q-pP^2$.
For slot i at $177147(1-3^{-i})$,
$$
 C_i=g\lambda(-D_i-v_i-(g-1)\lambda u_i).
$$
The [slot check](descend.py) uses $i\le6$. Each
$D_i$ reads through input slot $i+5$ by the
[previous proof](../cost24/README.md#minus--a-recursive-comparison),
within the eleven available slots.

### Nonzero second sign

Here $g=1$, $W_0=-1$.
Apply the [recursive test](../cost24/README.md#when-to-move-back-one-pair).
At each step continue if and only if
$C_1(1+qW_0)+qE_0W_0=0$, with coefficients updated
as there. The 6374 opposite cases all end at the
first step. The 2816 matching cases split as follows.

| Final step | Count | First derivative bound | Second derivative lower bound |
|---:|---:|---:|---:|
| 1 | 1972 | 87484 | 98414 |
| 2 | 816 | 29164 | 32804 |
| 3 | 28 | 9724 | 10934 |

For every matching case the raw 23 digits give an
exceptional extension in the preceding calculation
with opposite orientation. The census checks this
inclusion, and it is injective since $g=1,q=-1$
fix the orientation for the raw word. The [previous
count](../cost24/README.md#results-of-descent) is
$1508+508+800=2816$, proving equality.

The maximum after the three divisions is
$9724<13122$. Restoring the divisions successively
gives $35968<39366$, $114700<118098$ and
$350896<354294$. Thus the error window is sufficient.

### Zero second sign

Here $g=-1$ and $W_0=0$. Continuing to divide
whenever the first multiplier has zero constant
can lose the first hit outside a shortened window.
Instead, the [unit formulas](../delay15/README.md) give
$$
 \partial u=t^b\big[pP(P^2+qW)\partial P+qW\partial Q\big]
 +O(t^{2b}),\qquad
 \partial v=qt^{2b}W^3\partial W+O(t^{4b}).
$$
We have $h(P)<h(Q)$ and $h(P)<b$, so
$h(u)=b+h(P)$ and $h(W)=h(P)$. Since
$\operatorname{ord}W\ge b/3$ by sparse support,
$h(v)\ge3b+h(P)$. Consequently any nonzero slot
of C below $3b/2$ gives a strict first-product win.

| First nonzero slot | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Histories | 3504 | 1120 | 432 | 256 | 48 | 48 |

The last slot is 176904. The resulting upper bound
$176904+118098+87484=382486$ exceeds the simple
354294 cutoff but lies inside the original 708588.
Thus $85030560+708588+382486<105225322$ suffices.
The [output](descend.txt) records the digest of the
2748 continuing rows and their histogram file, the
full census, then counts indexed by g and either
descent depth for $g=1$ or slot for $g=2$ in trits.

## Plus · Extending the gap window at fixed input degree

Use the [preceding comparison](../cost24/README.md#plus--independent-gap-test)
at triple weights with $r=t^{354294}$, $m=r^3$,
$U=Y_*-eX_*^2$ and $H=B_*-aA_*^2$.
For $w=3\operatorname{ord}H$ compare $3w-9565938$,
$9w-38263752$ and $3188646+w$. The preceding delay
excludes 6377292. Without cancellation the bound is
$6377292+6377319+2361964=15116575$.
Only $w=4782969$ with $\lambda=1$ can cancel.
A first positive gap in $Z=H/t^{1594323}$ below
354294 suffices.

* For $f=a$ use $h(A_*)=1062882+h(X_*)\le1850206$,
  giving gap at most 255883.
* Otherwise orient $U_0=-1,f=1$ with either sign
  $\lambda$. Now $\operatorname{ord}(H/(mr))=177147$.
  At $e=1$ use $3(262444-177147)<354294$.
* At $e=-1$ apply the [corrected comparison](../cost20/README.md#recovering-the-gap)
  through 531440 with $E_1=(Y_*-X_*^2)/r+\lambda L+\lambda$.
  For $j=-1$ the hit $3h(u)-354294\le433038$
  differs from 177147 and 354294, and the correction
  has no next term below 472392. For $j=1$ we need
  $\operatorname{ord}E_1=177147$.
* For $g=-1$ use the [same cancellation](../cost23/README.md#zero-constant-of-v)
  with $J=W/t^{59049}$ to get $Z=J^{27}+J^9\bmod r$.
  Thus the gap is at most $9(87484-59049)=255915$.

### Nonzero sign

Take $g=1$. Keep the digits through p raw and q
normalized. Write $\sigma=p-Q_0\ne0$, $\ell=P_0$,
$\lambda=\sigma\ell$ and $W=\sigma(Q-pP^2)$.
By the [nonzero-sign formula](../cost23/README.md#nonzero-constant-of-v),
$E_1/t^{118098}$ through 65607 has support only
on multiples of three. At $3k$ the coefficient is
$$
 \lambda W_{39366+k}
 +[3\mid k] (W+P^2)_{39366+k/3}
 +[k=0]\lambda(q-\sigma p).
$$
The target is first nonzero $k=19683$. For
$0<k\le21869$ the second summand vanishes by sparse
support, since the next slot is 52488. The
[filter](filter.py) visits all 21-unit words with
both signs p and solves the constant for q. The
other sparse slots check every $k<19683$. This
leaves 1886 paths.

At $k=19683+d$ for $0\le d\le2186$ only the
coefficient of $Q-pP^2$ at $59049+d$ matters.
The first gap of P is at least 39366 so the
test reduces to $Q_{59049+d}+p\ell P_{59049+d}$.

### Two vanishing multipliers

Consider any input pair of responses $A,B$ with first
baseline degree n and input signs $A_0=\ell,B_0=v$.
Write $x_d=A_{n/2+d}, y_d=B_{n/2+d}$, and use primes
for the corresponding arrays at the next pair with
digits a,b and first baseline $3n$. Set $z=v-a$.
The pair formulas give
$$
 x'_d=[3\mid d]x_{d/3}+a\ell(1+bz)x_d+bz y_d,\qquad
 y'_d=[3\mid d] (y_{d/3}+a\ell x_{d/3}).
$$
The first equation holds for $d<n/6$ and the second
for $d<n/2$. Indeed products of two positive terms
enter at $2n/3$ in the input. In the shifted first
response we need $n/2+d$, and in the cubed terms
only $n/2+d/3$. Terms shifted by $2n$ are later.

The [scan](plus.inc) starts with row 15 and applies
these equations to reach 17, 19 and 21. For the pair
entering 17, $n=4374$ and the first formula only
holds through 728. Both formulas are valid through
2186 for the next two pairs. The two checks below
justify the longer calculation even when intermediate
array entries are unknown.

1. Row 15 is initially filled through offset 2596,
   giving $d\le409$. Whenever this does not settle
   the test, the pair entering **row 19** satisfies
   $1+bz=0$. Its first output loses the direct
   dependence on the first row-17 array. Hence both
   outputs through 2186 use that array only through
   $\lfloor2186/3\rfloor=728$. The second row-17
   array through 2186 needs only the row-15 inputs
   through 728 as well. With row 15 through 409 this
   already certifies the calculation through 1229.
2. If 1229 fails, the pair entering **row 15** also
   satisfies $1+bz=0$. The row-13 first response
   is filled through 1138 and the second through 1457.
   The pair formulas at $n=1458$ determine row 15
   through $2187+728=2915$ despite the unknown
   first-response tail. The cube reads only through
   971. In $aA^4-b(B-aA^2)^2$ through 1457 the
   linear coefficient on that tail is $a\ell(1+bz)=0$.
   A product with another positive term enters no
   earlier than $1059+486>1457$. The next shift
   at 2916 lies outside the window.

### Precision audit

As in the [preceding audit](../cost24/README.md#precision-audit),
assume only row-11 values through 572. This fixes the
second response of row 13 through 1457 and the first
through 1058. The resulting row-15 uncertainty starts
in its first response at $d=330$. If the multiplier
$1+bz$ entering row 15 vanishes, the argument in
step 2 eliminates it throughout the required range.

For $d<990$ the cubed terms in the array recurrences
only read indices below 330. For the pair entering row 17
the first recurrence ends at 728, but whenever $d>409$
is needed step 1 discards its later terms. The second
recurrence remains valid. Hence only direct propagation
through the first arrays can matter in this range.
The scanner checks that for any hit at $d\ge330$
some multiplier $1+bz$ entering rows 15,17,19,21
vanishes, and at $d\ge990$ the one entering 15
vanishes. This covers all indices through the hit.
The tests at zero are already below 330.

### Coverage and results

The [driver](scan.py) computes row 11 from the
[degree-814 representatives](../scale13/README.md)
through offset 652. Row 13 uses shifts 486 and 972
for its first response through 1138. Its second
response through 1457 requires only the cube through
input index 485 and a fourth power through 485
at shift 972. For the ordinary row-15 cutoff of
2596 the shift is 1458, needing row 13 through
1138. Thus degree 814 suffices, contrary to the
forecast.

The [output](expected.txt) gives the two longest
unprefixed cases as a binary index for the first
eleven units (0 denotes 1), then the next ten digits
and raw p. The histograms of $9d$ for the second
nonzero k cover zero initial zeros first and then all
403 representatives up to the fixed point at 402.
Among 346177 tests with the required first term,
two need more than 1229 additional indices. Both
have $d=1377$, so the maximum gap of Z here is
$9\cdot1377=12393$, before the correction at 177147.

## Limits and replay

The vanishing multipliers and descent counts are
finite assertions for this length. They do not prove
an induction. Run here with Python 3 and C++17.
Reuse existing level-eight rows or regenerate as shown.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B ../cost20/algebra.py
python3 -B minus.py > "$work/minus"
python3 -B descend.py "$work/minus" | diff -u descend.txt -
python3 -B filter.py > "$work/jobs"
python3 -B ../scale13/rows.py "$work/rows"
python3 -B scan.py "$work/rows" "$work/jobs" | diff -u expected.txt -
~~~
