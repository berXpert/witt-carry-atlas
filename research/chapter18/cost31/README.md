# Level twenty-four · Eighteenth sharp endpoint

Base `9bbacc3f80a0f0da3b9930f557f477ace2288886` · [Forecast](prediction.md) · [Census](descent.txt) · [Audit](audit.txt) · [Midpoints](middle.txt) · [Plus](plus.txt) · [Controls](controls.txt)

For arbitrary initial zeros followed by 49 units attaining
orders $(564859072962,1129718145924)$, let s be the second
leading sign and d the last digit. Then
$$
 d=s\quad\Longleftrightarrow\quad
 [sB_{49}-A_{49}^2]\ne0\text{ in }H^1(C_{1457475879623}).
$$
The sharp inclusive endpoint given s and the
[filtered discrepancy class](../synthetic/README.md) is
**1457475879622**. For each initial zero count exactly
eight matching words reach it. Start with `2111e21`,
append seventeen alternating pairs starting 22 then 11,
then `121`, any unit j and four copies of any unit k.
Here e is either unit. Change only the final digit to
$-k$ for each opposite control. At $r=17$ the
[delay theorem](../delay15/README.md) gives trigger k in
both words, a first noncube term at the endpoint for the
match and none through it for the control.

The scalar recurrence works in both directions, explaining
the exact matching count and all 14272 immediate returns.
The eight previous plus exceptions fail the new sparse
test, contrary to the forecast. All new midpoint tests
close by the fourth admissible correction.

This is a research argument with finite checks. It excludes
interior zeros. Simultaneous invertible substitution over
the ternary field preserves visibility by the chain rule.
The computations use the original parameter.

## Inherited precision

Shift the [seventeenth ledger](../cost30/README.md#inherited-precision)
up one pair. Strip baseline powers, write
$h(F)=\operatorname{ord}\partial F$ for $\partial=t\,d/dt$
and use signs for digits. The digit h beside i is distinct
from the function h.

| Units | Pair | Responses | Baseline degrees |
|---:|---|---|---|
| 31 | | A,B | 28697814,57395628 |
| 33 | i,h | P,Q | 86093442,172186884 |
| 35 | p,q | u,v | 258280326,516560652 |
| 37 | g,j | $X_*,Y_*$ | 774840978,1549681956 |
| 39 | e,f | $A_*,B_*$ | 2324522934,4649045868 |

Use the preceding ledger's names for later rows.
The [last two maps](../compose/README.md) require
$1457475879623-941431788270=516044091353<17\cdot31381059609-1$.
Opposite digits vanish. For matches the shifts total
1129718145924 with baseline 251048476872, leaving 76709256826.
The ordinary first product ends by
$485825293210-313810596090-125524238436=46490458684$,
before the other derivative at 52301766014 or later.
The remaining comparisons use triple weights. Earlier
endpoint bounds grow by at most three and lower bounds of
the form $k3^n-1$ by at least three.

* At $\rho=0$ compare $20920706406+h(D_{43})+3l$
  with the other lower bound
  $\min(41841412812+3l+h(D_{43}),83682825624)$.
  Here $D_{43}$ is the first row-43 response and l
  the row-44 delay. Since $h(D_{43})\le15496819564$
  only $l\ge13430576952$ needs testing. For $k=-1$
  use $6973568802+5165606524$. For $k=1$ use
  $3(1721868844-1162261467)<2324522934$,
  $4649045868+1721868844<6457008150$ and
  $9(573956284-387420489)<2324522934$.
  The [reverse rule](../delay15/README.md#when-does-the-delay-propagate)
  sends alternating offsets below 4476858984 below
  13430576952. The two preceding offsets 4649045869
  give absolute degree $24\cdot2324522934+1=55788550417$,
  so $l=h(D_{43})=13947137605$ and
  $20920706406+4\cdot13947137605=76709256826$.
* Otherwise orient $\rho=1$. For $q=-1$ use
  $41841412812+h(D_{43})$. At $q=1$ the first
  division leaves 34867844014. At $i=-1$ compare
  $9w-20920706406+6973568802+h(x)$ with
  $13947137604+3w+h(x)$ for $w\le4649045869$
  excluding 4649045868. The earlier hit is by
  33059881741. Use $41841412812+33059881741<14348907\cdot5227$.
  The mixed derivative starts at least at
  $27894275208+2324522934+3486784400$.
* At $i=1$ the same tests end at $h(D_{43})$
  or $13947137604+h(x)$. Only $k=-1$ remains after
  the next division, with budget 20920706410.

## Stopping at the first delayed pair

Apply the [preceding minus comparison](../cost30/README.md#stopping-at-the-first-delayed-pair).
For $a=-1$ compare $27w-30218798142$, $3w-2324522934$
and $774840978+w$. The first two add at 1162261467
and 1549681956 is excluded. At $a=f=1$ use
$1549681956+h(X_*)$. For $a=1,f=-1$ the divisions
cost 61987278240 and the comparison is valid through
1225680093.

For $e=1$ the least first slot of $L=v-gu^2$ is slot four,
$129140163(1-3^{-4})=127545840$. Hence
$w=\operatorname{ord}Y_*\ge382637520$.
The [81st-power comparison](../cost20/algebra.py)
through 906638346 uses $81w-30993639120$,
$27w-10072932714$ and $3w-774840978$ against $258280326+w$.
At 387420489 the first three agree, with leading sum
divided by the leading trit equal to $\lambda=u_0$.
The tie at 516560652 is excluded.

At $e=-1$ orient $L_0=1$. At $j=-1$ use
$516560652+h(u)$. For $j=1$ after the scalar tests
and a further division of cost 516560652, use
$C\partial u+E\partial v$ with error starting at 516560652.
Only $D_0=-1$ remains, with $C_0=0,E_0=1$.
Set $b=86093442$, $M=3b/2=129140163$, $W=Q-pP^2$.
At offsets $M(1-3^{-i})$ use
$C_i=g\lambda(-D_i-v_i-(g-1)\lambda u_i)$.

### A stopping rule independent of length

Suppose a local pair has input baseline B, responses
$P,Q$, digits p,q and $w=(Q-pP^2)_0$. Assume the
[sparse multiplier hypotheses](../cost24/README.md#when-to-move-back-one-pair)
and $h(P)<\min(B,h(Q))$ at each input used.
Write $c=C_1$ and $\epsilon=E_0$. On the d-th comparison
starting at d zero we have $\epsilon=(-1)^d$.

* If $w=0$, stop dividing. In local notation
  $h(u)=B+h(P)$ and $h(v)\ge3B+h(P)$. Any nonzero C
  coefficient below $2B$ suffices. Use the sparse slots
  first, then the midpoint if needed.
* If $w\ne0$, cancellation requires
  $c(1+qw)+q\epsilon w=0$. Thus $qw=-1$ always
  resolves, and $qw=1$ continues exactly for $c=\epsilon$.
  In this case divide by $t^{2B}$ and replace B by $B/3$.
  The new second constant is $qw(c+\epsilon)=-\epsilon$,
  proving the invariant from $E_0=1$. A nonzero first
  multiplier constant resolves by the derivative inequalities.

This works through any number of divisions for which
the hypotheses and available slots persist. Indeed an
earlier division at baseline n introduces derivative
error at least $\min(n+h(P_n),2n)$ after division.
Subsequent costs down to B sum to $n-3B$. The error
is still at least $\min(3B+h(P_n),3B+n)$, above a
delayed hit strictly below $3B+h(P)$. Here
$h(P_n)>h(P)$ follows at each step from the pair
derivative formulas, whose first derivative has order
at least $B+h(P)$. No uniform bound on the first
surviving midpoint coefficient follows from this rule.

Here $D_i$ reads through slot $i+5$, so the driver
retains eleven slots out of seventeen input slots.
The first derivative upper bounds for these stages are
63772924, 21257644, 7085884, 2361964, 787324, 262444,
87484, 29164, 9724, 3244, 1084, all below their
baselines and respective second derivative lower bounds
71744534, 23914844, 7971614, 2657204, 885734, 295244,
98414, 32804, 10934, 3644, 1214. Restoring divisions
gives a bound below $3b+63772924<516560652$ and
$61987278240+2\cdot516560652<76709256826$.

### Inverting the gate recurrence

For fixed first sign and g with six available slots, use
the [five affine residuals](../cost30/README.md#recurrence-at-a-delayed-pair)
through $D_0=-1$. Append $(g,1)$ in the old orientation,
reverse orientation and set $g'=1$. The [rank test](inverse.py)
evaluates the old and new affine forms at zero and the
twelve coordinate vectors. For all four choices of signs,
the old five rows, the new five rows and the union with
$c'+gc-[g=1]$ all have rank five. Affine evaluation on
these thirteen points is injective, so the two row spaces
agree. The old gate vanishes exactly when the new gate
does, and on these inputs $c'=[g=1]-gc$.

This gives a bijection from all previous gate survivors
to the new matching branch. Indeed a matching output
has $g'=1$ and its last normalized pair is $(p,-1)$.
Reverse orientation and remove the pair, recovering
$g=-p$ and the extension $(g,1)$. The new normalized
second constant before removal is $-1$, so reversing
leaves 1, exactly the old $L_0$ required after applying g.
Thus the inverse meets the hypotheses of the rank test.

A prior unresolved delayed case has $g=-1,c=0$.
A prior unresolved matching case has $g=1,c=1$.
Both yield $c'=0$ and return at the first comparison.
The [audit](audit.py) checks each extension of the
[preceding list](../cost30/descent.txt), including 14064
delayed and 208 matching cases.

### Census

The [driver](minus.cpp) and [gate](descent.inc) cover
$2^{37}$ extensions using the [previous sparse table](../cost30/README.md#census)
at row 31 and two further pairs. The $3^{11}$ keys retain
the second constant and both first five positive slot lists.
This is closed under pair recursion. The first three slots
determine the delayed test and five determine $D_0$.
The [symmetry check](../cost29/symmetry.py) covers both raw
signs in the delayed gate. Otherwise reversal of all raw
digits reverses the orienting sign too. Thus the driver
fixes first digit 1 and doubles counts. Both words are
tested separately at the midpoint.

The [output](descent.txt) lists one raw sign per remaining
pair, orientation, g and divisions. The delay line counts
slots 0 through 5, silence through 5 and an unused counter.
The counts lines cover delayed, opposite, matching and
exhaustion. Index zero records pending midpoint tests.
Positive indices count steps, using divisions plus first
nonzero slot for a delayed hit. No path exhausted the
available divisions.

| Branch | First step | Later sparse hits | Midpoint |
|---|---:|---:|---:|
| Opposite | 43802242 | 0 | 0 |
| Matching | 23042158 | 11122292 | 880 |
| Delayed | 45398904 | 22907256 | 47920 |

The 34165330 matching cases equal the old gate total,
as predicted by the bijection.

## Midpoint precision

Apply the [linear multiplier equations](../cost28/README.md#the-remaining-3592-paths)
at midpoint $M/3^d$ after d divisions. The exclusive
offset cap is one third of the local midpoint, namely
$3^{16-d}$. At the initial comparison
$2516M/243>9M+M/3$ and $1058M/243>3M+M/3$.
Each division uses the preceding midpoint series with
the same relative offset from its start, since dividing
C by $t^B$ shifts the midpoint from $3B/2$ to $B/2$.
The new interval ends before $2B/3$, where two positive
input slots can first meet. The outer first response
multiplies a zero constant on continuation. Neither E
nor the cubed intermediate contributes a positive term
below B. These facts justify repeated linear transfer
through all three divisions.

For each local pair a,b with input baseline n and signs
$\ell,z$ of the first input and second output (allowing
$z=0$), use the [correction table](../cost30/README.md#corrections-through-twice-the-first-cutoff).
The first and second error orders m start at $n/6,n/2$.
After the terms at $m,5m/3,17m/9,53m/27$, the next
possible terms are at $161m/81$, with coefficients
$$
 b(t_1t_5+za u_1 u_5),\qquad a u_1 u_5+bz t_4
$$
where $u_j,t_j$ are slots of the first response and
second minus a times the first square. One square
factor must use slot one since $8n/9>5n/6$. Pairing
it with slot five gives $n/3+(1-3^{-5})n/2$ before
the midpoint shift and slot four enters the shifted
fourth power in the second response. The same argument
supplies every integral correction strictly below $2m$.

The [forms](forms.py) collect linear dilation routes on
each error and weight it by its first surviving route.
For cutoff K we sum all tied corrections through strictly
below $2K$. Untied nonlinear routes start at least at
$3K$ since their bounds are powers of three. The code
retains $j\le13$ in $(2-3^{-j})K$, sufficient since
$K\le3^{13}$. A tied first input tail stops before K.
The [coupled input test](../cost30/README.md#coupled-input-tails)
checks the undetermined row-13 terms at slots 1139
through 1214 by their joint coefficient whenever read.
The [scanner](middle.inc) uses every possible linear
index and every surviving correction position. It skips
only indices outside the common dilation lattice, reducing
its stride when needed to include an error term.

The [results](middle.txt) list divisions, K if reached
(or zero), hit offset and count. Offset $-1$ would mean
failure. The first histogram covers zero initial zeros,
then all 403 degree-814 representatives through the
fixed point at 402. The [scanner](scan.py) sorts by
row-15 prefix before sharing coefficient arrays.

| Divisions | Paths | Largest K | Largest hit |
|---:|---:|---:|---:|
| 0 | 47920 | 1594323 | 885735 |
| 1 | 624 | 177147 | 37179 |
| 3 | 256 | 3690 | 18 |

Twice every cutoff lies below its cap. All 19666400
tests close. At $K=177147$ there are 51584 hits at
$53K/27=347733$. None needs the next correction.
The 32 hits at 196830 between K and $5K/3$ illustrate
why the intervening linear terms still matter.

## Independent plus comparison

Use the [preceding plus proof](../cost30/README.md#independent-plus-comparison)
at triple weights. With $r=t^{258280326}$, $m=r^3$,
$U=Y_*-eX_*^2$, $H=B_*-aA_*^2$, compare
$3w-6973568802$, $9w-27894275208$ and $2324522934+w$
for $w=3\operatorname{ord}H$. The preceding delay
excludes 4649045868. Without cancellation use
$4649045868+4649065551+1721868844=11019980263$.
Only $w=3486784401$ with $\lambda=1$ can cancel.
A positive gap of $Z=H/t^{1162261467}$ below 258280326
suffices.

* For $f=a$ use $h(A_*)=774840978+h(X_*)\le1348797262$,
  giving gap at most 186535795.
* Otherwise orient $U_0=-1,f=1$ with either first
  sign. Now $\operatorname{ord}(H/(mr))=129140163$.
  At $e=1$ use $3(191318764-129140163)<258280326$.
* At $e=-1$ use the [corrected comparison](../cost20/README.md#recovering-the-gap)
  through 387420480 with $E_1=(Y_*-X_*^2)/r+\lambda L+\lambda$.
  At $j=-1$ the hit $3h(u)-258280326\le315675966$
  differs from 129140163 and 258280326. The correction
  has no next term below 344373768. For $j=1$ we need
  $\operatorname{ord}E_1=129140163$.
* For $g=-1$ put $J=W/t^{43046721}$. The [same cancellation](../cost23/README.md#zero-constant-of-v)
  gives $Z=J^{27}+J^9\bmod r$, with gap at most
  $9(63772924-43046721)=186535827$.

For $g=1$ keep the digits through p raw and q normalized.
Set $\sigma=p-Q_0\ne0$, $\ell=P_0$, $\lambda=\sigma\ell$,
$W=\sigma(Q-pP^2)$. Through 43578162 the [nonzero-sign formula](../cost23/README.md#nonzero-constant-of-v)
for $E_1/t^{86093442}$ has support only at $3k$
with coefficient
$$
 \lambda W_{28697814+k}+[3\mid k] (W+P^2)_{28697814+k/3}
 +[k=0]\lambda(q-\sigma p).
$$
The target is first nonzero $k=14348907$. For
$0<k\le14526054$ the second summand vanishes by the
next slot at 38263752. The [filter](filter.cpp) uses the
same five-slot table after 29 units then appends two
pairs to reach row 33. Choose p, require $\sigma\ne0$,
solve for q at k zero and check the positive slots after
slot one below 43046721. Reversing the raw digits and p
reverses $\sigma,\ell$ but preserves W, $\lambda$ and q.
Both raw readings are retained. This leaves 49160 paths.

At $k=14348907+d$ use $\bar Q_d+p\ell\bar P_d$ at
midpoint 43046721, since two positive P terms start
at 57395628. The same scanner uses nine pair matrices,
requiring a nonzero term at zero before testing positive
offsets with cap 531441. Only offsets through 59049 are
needed, within the displayed formula. The [output](plus.txt)
lists d directly as the third field. All 8719711 qualifying
tests resolve. At K equal to 2187, 806 use the first
correction. The maximum gap is $9\cdot59049=531441$,
before the correction at 129140163.

The [control test](controls.py) extends each of the
[eight unprefixed exceptions](../cost30/expected.txt)
through every pair and both p. For each word two
extensions have zero sign, four force q zero and
two have a nonzero fifth slot after the earlier slots
pass. Thus none survives even before the midpoint
or choice of leading-zero representative.

## Limits and replay

The stopping rule assumes the derivative and support
bounds at every input used. Coverage of new survivors
at longer lengths remains open. Absolute degrees,
precision products and sparse totals use Python or
64-bit integers. Local arrays hold 3645 trits with
convolution sums bounded by $4\cdot3645$ and histogram
counts bounded by $49160\cdot403$.

Run here with Python 3, C++17 and POSIX threads.
Existing degree-814 rows can be reused.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B ../cost20/algebra.py
python3 -B ../cost29/symmetry.py
python3 -B inverse.py
c++ -O3 -std=c++17 minus.cpp -o "$work/minus"
"$work/minus" | diff -u descent.txt -
python3 -B audit.py | diff -u audit.txt -
python3 -B forms.py > "$work/minusforms"
python3 -B ../scale13/rows.py "$work/rows"
python3 -B scan.py "$work/rows" "$work/minusforms" 403 | diff -u middle.txt -
c++ -O3 -std=c++17 filter.cpp -o "$work/filter"
"$work/filter" > "$work/jobs"
python3 -B controls.py "$work/jobs" | diff -u controls.txt -
python3 -B forms.py "$work/jobs" > "$work/plus"
python3 -B scan.py "$work/rows" "$work/plus" 403 | diff -u plus.txt -
~~~
