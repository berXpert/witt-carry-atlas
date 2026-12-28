# Level twenty-two · Sixteenth sharp endpoint

Base `e3e891459c6ff0aee17ff70e0726c35a382574c0` · [Forecast and stopping rule](prediction.md) · [Descent](descent.txt) · [Prior cases](audit.txt) · [Midpoints](middle.txt) · [Corrections](boundaries.txt) · [Plus](expected.txt)

For arbitrary initial zeros followed by 45 units attaining
orders $(62762119218,125524238436)$, let s be the second
leading sign and d the last digit. Then
$$
 d=s\quad\Longleftrightarrow\quad
 [sB_{45}-A_{45}^2]\ne0\text{ in }H^1(C_{161941764407}).
$$
The sharp inclusive endpoint given s and the
[filtered discrepancy class](../synthetic/README.md)
is **161941764406**. Exactly eight matching words reach it.
Start with `2111e21`, append fifteen alternating pairs
beginning 22 then 11, then `121`, any unit j and four copies
of any unit k. Here e is either unit. Change only the last
digit to $-k$ to obtain each opposite control. The
[delay theorem](../delay15/README.md) at $r=15$ gives
trigger k in both words, a first noncube term at the
endpoint for the match and none through it for the control.

All 3592 previous exceptions return at depth one.
Stopping at the first delayed pair leaves 2736 paths for
the midpoint test. The linear precision rule reaches its
first unavailable term in 38688 tests. In half of them
the first correction cancels. A second correction at
five-thirds of the cutoff resolves every remaining case.

This is a research proof with finite checks. It excludes
interior zeros. Simultaneous invertible substitution over the
ternary field preserves visibility by the chain rule. The
coefficient calculations use the original word parameter.

## Inherited precision

Shift the [fifteenth ledger](../cost28/README.md#inherited-comparisons)
up one pair. Strip baseline powers, write
$h(F)=\operatorname{ord}\partial F$ for $\partial=t\,d/dt$
and use signs for digits. The digit h beside i is distinct
from the function h.

| Units | Pair | Responses | Baseline degrees |
|---:|---|---|---|
| 27 | | A,B | 3188646,6377292 |
| 29 | i,h | P,Q | 9565938,19131876 |
| 31 | p,q | u,v | 28697814,57395628 |
| 33 | g,j | $X_*,Y_*$ | 86093442,172186884 |
| 35 | e,f | $A_*,B_*$ | 258280326,516560652 |

Use the preceding ledger's names for later rows.
The [last two maps](../compose/README.md) require
$161941764407-104603532030=57338232377<17\cdot3486784401-1$.
Opposite digits vanish. For matches the shifts total
125524238436 with baseline 27894275208, leaving 8523250762.
The ordinary first product ends by
$53980588138-34867844010-13947137604=5165606524$,
before the other derivative at 5811307334 or later.
The remaining comparisons use triple weights. Earlier
endpoint bounds grow by at most three and lower bounds of
the form $k3^n-1$ by at least three.

* At $\rho=0$ compare $2324522934+h(D_{39})+3l$
  with the other lower bound
  $\min(4649045868+3l+h(D_{39}),9298091736)$.
  Here $D_{39}$ is the first row-39 response and l
  the row-40 delay. Since $h(D_{39})\le1721868844$
  only $l\ge1492286328$ needs testing. For $k=-1$
  use $774840978+573956284$. For $k=1$ use
  $3(191318764-129140163)<258280326$,
  $516560652+191318764<717445350$ and
  $9(63772924-43046721)<258280326$.
  The [reverse rule](../delay15/README.md#when-does-the-delay-propagate)
  sends alternating offsets below 497428776 below
  1492286328. The two preceding offsets 516560653
  give absolute degree $24\cdot258280326+1=6198727825$,
  so $l=h(D_{39})=1549681957$ and
  $2324522934+4\cdot1549681957=8523250762$.
* Otherwise orient $\rho=1$. For $q=-1$ use
  $4649045868+h(D_{39})$. At $q=1$ the first
  division leaves 3874204894. At $i=-1$ compare
  $9w-2324522934+774840978+h(x)$ with
  $1549681956+3w+h(x)$ for $w\le516560653$
  excluding 516560652. The earlier hit is by
  3673320205. Use $4649045868+3673320205<1594323\cdot5227$.
  The mixed derivative starts at least at
  $3099363912+258280326+387420488$.
* At $i=1$ the same tests end at $h(D_{39})$
  or $1549681956+h(x)$. Only $k=-1$ remains after
  the next division, with budget 2324522938.

## Stopping at the first delayed pair

Apply the [preceding minus comparison](../cost28/README.md#minus--three-stopping-depths).
For $a=-1$ compare $27w-3357644238$, $3w-258280326$
and $86093442+w$. The first two add at 129140163
and 172186884 is excluded. At $a=f=1$ use
$172186884+h(X_*)$. For $a=1,f=-1$ the divisions
cost 6887475360 and the comparison is valid through
136186677.

For $e=1$ the least first slot of $L=v-gu^2$ is slot four,
$14348907(1-3^{-4})=14171760$. Hence
$w=\operatorname{ord}Y_*\ge42515280$.
The [81st-power comparison](../cost20/algebra.py)
through 100737594 uses $81w-3443737680$,
$27w-1119214746$ and $3w-86093442$ against $28697814+w$.
At 43046721 the first three agree, with leading sum
divided by the leading trit equal to $\lambda=u_0$.
The tie at 57395628 is excluded.

At $e=-1$ orient $L_0=1$. At $j=-1$ use
$57395628+h(u)$. For $j=1$ after the scalar tests
and a further division of cost 57395628, use
$C\partial u+E\partial v$ with error starting at 57395628.
Only $D_0=-1$ remains, with $C_0=0,E_0=1$.
Set $b=9565938$, $M=3b/2=14348907$, $W=Q-pP^2$.
At offsets $M(1-3^{-i})$ use
$C_i=g\lambda(-D_i-v_i-(g-1)\lambda u_i)$.
Ten slots are available since $D_i$ reads through
$i+5$ and the input has fifteen.

At the current baseline B and local digits p,q
use the [descent criterion](../cost24/README.md#when-to-move-back-one-pair).
If the local $W_0$ is nonzero, the next first
multiplier is a unit precisely when
$$
 C_1(1+qW_0)+qE_0W_0\ne0 .
$$
In this case the first product wins. Otherwise divide
by $t^{2B}$ and continue with one fewer slot.
If $W_0=0$, stop dividing immediately. Here
$h(u)=B+h(P)$ and $h(v)\ge3B+h(P)$ in local
notation. Any first multiplier hit before $2B$
settles the comparison, so use **all** remaining
slots and then the midpoint test if needed.

For the eight stages used the first derivative bounds
are 7085884, 2361964, 787324, 262444, 87484, 29164,
9724, 3244. They lie below the respective second bounds
7971614, 2657204, 885734, 295244, 98414, 32804,
10934, 3644. Each first bound is below its baseline.
Restoring a unit-multiplier hit stays below three
times each successive baseline. For a delayed hit
the bound is $3B+h(P)$ strictly. An earlier division
at baseline n introduces error at least
$\min(n+h(P_n),2n)$ after division, where $P_n$
is its input. After all later divisions this is
at least $\min(3B+h(P_n),3B+n)$ since the later
costs sum to $n-3B$. The earlier input has strictly
larger derivative order than the local P by the
successive derivative bounds. This proves that
every stop used is inside the error window.
Restoring all divisions gives a bound below
$3b+7085884<57395628$, and
$6887475360+57395628+57395628<8523250762$.

### Census and recurrence

The [driver](minus.cpp) and [gate](descent.inc)
count $2^{33}$ extensions. Before testing a row,
use its second constant and first three pairs of
positive slots as a 2187-entry table key. The earlier
constant and T tests read no further. The first
digit is fixed to 1 and the opposite sign counted
by symmetry. Indeed reversing all raw trits negates
both sparse arrays by the [pair recursion](../support/check.py).
For $L_0\ne0$ the normalizing sign reverses too, leaving
the normalized data identical. For $L_0=0$ the
[finite symmetry check](symmetry.py) verifies equality
of the delayed gate for both raw signs and both last
digits on every one of 1458 relevant keys. The first
slot of L is unchanged. For midpoint checks both
raw words are evaluated separately.

The [output](descent.txt) lists one raw sign per
remaining pair, its orienting sign, normalized g
and number of divisions. The delay line counts slots
0 through 5 and silence through 5, with a final
unused counter. The four counts lines give delayed,
opposite, matching and exhaustion respectively.
Index zero counts pending midpoint tests, and index
i counts resolution at step i, using divisions plus
first nonzero slot index for a delayed stop.

| Branch | First step | Later sparse hits | Midpoint |
|---|---:|---:|---:|
| Opposite | 2603720 | 0 | 0 |
| Matching | 1163032 | 544206 | 16 |
| Delayed | 2325512 | 1173944 | 2720 |

For each [preceding residual](../cost28/descend.txt)
$(w,s,g)$ append $sg,s$ to w and reverse orientation.
The [audit](audit.py) checks all 2792 previous matching
and 800 delayed paths. All return at matching depth
one. The total matching count 1707254 also equals the
preceding exceptional count. This numerical equality
alone would not identify the individual paths.

## The next correction

The [composed precision rule](../cost28/README.md#precision-after-composition)
uses midpoint arrays x,y from normalized input offset
$n/2$ and the linear map
$$
 \binom{x'}{y'}=
 \begin{pmatrix}a\ell(1+bz)+\Phi&bz\\a\ell\Phi&\Phi\end{pmatrix}
 \binom{x}{y}+\binom{e_x}{e_y}
$$
for local digits a,b, first sign $\ell$, next second
constant z and $\Phi$ substituting $t^3$.
The error orders are at least $n/6,n/2$.
An error at order m with first surviving route
$\Phi^j$ therefore has exclusive cutoff $3^jm$.
Take the minimum after collecting coefficients on
each error, also including row-15 input cutoffs 410
(or 729 with the incoming loss) and 729 as before.

The [forecast](prediction.md) specified the first
boundary correction. For the cases where that sum
vanishes we need the following refinement. In the
input arrays before shifting to the midpoint, take
$u,v$ at offsets $n/3,4n/9$ of the first response
and let $t,j$ be the corresponding coefficients
of the second response minus a times the first
square. The first two possible error terms are

| Error | Order m | Coefficient at m | Coefficient at $5m/3$ |
|---|---:|---|---|
| First | $n/6$ | $-b(t^2+za u^2)$ | $b(tj+za uv)$ |
| Second | $n/2$ | $-a u^2+bz^4$ | $a uv+bz t$ |

Indeed the first nonlinear square uses two positive
terms, starting at $2n/3$ and then $7n/9$. Their
cross coefficient is $2=-1$. The fourth power of
the first response is linear in its positive part
below n. In the second response the same square
terms enter cubed. The shift $2n$ also contributes
the fourth power of the intermediate response, with
first positive term $z^3t=zt$ at relative offset
$n/3$. This proves both formulas and excludes any
intervening nonlinear term.

At common cutoff K, sum these entries with the
first surviving route coefficient on every tied
error. Untied nonlinear routes have cutoff at least
$3K$, since these cutoffs are powers of three.
When the row-15 first tail ties, the code stops
before K. Otherwise its first possible obstruction
after K is at least $410K/243>5K/3$ if its cutoff
is of the form $410\cdot3^j$, and at least $3K$
if a power of three. The second input is available
through offset 1215 from midpoint 2187. Indeed for
row-13 input $A,B$ and digits i,j, take $U=B-iA^2$.
Through 3402 the second response is
$U^3+jt^{2916}U^4$. The input indices needed are at
most 1134 for the cube and 486 for the fourth power,
within 1138 and 1457 for A and B. Thus its tail
at 729 is known through $5\cdot729/3=1215$.
The linear terms are evaluated at every possible
index, including inside the gap between corrections.

### Midpoint evidence

The [forms](forms.py) use the [preceding midpoint equations](../cost28/README.md#the-remaining-3592-paths)
with M tripled. Depth zero tests C. At depth one
the first division leads to a delayed sign as
checked by the path test. The cap is $4782969/3^d$
at depth d, a third of the smallest midpoint.
This lies inside the jet windows since
$2516M/243>9M+M/3$ and
$1058M/243>3M+M/3$. After composition all actual
cutoffs are at most 531441, so their extensions
through five-thirds remain below the cap at both
depths. Each successful hit is before twice the
corresponding baseline, as required by the stopping
rule. The arrays of the raw word are read with a
common sign suppressed. Accordingly the computed
correction terms are multiplied by the normalizing
sign to express them in the same orientation.

The [tests](middle.txt) report offset plus 100000
times the number of divisions, with 119999 reserved
for unresolved cases. The maximum at depth zero is
98415, and at depth one it is 2187. The [boundary
replay](boundaries.txt) retains only hits at or beyond
the first cutoff. The counts cover all 403 initial-zero
representatives, including the fixed point at 402.

| First cutoff | First correction succeeds | Second correction succeeds | Second offset |
|---:|---:|---:|---:|
| 6561 | 12896 | 12896 | 10935 |
| 19683 | 6448 | 6448 | 32805 |

All 1102608 tests close. A hit in a midpoint array
is sufficient even if an earlier untested term also
exists.

## Independent plus comparison

Use the [preceding plus proof](../cost28/README.md#plus--which-corrections-survive)
at triple weights. With $r=t^{28697814}$, $m=r^3$,
$U=Y_*-eX_*^2$, $H=B_*-aA_*^2$, compare
$3w-774840978$, $9w-3099363912$ and $258280326+w$
for $w=3\operatorname{ord}H$. The preceding delay
excludes 516560652. Without cancellation use
$516560652+516562839+191318764=1224442255$.
Only $w=387420489$ with $\lambda=1$ can cancel.
A positive gap of $Z=H/t^{129140163}$ below 28697814
suffices.

* For $f=a$ use $h(A_*)=86093442+h(X_*)\le149866366$,
  giving gap at most 20726203.
* Otherwise orient $U_0=-1,f=1$ with either first
  sign. Now $\operatorname{ord}(H/(mr))=14348907$.
  At $e=1$ use $3(21257644-14348907)<28697814$.
* At $e=-1$ use the [corrected comparison](../cost20/README.md#recovering-the-gap)
  through 43046720 with $E_1=(Y_*-X_*^2)/r+\lambda L+\lambda$.
  At $j=-1$ the hit $3h(u)-28697814\le35075118$
  differs from 14348907 and 28697814. The correction
  has no next term below 38263752. For $j=1$ we need
  $\operatorname{ord}E_1=14348907$.
* For $g=-1$ put $J=W/t^{4782969}$. The [same cancellation](../cost23/README.md#zero-constant-of-v)
  gives $Z=J^{27}+J^9\bmod r$, with gap at most
  $9(7085884-4782969)=20726235$.

For $g=1$ keep the digits through p raw and q normalized.
Set $\sigma=p-Q_0\ne0$, $\ell=P_0$, $\lambda=\sigma\ell$,
$W=\sigma(Q-pP^2)$. Through 4842018 the [nonzero-sign formula](../cost23/README.md#nonzero-constant-of-v)
for $E_1/t^{9565938}$ has support only at $3k$
with coefficient
$$
 \lambda W_{3188646+k}+[3\mid k](W+P^2)_{3188646+k/3}
 +[k=0]\lambda(q-\sigma p).
$$
The target is first nonzero $k=1594323$. For
$0<k\le1614006$ the second summand vanishes by the
next slot at 4251528. The filter build visits every
29-unit word and both p, solves the constant for q
and checks all remaining sparse slots below 4782969.
This gives 16128 paths.

At $k=1594323+d$ test $\bar Q_d+p\ell\bar P_d$
at midpoint 4782969, since two positive terms of
P start at 6377292. The [scan](plus.inc) composes
seven pair matrices backwards, applying the precision
rule above with exclusive cap 59049. At cutoff
729 or 2187 the first row-15 error multiplier at
that cutoff must vanish for the correction test.
At 729 add the row-15 second coefficient at 2916
and row-17 first error, each times its multiplier.
At 2187 use the same contributions via $\Phi$,
plus direct terms from the row-17 second error and
row-19 first error, as follows from the error table.
One unprefixed case needs the 2187 correction.

The [output](expected.txt) records its eleven-digit
binary index, remaining eighteen raw digits and p.
The histograms of $9d$ cover the unprefixed control
first and then all 403 representatives. Bin zero
would indicate a failed test. All 3011216 tests
close, with maximum $9\cdot19683=177147$ before
the correction at 14348907.

## Scope and replay

These are finite research arguments for the stated
family. They leave general induction open. Global
degrees and products of precision bounds require
64-bit signed integers or Python integers. Counts
for the full census use 64 bits. The local scans use
3403-entry coefficient arrays, with trit convolutions
bounded by $4\cdot3403$. Their histogram counts are
at most $16128\cdot403$. The largest actual midpoint
cutoff is 531441.

Use Python 3, C++17 and POSIX threads. Existing degree-814
rows may be reused.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B ../cost20/algebra.py
python3 -B symmetry.py
c++ -O3 -std=c++17 minus.cpp -o "$work/minus"
"$work/minus" | diff -u descent.txt -
python3 -B audit.py | diff -u audit.txt -
python3 -B forms.py > "$work/forms"
python3 -B ../scale13/rows.py "$work/rows"
python3 -B middle.py "$work/rows" "$work/forms" 403 | diff -u middle.txt -
python3 -B boundaries.py "$work/rows" "$work/forms" 403 | diff -u boundaries.txt -
c++ -O3 -std=c++17 -DFILTER minus.cpp -o "$work/filter"
"$work/filter" > "$work/jobs"
python3 -B scan.py "$work/rows" "$work/jobs" 403 | diff -u expected.txt -
~~~
