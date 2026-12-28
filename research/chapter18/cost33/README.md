# Level twenty-six · Twentieth sharp endpoint

Base `445e7f4cf333ab1286c11e6b4804d7e32dbb5f70` · [Forecast](prediction.md) · [Sparse realization](realization.md) · [Gate](descent.txt) · [Depth](depth.txt) · [Audit](audit.txt) · [Midpoints](middle.txt) · [Boundary](wide.txt) · [Plus](plus.txt)

For arbitrary initial zeros followed by 53 units attaining
orders $(5083731656658,10167463313316)$ let s be the second
leading sign and d the last digit. Then
$$
 d=s\quad\Longleftrightarrow\quad
 [sB_{53}-A_{53}^2]\ne0\text{ in }H^1(C_{13117282916567}).
$$
The sharp inclusive endpoint given s and the
[filtered discrepancy class](../synthetic/README.md)
is **13117282916566**. For each initial zero count exactly
eight matching words reach it. Start with `2111e21`,
append nineteen alternating pairs starting 22 then 11,
then `121`, any unit j and four copies of any unit k.
Here e is either unit. Change just the final digit to
$-k$ for each opposite control. The [delay theorem](../delay15/README.md)
at $r=19$ gives trigger k for both words, a first noncube
term at the endpoint for the match and none through that
degree for the control.

A [separate theorem](realization.md) answers the question
about word constraints. Every fixed finite sparse jet
occurs at every sufficiently large length with prescribed
first sign. This makes the formal examples of unbounded
sparse division depth realizable by genuine words. The
theorem leaves the midpoint readings unrestricted by its
construction. At a fixed full length a divisibility
condition excludes constant first arrays on delayed inputs.

The endpoint proof is a research argument with finite
checks. It excludes interior zeros. Simultaneous invertible
substitution over the ternary field preserves visibility
by the chain rule. Calculations use the word parameter.
For the reducer the replay uses the corrected shifts and
value window from `b98746a` and `91b431e`, integrated
separately during cycle 33.

## Inherited precision

Shift the [nineteenth ledger](../cost32/README.md#inherited-precision)
up one pair. Strip baseline powers, write
$h(F)=\operatorname{ord}\partial F$ for $\partial=t\,d/dt$
and use signs for digits. The digit h beside i is distinct
from the function h.

| Units | Pair | Responses | Baseline degrees |
|---:|---|---|---|
| 35 | | A,B | 258280326,516560652 |
| 37 | i,h | P,Q | 774840978,1549681956 |
| 39 | p,q | u,v | 2324522934,4649045868 |
| 41 | g,j | $X_*,Y_*$ | 6973568802,13947137604 |
| 43 | e,f | $A_*,B_*$ | 20920706406,41841412812 |

Use the preceding ledger's names for later rows.
The [last two maps](../compose/README.md) require
$13117282916567-8472886094430=4644396822137<17\cdot282429536481-1$.
Opposite digits vanish. For matches the shifts total
10167463313316 with baseline 2259436291848, leaving 690383311402.
The ordinary first product ends by
$4372427638858-2824295364810-1129718145924=418414128124$,
before the other derivative at 470715894134 or later.
The remaining comparisons use triple weights. Earlier
endpoint bounds grow by at most three and lower bounds of
the form $k3^n-1$ by at least three.

* At $\rho=0$ compare $188286357654+h(D_{47})+3l$
  with the other lower bound
  $\min(376572715308+3l+h(D_{47}),753145430616)$.
  Here $D_{47}$ is the first row-47 response and l
  the row-48 delay. Since $h(D_{47})\le139471376044$
  only $l\ge120875192568$ needs testing. For $k=-1$
  use $62762119218+46490458684$. For $k=1$ use
  $3(15496819564-10460353203)<20920706406$,
  $41841412812+15496819564<58113073350$ and
  $9(5165606524-3486784401)<20920706406$.
  The [reverse rule](../delay15/README.md#when-does-the-delay-propagate)
  sends alternating offsets below 40291730856 below
  120875192568. The two preceding offsets 41841412813
  give absolute degree $24\cdot20920706406+1=502096953745$,
  so $l=h(D_{47})=125524238437$ and
  $188286357654+4\cdot125524238437=690383311402$.
* Otherwise orient $\rho=1$. For $q=-1$ use
  $376572715308+h(D_{47})$. At $q=1$ the first
  division leaves 313810596094. At $i=-1$ compare
  $9w-188286357654+62762119218+h(x)$ with
  $125524238436+3w+h(x)$ for $w\le41841412813$
  excluding 41841412812. The earlier hit is by
  297538935565. Use $376572715308+297538935565<129140163\cdot5227$.
  The mixed derivative starts at least at
  $251048476872+20920706406+31381059608$.
* At $i=1$ the same tests end at $h(D_{47})$
  or $125524238436+h(x)$. Only $k=-1$ remains after
  the next division, with budget 188286357658.

## Stopping at the first delayed pair

Apply the [preceding minus comparison](../cost32/README.md#stopping-at-the-first-delayed-pair).
For $a=-1$ compare $27w-271969183278$, $3w-20920706406$
and $6973568802+w$. The first two add at 10460353203
and 13947137604 is excluded. At $a=f=1$ use
$13947137604+h(X_*)$. For $a=1,f=-1$ the divisions
cost 557885504160 and the comparison is valid through
11031120837.

For $e=1$ the least first slot of $L=v-gu^2$ is slot four,
$1162261467(1-3^{-4})=1147912560$. Hence
$w=\operatorname{ord}Y_*\ge3443737680$.
The [81st-power comparison](../cost20/algebra.py)
through 8159745114 uses $81w-278942752080$,
$27w-90656394426$ and $3w-6973568802$ against $2324522934+w$.
At 3486784401 the first three agree, with leading sum
divided by the leading trit equal to $\lambda=u_0$.
The tie at 4649045868 is excluded.

At $e=-1$ orient $L_0=1$. At $j=-1$ use
$4649045868+h(u)$. For $j=1$ after the scalar tests
and a further division of cost 4649045868, use
$C\partial u+E\partial v$ with error starting at 4649045868.
Only $D_0=-1$ remains, with $C_0=0,E_0=1$.
Set $b=774840978$, $M=3b/2=1162261467$, $W=Q-pP^2$.
At offsets $M(1-3^{-i})$ use
$C_i=g\lambda(-D_i-v_i-(g-1)\lambda u_i)$.

### Sparse descent

Use the [closed test](../cost32/README.md#repeated-division-as-an-explicit-test)
with current first input baseline B. At depth j write
$\epsilon=(-1)^j$. If the local second constant w
vanishes, stop dividing and seek a nonzero first
multiplier term before $2B$. Otherwise divide by
$t^{2B}$ exactly when $qw=1$ and $C_1=\epsilon$.
The second multiplier constant then changes to
$-\epsilon$. On failure the first derivative wins.

The driver retains thirteen slots of C, each reading
through slot $i+5$ of nineteen. The successive first
derivative bounds are 573956284, 191318764, 63772924,
21257644, 7085884, 2361964, 787324, 262444, 87484, 29164,
9724, 3244, 1084. Each is below its local B and the
respective second derivative lower bound 645700814,
215233604, 71744534, 23914844, 7971614, 2657204, 885734,
295244, 98414, 32804, 10934, 3644, 1214. As in the
preceding proof the cost after an earlier division at
baseline n down to B is $n-3B$. Its error remains at
least $\min(3B+h(P_n),3B+n)$, above the delayed hit
since the earlier input $P_n$ has larger derivative
order. Restoring all divisions gives a bound below
$3b+573956284<4649045868$ and
$557885504160+2\cdot4649045868<690383311402$.

### Census

The [driver](minus.cpp) covers $2^{41}$ extensions.
At row 29 tabulate by the second constant and first
five positive slot pairs. These $3^{11}$ keys are
closed under [pair recursion](../support/check.py).
For each consider five further digit pairs and both
raw choices of g. The delayed gate reads three slots,
and $D_0$ reads five. For survivors consider all nine
sixth-slot pairs. This decides $C_1$ and therefore
all first-step hits. Only the remaining histories
require longer arrays. The [sign check](../cost29/symmetry.py)
covers the delayed gate. Otherwise reversing all raw
digits reverses the orientation too. Fix first digit
1 and double counts. Both words are read separately
in the midpoint tests.

The [output](descent.txt) lists one representative per
pair, orientation, g and divisions. The delay line
counts slots 0 through 5, silence through 5 and an unused
counter. Counts lines cover delayed, opposite, matching
and exhaustion. Zero records pending midpoint tests.
Positive indices count steps, including the first
nonzero slot index after a delayed stop. No history
exhausted the available divisions.

| Branch | First step | Later sparse hits | Midpoint |
|---|---:|---:|---:|
| Opposite | 715556308 | 0 | 0 |
| Matching | 412621266 | 202635104 | 31552 |
| Delayed | 820302064 | 411616552 | 581872 |

The predicted 615287922 matching cases equal the
previous gate total by the [bijection](../cost31/README.md#inverting-the-gate-recurrence).
The [audit](audit.py) extends all 181040 preceding
residuals by the oriented pair $(g,1)$ and reverses
orientation. All resolve at the first comparison.
The [depth counts](depth.txt) give unit-multiplier
stops and delayed stops by actual divisions. The
maximum is six, reached by 32 delayed stops.

## Precision after composition

At the local midpoint $M/3^d$ use the [linear multiplier
equations](../cost28/README.md#the-remaining-3592-paths)
with cap $3^{18-d}$, one third of that midpoint.
This lies inside the initial windows since
$2516M/243>9M+M/3$ and $1058M/243>3M+M/3$.
Division shifts to the previous midpoint with unchanged
offset. Two positive input slots cannot meet in this
window. Only depths zero and one need midpoint tests.

The [forms](forms.py) collect the polynomials in dilation
$\Phi:t\mapsto t^3$ on every intermediate error.
For an earlier pair p,q with first sign l and second
output constant z, the backward update of x,y is
$$
 (\Phi x+p l(1+qz)x+p l\Phi y,\ qzx+\Phi y).
$$
At the final d pairs retain the direct terms from
division via the preceding implementation. At the common
first cutoff K, sum all tied [corrections](../cost30/README.md#corrections-through-twice-the-first-cutoff)
at K and every integral $(2-3^{-j})K$ strictly below
$2K$. Here $j\le16$ suffices since $K\le14348907$.
Untied nonlinear routes start at least at $3K$.
A tied first input tail initially stops the calculation
strictly before K. The [scanner](middle.inc) merges
linear positions on their common dilation lattice with
the ordered correction positions. Coincident terms
are added before testing nonvanishing.

### Input bounds and the first surviving uncertainty

For row-13 normalized inputs A,B and digits i,j entering
row 15 set $U=B-iA^2$, $l=A_0$, $z=U_0$. The
[degree-814 reduction](../scale13/README.md) uses
row-11 values through 652, so A is known through 1138.
The first midpoint input at row 15 has ordinary bound
410 from 2187, improving to 729 if $1+jz=0$. The second
has ordinary bound 729. The [joint coefficient](../cost30/README.md#coupled-input-tails)
of an unknown $A_{729+t}$ on a route $3^h t$ is
$$
 i l\big((1+jz)x_h+y_{h-1}\big),\quad y_{-1}=0 .
$$
Thus 1139 is the first possibly unknown input index
on a route with nonzero bracket, at $t=410$.

At a power-of-three K with untied first input, the
possible new unknown at twice K is $A_{1215}$, read at
$t=486$ and $3t=1458$ in the two arrays. When the
bracket already vanishes at 410, it vanishes here too.
In fact take a first coupled route with $K=729\cdot
3^{h-1}$, $z\ne0$, $y_{h-1}\ne0$, and zero bracket.
Assume no earlier direct input routes. The first
uncertainty from $A_{1139}$ surviving in the **linear
input reading** now occurs at
$$
 (729+1139)3^{h-1}=1868\cdot3^{h-1}>7K/3.
$$
It enters through $jt^{2916}U^4$ in the second response
with coefficient $y_{h-1}jz^3 i l$. Its position
is indivisible by $3^h$, so the first response cannot
cancel it. Earlier direct terms from the unknown in
the square and cube cancel by the bracket. A product
with another positive slot needs at least $1139+486$,
and a further dilation of the original unknown needs
$3\cdot410\cdot3^h$. This identifies a direct input
obstruction only. At $2K$ the intermediate nonlinear
errors already require [slot-one products with actual
midpoint inputs](../cost32/README.md#what-would-enter-at-twice-the-cutoff).
No extended nonlinear claim is needed here.

### Conservative replay

A comparison with independent ghost coefficients exposed
three earlier shifts in the row-11 reducer, now corrected
to 594, 702 and 810. The refined value calculation also
corrects $C_9$ at relative 648. The final tests additionally
treat A as unknown from 1059, since row-11 values through
572 suffice through 1058. The scanner enforces the joint
coefficient test from 330 through 485. In the ordinary
case the first tail stops before 410 if tied. If untied,
the next smaller power-of-three cutoff allows at most
485. For the improved bound, the first response itself
loses dependence through 728 since $1059+486>1457$.
The second route is used only before twice 729.

In particular the change at 648 in row 11 can affect
A from 1134, corresponding to 405 in this guard. It
cannot affect B through 1458. The full scans using
the corrected shifts checked the guard from 405.
For the stricter check we also replayed every form
whose first nonzero bracket could reach 330 before
its exclusive endpoint, covering 190160 minus and
75790 plus forms. None failed the guard. The final
scanner checks the stricter interval directly. These
cancellations make the result independent of the
subsequent change at 648. The boundary replay below
also used the corrected value.

### Results and the 32 exceptions

The [histograms](middle.txt) give depth, K if reached
(or zero), first hit offset and count. Offset $-1$
indicates reaching the exclusive bound. Offset $-2$
would indicate an uncertain reading. The first histogram
is for zero initial zeros, the second for all 403
representatives through the fixed point at 402.

| Divisions | Paths | Largest K | Largest hit |
|---:|---:|---:|---:|
| 0 | 581872 | 14348907 | 7971615 |
| 1 | 31552 | 14348907 | 3011499 |

Twice every cutoff lies below the cap. Both histograms
have 32 stops at $K=531441$ and no uncertain readings.
The [restricted replay](short.txt) accounts for all
32 by two prefixes, `211112122112212` and
`211122122112212`, with 16 paths each. Only the
unprefixed representatives need the correction.

Here the first input ties at $729\cdot3^6$ and
$1+jz=0$. To include K, the extra first coefficient
at 2916 in row 15 uses
$$
 A^3+t^{1458}(iA^4-jU^2)+t^{2916}A^5 .
$$
The cube reads through 972. The shifted expression
reads through 1458 but loses the unknown first input
coefficients by $1+jz=0$ and $1059+486>1458$.
The last term adds l. For B at 1458, with incoming
row-13 digits a,b and row-11 normalized inputs P,Q,
use $V=Q-aP^2$. The [auxiliary term](../cost17/README.md#what-iterates)
gives
$$
 B=V^3+b t^{972}V^4+l t^{1458}\pmod {t^{1459}} .
$$
Only row-11 inputs through 486 enter. The second row-15
coefficient at 2916 likewise needs $U_{972}+jz^4$.
Include the tied nonlinear errors at K as well.

The [extended calculation](wide.py) gives
[first and second trits](wide.txt) $(1,0)$ for
binary prefix 1068 and $(0,1)$ for 1132, with
$B_{1458}$ respectively 2 and 1. All 32 resolve at K.
The other 12864 restricted tests already hit at 354294.
This closes all 247209872 minus tests. None required
passing twice a cutoff.

## Independent plus comparison

Use the [preceding plus proof](../cost32/README.md#independent-plus-comparison)
at triple weights. With $r=t^{2324522934}$, $m=r^3$,
$U=Y_*-eX_*^2$, $H=B_*-aA_*^2$, compare
$3w-62762119218$, $9w-251048476872$ and $20920706406+w$
for $w=3\operatorname{ord}H$. The preceding delay
excludes 41841412812. Without cancellation use
$41841412812+41841589959+15496819564=99179822335$.
Only $w=31381059609$ with $\lambda=1$ can cancel.
A positive gap of $Z=H/t^{10460353203}$ below 2324522934
suffices.

* For $f=a$ use $h(A_*)=6973568802+h(X_*)\le12139175326$,
  giving gap at most 1678822123.
* Otherwise orient $U_0=-1,f=1$ with either first
  sign. Now $\operatorname{ord}(H/(mr))=1162261467$.
  At $e=1$ use $3(1721868844-1162261467)<2324522934$.
* At $e=-1$ use the [corrected comparison](../cost20/README.md#recovering-the-gap)
  through 3486784320 with $E_1=(Y_*-X_*^2)/r+\lambda L+\lambda$.
  At $j=-1$ the hit $3h(u)-2324522934\le2841083598$
  differs from 1162261467 and 2324522934. The correction
  has no next term below 3099363912. For $j=1$ we need
  $\operatorname{ord}E_1=1162261467$.
* For $g=-1$ put $J=W/t^{387420489}$. The [same cancellation](../cost23/README.md#zero-constant-of-v)
  gives $Z=J^{27}+J^9\bmod r$, with gap at most
  $9(573956284-387420489)=1678822155$.

For $g=1$ keep the digits through p raw and q normalized.
Set $\sigma=p-Q_0\ne0$, $\ell=P_0$, $\lambda=\sigma\ell$,
$W=\sigma(Q-pP^2)$. Through 392203458 the [nonzero-sign formula](../cost23/README.md#nonzero-constant-of-v)
for $E_1/t^{774840978}$ has support only at $3k$
with coefficient
$$
 \lambda W_{258280326+k}+[3\mid k] (W+P^2)_{258280326+k/3}
 +[k=0]\lambda(q-\sigma p).
$$
The target is first nonzero $k=129140163$. For
$0<k\le130734486$ the second summand vanishes by the
next slot at 344373768. The [filter](filter.cpp) uses
the same six-slot refinement at row 27, appending
five pairs to row 37. Choose p and require nonzero
$\sigma$. Solve for q at k zero and check the remaining
sparse slots below 387420489. Reversing the raw digits
and p flips $\sigma,\ell$ but preserves W, $\lambda$
and q. Both raw readings are retained, giving 138406
paths.

At $k=129140163+d$ read $\bar Q_d+p\ell\bar P_d$ at
midpoint 387420489. Two positive P terms start at
516560652. Use eleven pair matrices and require a
nonzero term at zero before testing positive offsets
with cap 4782969. Only offsets through 295245 are
needed, inside the displayed formula. The [output](plus.txt)
records d in the third field. All 23130185 qualifying
tests resolve. The maximum gap is $9\cdot295245=2657205$,
before the correction at 1162261467.

## Limits and replay

Uniform visibility at greater lengths remains open.
Absolute degrees, precision products and sparse totals
use Python or 64-bit integers. Per-key totals are
bounded by 8192. Local arrays hold 3645 trits and
convolution sums at most $4\cdot3645$. The largest
histogram total is $613424\cdot403$.

Run from here with Python 3, C++17 and POSIX threads
after integrating the corrected reducer. Existing
degree-814 rows may be reused. The [realization
check](realization.md#constructive-replay) is separate.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B ../cost20/algebra.py
python3 -B ../cost29/symmetry.py
python3 -B ../cost31/inverse.py
c++ -O3 -std=c++17 minus.cpp -o "$work/minus"
"$work/minus" 2>"$work/depth" | diff -u descent.txt -
diff -u depth.txt "$work/depth"
python3 -B audit.py | diff -u audit.txt -
python3 -B forms.py > "$work/minusforms"
python3 -B ../scale13/rows.py "$work/rows"
python3 -B scan.py "$work/rows" "$work/minusforms" 403 | diff -u middle.txt -
awk '$3==0 && $4==531441 && /^(211122122112212|211112122112212)/' "$work/minusforms" > "$work/pendingforms"
python3 -B scan.py "$work/rows" "$work/pendingforms" 403 | diff -u short.txt -
python3 -B wide.py "$work/rows" "$work/pendingforms" 403 | diff -u wide.txt -
c++ -O3 -std=c++17 filter.cpp -o "$work/filter"
"$work/filter" > "$work/jobs"
python3 -B forms.py "$work/jobs" > "$work/plus"
python3 -B scan.py "$work/rows" "$work/plus" 403 | diff -u plus.txt -
~~~

The optional [ghost comparison](ghost.py) takes the
rows, pending forms, 1 and a four-line trit file in order
X,Y for 1068 then X,Y for 1132. The independent raw
control agreed through 2916 in X and 3416 in Y.

See the [independent ghost replay](../ghost33/README.md) to generate the trit file.
