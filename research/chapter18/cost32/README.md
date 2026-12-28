# Level twenty-five · Nineteenth sharp endpoint

Base `c2027239c567e188e245f9e985e1a7eea5f11015` · [Forecast](prediction.md) · [Census](descent.txt) · [Depth](depth.txt) · [Audit](audit.txt) · [Midpoints](middle.txt) · [Late correction](late.txt) · [Plus](plus.txt)

For arbitrary initial zeros followed by 51 units attaining
orders $(1694577218886,3389154437772)$ let s be the second
leading sign and d the last digit. Then
$$
 d=s\quad\Longleftrightarrow\quad
 [sB_{51}-A_{51}^2]\ne0\text{ in }H^1(C_{4372427638859}).
$$
The sharp inclusive endpoint given s and the
[filtered discrepancy class](../synthetic/README.md)
is **4372427638858**. For each initial zero count exactly
eight matching words reach it. Start with `2111e21`,
append eighteen alternating pairs starting 22 then 11,
then `212`, any unit j and four copies of any unit k.
Here e is either unit. Change just the final digit to
$-k$ for each opposite control. The [delay theorem](../delay15/README.md)
at $r=18$ gives trigger k in both words, a first noncube
term at the endpoint for the match and none through that
degree for the control.

The recurrence predicts the matching count exactly.
Repeated division forces alternating equal pairs, apart
from a possible change at the innermost pair. Formal
sparse inputs can sustain arbitrarily many divisions.
This distinguishes a bound based on the actual digits
from a uniform length bound.

This is a research proof with finite checks, excluding
interior zeros. Simultaneous invertible substitution over
the ternary field preserves visibility by the chain rule.
The calculations use the original parameter.

## Inherited precision

Shift the [eighteenth ledger](../cost31/README.md#inherited-precision)
up one pair. Strip baseline powers, write
$h(F)=\operatorname{ord}\partial F$ for $\partial=t\,d/dt$
and use signs for digits. The digit h beside i is distinct
from the function h.

| Units | Pair | Responses | Baseline degrees |
|---:|---|---|---|
| 33 | | A,B | 86093442,172186884 |
| 35 | i,h | P,Q | 258280326,516560652 |
| 37 | p,q | u,v | 774840978,1549681956 |
| 39 | g,j | $X_*,Y_*$ | 2324522934,4649045868 |
| 41 | e,f | $A_*,B_*$ | 6973568802,13947137604 |

Use the preceding ledger's names for later rows.
The [last two maps](../compose/README.md) require
$4372427638859-2824295364810=1548132274049<17\cdot94143178827-1$.
Opposite digits vanish. For matches the shifts total
3389154437772 with baseline 753145430616, leaving 230127770470.
The ordinary first product ends by
$1457475879622-941431788270-376572715308=139471376044$,
before the other derivative at 156905298044 or later.
The remaining comparisons use triple weights. Earlier
endpoint bounds grow by at most three and lower bounds of
the form $k3^n-1$ by at least three.

* At $\rho=0$ compare $62762119218+h(D_{45})+3l$
  with the other lower bound
  $\min(125524238436+3l+h(D_{45}),251048476872)$.
  Here $D_{45}$ is the first row-45 response and l
  the row-46 delay. Since $h(D_{45})\le46490458684$
  only $l\ge40291730856$ needs testing. For $k=-1$
  use $20920706406+15496819564$. For $k=1$ use
  $3(5165606524-3486784401)<6973568802$,
  $13947137604+5165606524<19371024450$ and
  $9(1721868844-1162261467)<6973568802$.
  The [reverse rule](../delay15/README.md#when-does-the-delay-propagate)
  sends alternating offsets below 13430576952 below
  40291730856. The two preceding offsets 13947137605
  give absolute degree $24\cdot6973568802+1=167365651249$,
  so $l=h(D_{45})=41841412813$ and
  $62762119218+4\cdot41841412813=230127770470$.
* Otherwise orient $\rho=1$. For $q=-1$ use
  $125524238436+h(D_{45})$. At $q=1$ the first
  division leaves 104603532034. At $i=-1$ compare
  $9w-62762119218+20920706406+h(x)$ with
  $41841412812+3w+h(x)$ for $w\le13947137605$
  excluding 13947137604. The earlier hit is by
  99179645197. Use $125524238436+99179645197<43046721\cdot5227$.
  The mixed derivative starts at least at
  $83682825624+6973568802+10460353202$.
* At $i=1$ the same tests end at $h(D_{45})$
  or $41841412812+h(x)$. Only $k=-1$ remains after
  the next division, with budget 62762119222.

## Stopping at the first delayed pair

Apply the [preceding minus comparison](../cost31/README.md#stopping-at-the-first-delayed-pair).
For $a=-1$ compare $27w-90656394426$, $3w-6973568802$
and $2324522934+w$. The first two add at 3486784401
and 4649045868 is excluded. At $a=f=1$ use
$4649045868+h(X_*)$. For $a=1,f=-1$ the divisions
cost 185961834720 and the comparison is valid through
3677040279.

For $e=1$ the least first slot of $L=v-gu^2$ is slot four,
$387420489(1-3^{-4})=382637520$. Hence
$w=\operatorname{ord}Y_*\ge1147912560$.
The [81st-power comparison](../cost20/algebra.py)
through 2719915038 uses $81w-92980917360$,
$27w-30218798142$ and $3w-2324522934$ against $774840978+w$.
At 1162261467 the first three agree, with leading sum
divided by the leading trit equal to $\lambda=u_0$.
The tie at 1549681956 is excluded.

At $e=-1$ orient $L_0=1$. At $j=-1$ use
$1549681956+h(u)$. For $j=1$ after the scalar tests
and a further division of cost 1549681956, use
$C\partial u+E\partial v$ with error starting at 1549681956.
Only $D_0=-1$ remains, with $C_0=0,E_0=1$.
Set $b=258280326$, $M=3b/2=387420489$, $W=Q-pP^2$.
At offsets $M(1-3^{-i})$ use
$C_i=g\lambda(-D_i-v_i-(g-1)\lambda u_i)$.

### Repeated division as an explicit test

Use the [local comparison](../cost31/README.md#a-stopping-rule-independent-of-length)
with input baseline B and local pair $p_j,q_j$ at depth j,
numbering backwards from zero. Denote the input responses
by $P_j,Q_j$, the constant of $Q_j-p_jP_j^2$ by $w_j$,
and put $\epsilon_j=(-1)^j$. The first input sign
$\lambda$ stays fixed. Use $R_{j,i}=\epsilon_j C^{(j)}_i$
for the i-th positive sparse slot of the first multiplier
after j divisions. At the initial comparison $R_{0,i}=C_i$.

* A zero $w_j$ ends division. In local notation
  $h(u)=B+h(P_j)$ and $h(v)\ge3B+h(P_j)$, so any
  nonzero first multiplier term below $2B$ suffices.
* Otherwise division requires both $q_j=w_j$ and
  $R_{j,1}=1$. If either fails, the first derivative
  wins. At each division the second multiplier constant
  changes from $\epsilon_j$ to $-\epsilon_j$.

Initially $w_0=g+1$. On a dividing branch $g=1$, hence
$w_0=-1$. Since $w_{j+1}=w_j+p_j$, every dividing
pair has $q_j=-\epsilon_j$. It must have
$p_j=-\epsilon_j$ to allow another division. Choosing
$p_j=\epsilon_j$ forces delay at the next comparison.
Thus the suffix read backwards gives a stopping bound
using just digits and orientation. For r consecutive
divisions the first $r-1$ pairs are prescribed and
the r-th has only two possibilities.

There is also a closed coefficient test. Write
$$
 a_j=p_j\lambda,\qquad
 U_{j,i}=\lambda P_{j,i}-q_j(Q_{j,i}+p_j\lambda P_{j,i}).
$$
At a dividing pair the [slot recurrence](../cost24/README.md#when-to-move-back-one-pair)
reduces to $R_{j+1,i}=a_j(R_{j,i+1}+U_{j,i})$ since
$1+q_jw_j=-1$ in the ternary field. Iterating gives
$$
 R_{d,i}=\left(\prod_{h=0}^{d-1}a_h\right) C_{i+d}
  +\sum_{j=0}^{d-1}\left(\prod_{h=j}^{d-1}a_h\right)
    U_{j,i+d-1-j}.
$$
In particular the tests with $i=1$ and $0\le d<r$
together with the required digits decide r divisions
as long as the necessary slots and derivative bounds
are available.

Here $D_i$ uses through slot $i+5$, so the driver retains
twelve slots from eighteen. The first derivative upper
bounds for these stages are 191318764, 63772924, 21257644,
7085884, 2361964, 787324, 262444, 87484, 29164, 9724,
3244, 1084, all below the local baselines and respective
second derivative lower bounds 215233604, 71744534,
23914844, 7971614, 2657204, 885734, 295244, 98414,
32804, 10934, 3644, 1214. Earlier division at baseline n
introduces derivative error of order at least
$\min(n+h(P_n),2n)$ after division, writing $P_n$
here for its input. Costs to descend further to B total
$n-3B$, leaving error above a delayed hit strictly below
$3B+h(P_j)$, since $h(P_n)>h(P_j)$ by successive pair
derivatives. Restoring divisions gives a bound below
$3b+191318764<1549681956$ and
$185961834720+2\cdot1549681956<230127770470$.

### Why sparse equations alone allow arbitrarily long delays

Fix r and m nonnegative. Begin with an **arbitrary formal
sparse input** of first sign $\lambda=\pm1$, second constant
zero and $g=-1$. Extend r times by the [matching gate](../cost31/README.md#inverting-the-gate-recurrence),
appending $(g,1)$ and reversing orientation, then using
$g=1$ for further extensions. This produces the required
digit suffix and leaves a zero second constant after
undoing the r extensions. We can force all r divisions,
then m zero sparse slots at the delayed pair, and then
a nonzero slot.

Indeed fix the positive first slots arbitrarily and vary
the positive second slots $B_i$ at the starting row.
A sparse step preserves the coefficient of $B_i$ in
second slot i up to orientation. The first slot of index i
only uses second slots below i. In the [gate](descent.inc)
$z_i$ reads second slot $i+1$ with coefficient one at
the terminal row, while all other terms there read lower
second slots. Consequently the five residuals through
$D_0+1$ have successive nonzero pivots in $B_1$ through
$B_5$. For $i\ge1$, $D_i$ has highest second slot
$i+5$ with coefficient $\lambda$ at the terminal row.
Hence $C_i$ has coefficient $-g$ on that slot. All
intermediate U terms in the closed formula use lower
indices. The r conditions $R_{j,1}=1$ therefore have
successive nonzero pivots in $B_6$ through $B_{5+r}$.
The next $m+1$ equations prescribing $R_{r,i}$ continue
the same triangular system. This proves solvability
for every r and m.

The [check](triangular.py) constructs [examples](triangular.txt)
for both signs, $m=12$ and $r=0,1,3,12,24$, prescribing
one in the final slot. These formal inputs need not be
realizable by words. A uniform bound on repeated divisions
for words would need more than these sparse equations.

### Census

The [driver](minus.cpp) covers $2^{39}$ extensions. At row
29 use $3^{11}$ keys retaining the second constant and
five positive slots of both arrays. This table is closed
under the [pair recursion](../support/check.py). Tabulate
all four-pair suffixes and both raw g choices. Three slots
suffice for the delayed gate and five for $D_0$. Expand
the full arrays on survival. The [sign check](../cost29/symmetry.py)
covers the delayed gate. Otherwise reversing every raw digit
reverses the orienting sign too. Fix the first digit to 1
and double counts. Test both raw words at the midpoint.

The [output](descent.txt) lists a representative per pair,
orientation, g and number of divisions. The delay line
counts slots 0 through 5, silence through 5 and an unused
counter. Counts lines cover delayed, opposite, matching
and exhaustion. Index zero records pending midpoint tests.
Positive indices count steps, using divisions plus first
nonzero slot for delayed stops. No path exhausted the
available divisions.

| Branch | First step | Later sparse hits | Midpoint |
|---|---:|---:|---:|
| Opposite | 176832294 | 0 | 0 |
| Matching | 98603788 | 47712984 | 4880 |
| Delayed | 195242376 | 96715440 | 176160 |

The 146321652 matching cases equal the previous gate total
by the bijection. The [audit](audit.py) extends every
[old residual](../cost31/descent.txt) by the oriented pair
$(g,1)$ and reverses orientation. All 47920 delayed cases,
624 after one division and 256 after three divisions
return at the first comparison as predicted.

The [separate division counts](depth.txt) use indices
0 through 12, with the unit-multiplier stops first and
the delayed stops second. The maximum is six, attained
by 32 delayed stops. In particular 12 steps in the sparse
histogram need not mean 12 divisions.

## Midpoint precision

Use the [linear transfer](../cost31/README.md#midpoint-precision)
at the local midpoint $M/3^d$ with exclusive cap one third
of that midpoint, $3^{17-d}$. This lies in the initial
window since $2516M/243>9M+M/3$ and
$1058M/243>3M+M/3$. At each division the previous
multiplier midpoint shifts to the next with the same
relative offset. The new window ends before the sum
of two positive input slots. The only d used here are
zero and one.

The [forms](forms.py) collect linear dilation routes on
each error and use its first nonzero route to transport
the [correction table](../cost30/README.md#corrections-through-twice-the-first-cutoff).
For a common minimum K and strictly below $2K$, sum
the tied contributions at K and $(2-3^{-j})K$ for
every integral position. Keeping $j\le16$ suffices
since $K\le4782969$. Untied nonlinear routes start
at least at $3K$ as their bounds are powers of three.
If the first row-15 input tail ties, stop strictly before
K. Otherwise the [coupled input test](../cost30/README.md#coupled-input-tails)
checks the joint coefficient of unknown row-13 entries
1139 through 1214 whenever they could contribute. The
[scanner](middle.inc) takes every possible linear position
including between corrections, reducing the stride to
include every nonzero correction.

### What would enter at twice the cutoff?

In the [forecast](prediction.md) notation for local
digits a,b, baseline n and second output constant z, take
$u_*,t_*$ at the input midpoint of the first response and
of the second minus a times the first square, respectively.
At twice each local error order m the cross terms give
$$
 b(t_1t_*+za u_1u_*),\qquad a u_1u_*+bz t_*.
$$
Indeed the square pairs slot one with the midpoint,
with the second square contribution cubed. The shifted
fourth power in the second error remains linear in its
positive part at the needed offset. Until $7m/3$
the earliest other square combination, two second slots,
is excluded by $4n/9+4n/9=8n/9$. Thus extending to
this open interval requires the actual intermediate
midpoint arrays entering these products.

For an untied first input and a power-of-three K the
row-15 input tails can also matter. The first unknown
beyond the previously checked range is the row-13 first
response at 1215. It enters via first midpoint offset
486 or second offset 1458. Strictly below $7K/3$ the
index can reach 1295, since the corresponding first
offset is below $7\cdot243/3=567$. No positive slot
multiplies this unknown since $1139+486>1295$. The
second shifted fourth power needs only through 971.
This identifies the additional coefficients that would
need cancellation or fresh input. No extension into
this interval is used.

### Results

The [histograms](middle.txt) list divisions, K if reached
(or zero), hit offset and count. A hit of $-1$ would mean
failure. The first histogram covers zero initial zeros,
the second all 403 degree-814 representatives through
the fixed point at 402. The [scanner](scan.py) shares
arrays for a common row-15 prefix.

| Divisions | Paths | Largest K | Largest hit |
|---:|---:|---:|---:|
| 0 | 176160 | 4782969 | 2657205 |
| 1 | 4880 | 298890 | 111537 |

Twice every cutoff lies below the corresponding cap.
All 72959120 tests close. At $K=531441$, 25792 hits
reach $485K/243=1060695$, the sixth possible correction
counting the term at K. In the [separate replay](late.py)
the [columns](late.txt) give correction, linear contribution,
total and count. In each of the 64 unprefixed cases
the linear contribution vanishes there. The sixth
correction alone gives the hit. No tied case reaches
twice its cutoff.

## Independent plus comparison

Use the [preceding plus proof](../cost31/README.md#independent-plus-comparison)
at triple weights. With $r=t^{774840978}$, $m=r^3$,
$U=Y_*-eX_*^2$, $H=B_*-aA_*^2$, compare
$3w-20920706406$, $9w-83682825624$ and $6973568802+w$
for $w=3\operatorname{ord}H$. The preceding delay
excludes 13947137604. Without cancellation use
$13947137604+13947196653+5165606524=33059940781$.
Only $w=10460353203$ with $\lambda=1$ can cancel.
A positive gap of $Z=H/t^{3486784401}$ below 774840978
suffices.

* For $f=a$ use $h(A_*)=2324522934+h(X_*)\le4046391778$,
  giving gap at most 559607377.
* Otherwise orient $U_0=-1,f=1$ with either first
  sign. Now $\operatorname{ord}(H/(mr))=387420489$.
  At $e=1$ use $3(573956284-387420489)<774840978$.
* At $e=-1$ use the [corrected comparison](../cost20/README.md#recovering-the-gap)
  through 1162261440 with $E_1=(Y_*-X_*^2)/r+\lambda L+\lambda$.
  At $j=-1$ the hit $3h(u)-774840978\le947027874$
  differs from 387420489 and 774840978. The correction
  has no next term below 1033121304. For $j=1$ we need
  $\operatorname{ord}E_1=387420489$.
* For $g=-1$ put $J=W/t^{129140163}$. The [same cancellation](../cost23/README.md#zero-constant-of-v)
  gives $Z=J^{27}+J^9\bmod r$, with gap at most
  $9(191318764-129140163)=559607409$.

For $g=1$ keep the digits through p raw and q normalized.
Set $\sigma=p-Q_0\ne0$, $\ell=P_0$, $\lambda=\sigma\ell$,
$W=\sigma(Q-pP^2)$. Through 130734486 the [nonzero-sign formula](../cost23/README.md#nonzero-constant-of-v)
for $E_1/t^{258280326}$ has support only at $3k$
with coefficient
$$
 \lambda W_{86093442+k}+[3\mid k] (W+P^2)_{86093442+k/3}
 +[k=0]\lambda(q-\sigma p).
$$
The target is first nonzero $k=43046721$. For
$0<k\le43578162$ the second summand vanishes by the
next slot at 114791256. The [filter](filter.cpp) uses the
same five-slot table at row 27 and appends four pairs
to row 35. Choose p, require $\sigma\ne0$ and solve
for q at k zero. Check all remaining sparse slots below
129140163. Reversing the raw digits and p reverses
$\sigma,\ell$ but preserves W, $\lambda$ and q.
Retain both raw orientations, giving 82278 paths.

At $k=43046721+d$ use $\bar Q_d+p\ell\bar P_d$ at
midpoint 129140163. Two positive terms of P start
at 172186884. The scanner uses ten pair matrices,
requiring a nonzero term at zero before testing positive
offsets with cap 1594323. All actual hits lie within
177147, inside the displayed formula. The [output](plus.txt)
records d directly as its third field. All 13190190
qualifying tests resolve. At K equal to 6561, 2023
need the first correction. The largest gap is
$9\cdot177147=1594323$, before the correction at
387420489.

## Scope and replay

The proof uses the specified derivative and support
bounds. The uniform behavior of genuine words at
larger lengths remains open. Absolute degrees,
precision products and sparse totals use Python or
64-bit integers. Local arrays hold 3645 trits with
convolution sums bounded by $4\cdot3645$. Local histogram
counts are bounded by $181040\cdot403$. Per-key
delay counts are at most 2048.

Run here with Python 3, C++17 and POSIX threads.
Existing degree-814 rows can be reused.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B ../cost20/algebra.py
python3 -B ../cost29/symmetry.py
python3 -B ../cost31/inverse.py
python3 -B triangular.py | diff -u triangular.txt -
c++ -O3 -std=c++17 minus.cpp -o "$work/minus"
"$work/minus" 2>"$work/depth" | diff -u descent.txt -
diff -u depth.txt "$work/depth"
python3 -B audit.py | diff -u audit.txt -
python3 -B forms.py > "$work/minusforms"
python3 -B ../scale13/rows.py "$work/rows"
python3 -B scan.py "$work/rows" "$work/minusforms" 403 | diff -u middle.txt -
python3 -B late.py "$work/rows" "$work/minusforms" 1 | diff -u late.txt -
c++ -O3 -std=c++17 filter.cpp -o "$work/filter"
"$work/filter" > "$work/jobs"
python3 -B forms.py "$work/jobs" > "$work/plus"
python3 -B scan.py "$work/rows" "$work/plus" 403 | diff -u plus.txt -
~~~
