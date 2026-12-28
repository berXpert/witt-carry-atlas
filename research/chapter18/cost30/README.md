# Level twenty-three · Seventeenth sharp endpoint

Base `e4728979bf40f90815ada9cd5251f99e771cf546` · [Forecast](prediction.md) · [Descent](descent.txt) · [Audit](audit.txt) · [Midpoints](middle.txt) · [Boundary hits](boundaries.txt) · [Plus](expected.txt) · [Final eight](extra.txt)

For arbitrary initial zeros followed by 47 units attaining orders
$(188286357654,376572715308)$, let s be the second leading sign
and d the last digit. Then
$$
 d=s\quad\Longleftrightarrow\quad
 [sB_{47}-A_{47}^2]\ne0\text{ in }H^1(C_{485825293211}).
$$
The sharp inclusive endpoint given s and the
[filtered discrepancy class](../synthetic/README.md)
is **485825293210**. Exactly eight matching words attain it
for each initial zero count. Start with `2111e21`, append
sixteen alternating pairs starting 22 then 11, then `212`,
any unit j and four copies of any unit k. Here e is either
unit. Change just the last digit to $-k$ for each opposite
control. The [delay theorem](../delay15/README.md) at $r=16$
gives trigger k in both words, with first noncube term at
the endpoint for the match and none through it for the control.

A recurrence for the first multiplier explains why all 2736
previous residual cases resolve after one step. Of the new
midpoint tests, 25792 reach the fourth possible correction.
The first two corrections alone no longer suffice.

This is a research proof with finite checks. It excludes
interior zeros. Simultaneous invertible substitution over
the ternary field preserves visibility by the chain rule.
The calculations use the original word parameter.

## Inherited precision

Shift the [sixteenth ledger](../cost29/README.md#inherited-precision)
up one pair. Strip baseline powers, write
$h(F)=\operatorname{ord}\partial F$ for $\partial=t\,d/dt$
and use signs for digits. The digit h beside i is distinct
from the function h.

| Units | Pair | Responses | Baseline degrees |
|---:|---|---|---|
| 29 | | A,B | 9565938,19131876 |
| 31 | i,h | P,Q | 28697814,57395628 |
| 33 | p,q | u,v | 86093442,172186884 |
| 35 | g,j | $X_*,Y_*$ | 258280326,516560652 |
| 37 | e,f | $A_*,B_*$ | 774840978,1549681956 |

Use the preceding ledger's names for later rows.
The [last two maps](../compose/README.md) require
$485825293211-313810596090=172014697121<17\cdot10460353203-1$.
Opposite digits vanish. For matches the shifts total
376572715308 with baseline 83682825624, leaving 25569752278.
The ordinary first product ends by
$161941764406-104603532030-41841412812=15496819564$,
before the other derivative at 17433922004 or later.
The remaining comparisons use triple weights. Earlier
endpoint bounds grow by at most three and lower bounds of
the form $k3^n-1$ by at least three.

* At $\rho=0$ compare $6973568802+h(D_{41})+3l$
  with the other lower bound
  $\min(13947137604+3l+h(D_{41}),27894275208)$.
  Here $D_{41}$ is the first row-41 response and l
  the row-42 delay. Since $h(D_{41})\le5165606524$
  only $l\ge4476858984$ needs testing. For $k=-1$
  use $2324522934+1721868844$. For $k=1$ use
  $3(573956284-387420489)<774840978$,
  $1549681956+573956284<2152336050$ and
  $9(191318764-129140163)<774840978$.
  The [reverse rule](../delay15/README.md#when-does-the-delay-propagate)
  sends alternating offsets below 1492286328 below
  4476858984. The two preceding offsets 1549681957
  give absolute degree $24\cdot774840978+1=18596183473$,
  so $l=h(D_{41})=4649045869$ and
  $6973568802+4\cdot4649045869=25569752278$.
* Otherwise orient $\rho=1$. For $q=-1$ use
  $13947137604+h(D_{41})$. At $q=1$ the first
  division leaves 11622614674. At $i=-1$ compare
  $9w-6973568802+2324522934+h(x)$ with
  $4649045868+3w+h(x)$ for $w\le1549681957$
  excluding 1549681956. The earlier hit is by
  11019960589. Use $13947137604+11019960589<4782969\cdot5227$.
  The mixed derivative starts at least at
  $9298091736+774840978+1162261466$.
* At $i=1$ the same tests end at $h(D_{41})$
  or $4649045868+h(x)$. Only $k=-1$ remains after
  the next division, with budget 6973568806.

## Stopping at the first delayed pair

Apply the [preceding minus comparison](../cost29/README.md#stopping-at-the-first-delayed-pair).
For $a=-1$ compare $27w-10072932714$, $3w-774840978$
and $258280326+w$. The first two add at 387420489
and 516560652 is excluded. At $a=f=1$ use
$516560652+h(X_*)$. For $a=1,f=-1$ the divisions
cost 20662426080 and the comparison is valid through
408560031.

For $e=1$ the least first slot of $L=v-gu^2$ is slot four,
$43046721(1-3^{-4})=42515280$. Hence
$w=\operatorname{ord}Y_*\ge127545840$.
The [81st-power comparison](../cost20/algebra.py)
through 302212782 uses $81w-10331213040$,
$27w-3357644238$ and $3w-258280326$ against $86093442+w$.
At 129140163 the first three agree, with leading sum
divided by the leading trit equal to $\lambda=u_0$.
The tie at 172186884 is excluded.

At $e=-1$ orient $L_0=1$. At $j=-1$ use
$172186884+h(u)$. For $j=1$ after the scalar tests
and a further division of cost 172186884, use
$C\partial u+E\partial v$ with error starting at 172186884.
Only $D_0=-1$ remains, with $C_0=0,E_0=1$.
Set $b=28697814$, $M=3b/2=43046721$, $W=Q-pP^2$.
At offsets $M(1-3^{-i})$ use
$C_i=g\lambda(-D_i-v_i-(g-1)\lambda u_i)$.
Ten slots are retained since $D_i$ reads through
$i+5$ and the input has sixteen.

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

For the ten available stages the first derivative bounds
are 21257644, 7085884, 2361964, 787324, 262444, 87484,
29164, 9724, 3244, 1084. They lie below the respective second bounds
23914844, 7971614, 2657204, 885734, 295244, 98414,
32804, 10934, 3644, 1214. Each first bound is below its baseline.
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
$3b+21257644<172186884$, and
$20662426080+172186884+172186884<25569752278$.

### Recurrence at a delayed pair

On any oriented survivor of the five scalar tests through
$D_0=-1$, write $c=C_1$. Append the pair $(g,1)$ in this
orientation and reverse orientation. The new gate with
$g'=1$ passes and
$$
 c'=[g=1]-gc .
$$
To verify this, fix the two signs $\lambda,g$. The input
constants are $\lambda,g+1$. The [sparse step](../support/check.py)
and all six readings (five tests and c) are affine in the
first six positive slots of both arrays. Every product of
two array entries in these formulas has one fixed constant.
Evaluate at the origin and twelve coordinate vectors. The
[affine check](recurrence.py) eliminates the five old residual
forms from the five new ones and $c'+gc-[g=1]$, obtaining
zero on all thirteen inputs for all four sign choices.
These points determine every affine form, proving the identity.

At $g=-1$ a pending delayed test has $c=0$. At $g=1$
an unresolved first step requires $q=-1,c=1$ since
$W_0=-1$. In either case $c'=0$ and the new pair has
$q'=-1,W'_0=-1$, so the first test returns a unit.
This predicts the return for any such survivor with enough
slots. It leaves open how often new delayed cases arise.

### Census

The [driver](minus.cpp) and [gate](descent.inc) cover
$2^{35}$ extensions. Fix first digit 1, tabulate by the
second constant and first five positive slots of both
arrays after 29 units, then append two pairs and the raw
choice of g. These $3^{11}$ keys suffice because output
slot i reads only input slots at or below i. The first
three slots determine the delayed gate and the first five
determine $D_0$. Expand longer rows only on survival.
The [sign check](../cost29/symmetry.py) covers the delayed
gate on all 1458 relevant keys and both last digits.
Otherwise reversing every raw digit reverses both sparse
arrays and the normalizing sign. Midpoint tests use both
raw words separately.

The [output](descent.txt) lists one sign per pair of
residual words, its orientation, normalized g and number
of divisions. The delay line counts slots 0 through 5,
silence through 5 and an unused counter. The four counts
lines cover delayed, opposite, matching and exhaustion.
Index zero records pending tests. Positive indices count
steps, using divisions plus first nonzero slot for a delayed
hit. No path exhausted the available divisions.

| Branch | First step | Later sparse hits | Midpoint |
|---|---:|---:|---:|
| Opposite | 10850044 | 0 | 0 |
| Matching | 5314782 | 2498160 | 208 |
| Delayed | 10372928 | 5115144 | 14064 |

The [audit](audit.py) extends each [old residual](../cost29/descent.txt)
$(w,s,g)$ by $sg,s$ in raw digits and checks matching
depth one in orientation $-s$. This covers all 2720 delayed
and 16 matching cases. The new matching total 7813150
also equals the previous total of scalar survivors.

## Corrections through twice the first cutoff

Use the [linear midpoint system](../cost28/README.md#precision-after-composition)
with input baseline n, arrays x,y starting at offset $n/2$,
local digits a,b, first sign $\ell$, next second constant z
and dilation $\Phi:t\mapsto t^3$.
$$
 \binom{x'}{y'}=
 \begin{pmatrix}a\ell(1+bz)+\Phi&bz\\
 a\ell\Phi&\Phi\end{pmatrix}
 \binom{x}{y}+\binom{e_x}{e_y}.
$$
The respective first error bounds m are $n/6,n/2$.
Let $u_i,t_i$ denote slots $n(1-3^{-i})/2$ of the first
response and of the second minus a times the first square.
Write $u=u_1,t=t_1$. Take nonintegral slots as zero.
Through orders strictly below $2m$ the entire error list is

| Error | At m | At $(2-3^{-j})m$, $j\ge1$ |
|---|---|---|
| First | $-b(t^2+za u^2)$ | $b(t t_{j+1}+za u u_{j+1})$ |
| Second | $-a u^2+bz^4$ | $a u u_{j+1}+bz t_j$ |

Indeed, in each square we need sums below $5n/6$.
The two smallest positive slots are $n/3,4n/9$.
Twice the latter exceeds the bound. Thus one factor
must have slot one and the other be strictly below the
midpoint. The cross coefficient is $2=-1$. The fourth
power in the shifted first response remains linear in
its positive part below n. The same square terms enter
cubed in the second response. Its fourth power at shift
$2n$ adds $z^4$ and the terms $z^3 t_j$ below the
midpoint, giving the table. This proves the forecast
at $17m/9$ and also accounts for $53m/27$.

For each intermediate error collect its polynomial in
$\Phi$ in the target observation. If the first nonzero
term has exponent h, the exclusive bound is $3^hm$.
Take the minimum K including the row-15 inputs below.
At a power-of-three cutoff, sum the table contributions
on all tied routes weighted by their coefficients.
All untied nonlinear routes start at least at $3K$.
Only $3^j\mid K$ can contribute, and every power-of-three
K used is at most $531441=3^{12}$. The linear part is
evaluated throughout, including between corrections.

### Coupled input tails

The [degree-814 rows](../cost25/README.md#coverage-and-results)
give row-13 inputs A,B through offsets 1138 and 1457.
For digits i,j entering row 15 put $U=B-iA^2$, $z=U_0$.
The first midpoint array starts at 2187 with exclusive
bound 410, improving to 729 if $1+jz=0$. The second has
ordinary bound 729. A tied first input ends the calculation
strictly before K. Otherwise the first potential unknown
at $410K/243$ can precede $17K/9$.

Through degree 3644 the second response is
$U^3+jt^{2916}U^4$, requiring U through 1214 for the cube
and 728 for the shifted term. For $410\le t\le485$
let $r=A_{729+t}$ be unknown. Its contribution to the
first midpoint array at t is $i\ell(1+jz)r$ from the
shifted fourth power and square. Its contribution to
the second at $3t$ is $i\ell r$ from the cube. No positive
slot can multiply r here since $1139+486>1214$.
If the first input enjoys the improved bound the same
first-array cancellation holds through t equal to 728,
since $1139+486>1457$.

At offset $3^h t$ the [test](middle.inc) therefore
requires $(1+jz)x_h+y_{h-1}=0$ for the two multiplier
polynomials, taking $y_{-1}=0$. Only these t can occur
with an unknown input before $2K$, since
$2K/(K/243)=486$ and the second tail is needed strictly
below $2\cdot729$. This also checks missing contributions
when just one multiplier is present. All other unknowns
are beyond the window. Unused input entries can therefore
be filled arbitrarily but consistently in the two responses.

### Midpoint checks

Use the [multiplier equations](../cost28/README.md#the-remaining-3592-paths)
at M, or $M/3$ after one division. The cap is $3^{15}/3^d$
at depth d, a third of the local midpoint. This lies
inside the jet windows since $2516M/243>9M+M/3$ and
$1058M/243>3M+M/3$. Even twice the largest actual cutoff
lies below both caps. The [forms](forms.py) calculate
the multipliers by unit-vector substitution and restore
each correction to raw orientation by the sign s.

The [tests](middle.txt) cover 403 initial-zero representatives
through the fixed point at 402. The first histogram uses
zero initial zeros. Depth one uses offset plus 100000.
At depth zero offsets above 100000 are encoded as 110000
plus offset divided by 81. Bin 119999 denotes failure.
All 5751616 tests close. The largest hits are 177147 at
depth zero and 6561 at depth one. The [separate count](boundaries.txt)
of hits reaching K gives

| K | K hit | $5K/3$ hit | $17K/9$ hit | $53K/27$ hit |
|---:|---:|---:|---:|---:|
| 19683 | 19344 | 12896 | 0 | 0 |
| 59049 | 51592 | 25800 | 0 | 25792 |

The fourth correction is at 115911. A hit suffices even
if a term before the tested midpoint also survives.

## Independent plus comparison

Use the [preceding plus proof](../cost29/README.md#independent-plus-comparison)
at triple weights. With $r=t^{86093442}$, $m=r^3$,
$U=Y_*-eX_*^2$, $H=B_*-aA_*^2$, compare
$3w-2324522934$, $9w-9298091736$ and $774840978+w$
for $w=3\operatorname{ord}H$. The preceding delay
excludes 1549681956. Without cancellation use
$1549681956+1549688517+573956284=3673326757$.
Only $w=1162261467$ with $\lambda=1$ can cancel.
A positive gap of $Z=H/t^{387420489}$ below 86093442
suffices.

* For $f=a$ use $h(A_*)=258280326+h(X_*)\le449599090$,
  giving gap at most 62178601.
* Otherwise orient $U_0=-1,f=1$ with either first
  sign. Now $\operatorname{ord}(H/(mr))=43046721$.
  At $e=1$ use $3(63772924-43046721)<86093442$.
* At $e=-1$ use the [corrected comparison](../cost20/README.md#recovering-the-gap)
  through 129140160 with $E_1=(Y_*-X_*^2)/r+\lambda L+\lambda$.
  At $j=-1$ the hit $3h(u)-86093442\le105225330$
  differs from 43046721 and 86093442. The correction
  has no next term below 114791256. For $j=1$ we need
  $\operatorname{ord}E_1=43046721$.
* For $g=-1$ put $J=W/t^{14348907}$. The [same cancellation](../cost23/README.md#zero-constant-of-v)
  gives $Z=J^{27}+J^9\bmod r$, with gap at most
  $9(21257644-14348907)=62178633$.

For $g=1$ keep the digits through p raw and q normalized.
Set $\sigma=p-Q_0\ne0$, $\ell=P_0$, $\lambda=\sigma\ell$,
$W=\sigma(Q-pP^2)$. Through 14526054 the [nonzero-sign formula](../cost23/README.md#nonzero-constant-of-v)
for $E_1/t^{28697814}$ has support only at $3k$
with coefficient
$$
 \lambda W_{9565938+k}+[3\mid k] (W+P^2)_{9565938+k/3}
 +[k=0]\lambda(q-\sigma p).
$$
The target is first nonzero $k=4782969$. For
$0<k\le4842018$ the second summand vanishes by the
next slot at 12754584. The [filter](filter.cpp) uses the
same five-slot table after 27 units and appends two
pairs to reach row 31. Choose p, require $\sigma\ne0$
and solve for q at k zero. Keep both raw orientations,
since reversing all digits and p flips $\sigma,\ell$
but preserves W, $\lambda$, and normalized q. Check
the remaining sparse slots below 14348907. This leaves
26944 paths.

At $k=4782969+d$ the reading is proportional to
$\bar Q_d+p\ell\bar P_d$ at midpoint 14348907.
Two positive terms of P start at 19131876.
The [scan](plus.inc) composes eight pair matrices
backwards with an exclusive cap of 177147. Only the
first 59049 positive offsets are needed for the stated
comparison. Require the leading term at d zero. At
729 and 2187 use the [previous corrections](../cost29/README.md#independent-plus-comparison)
if the corresponding first input multiplier vanishes.
Two unprefixed cases need the 2187 test.

The [output](expected.txt) identifies cases by eleven-digit
binary index, remaining twenty raw digits and p. Histograms
of $9d$ show the unprefixed control then all 403 representatives.
Bin zero counts unresolved tests. There are eight in each
histogram, so all are unprefixed. The [additional replay](extra.txt)
uses their exact forms with positive d and $K=19683$.
Four resolve at K, two at $5K/3$ and two at $17K/9$.
All 4213768 qualifying tests therefore close with largest
gap $9\cdot37179=334611$, before the correction at 43046721.
The [combined check](gaps.py) converts the extra histogram from d
to 9d before comparing it with the first scan's maximum of 295245.

## Scope and replay

These finite results leave induction in the number of units
open. Use Python integers or signed 64-bit arithmetic for
absolute degrees and precision products. Census totals use
64-bit counters. Local convolutions on 3645 entries use
trits and accumulate at most $4\cdot3645$. The local
histogram counts are bounded by $26944\cdot403$.

Run from this directory with Python 3, C++17 and POSIX
threads. Existing degree-814 rows can be reused.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B ../cost20/algebra.py
python3 -B ../cost29/symmetry.py
python3 -B recurrence.py
c++ -O3 -std=c++17 minus.cpp -o "$work/minus"
"$work/minus" | diff -u descent.txt -
python3 -B audit.py | diff -u audit.txt -
python3 -B forms.py > "$work/forms"
python3 -B ../scale13/rows.py "$work/rows"
python3 -B middle.py "$work/rows" "$work/forms" 403 | diff -u middle.txt -
python3 -B boundaries.py "$work/rows" "$work/forms" 403 | diff -u boundaries.txt -
c++ -O3 -std=c++17 filter.cpp -o "$work/filter"
"$work/filter" > "$work/jobs"
python3 -B scan.py "$work/rows" "$work/jobs" 403 | diff -u expected.txt -
python3 -B forms.py expected.txt > "$work/extra"
python3 -B middle.py "$work/rows" "$work/extra" 1 | diff -u extra.txt -
python3 -B gaps.py
~~~
