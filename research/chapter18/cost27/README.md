# Level twenty · Fourteenth sharp endpoint

Base `536c036e222338e3afb6a20a9cffad9ac38b3f85` · [Forecast](prediction.md) · [Descent](descend.txt) · [Midpoints](middle.txt) · [Plus](expected.txt)

For arbitrary initial zeros followed by 41 units attaining
orders $(6973568802,13947137604)$, let s be the second leading
sign and d the last digit. Then
$$
 d=s\quad\Longleftrightarrow\quad
 [sB_{41}-A_{41}^2]\ne0\text{ in }H^1(C_{17993529383}).
$$
The sharp inclusive endpoint given s and the
[filtered discrepancy class](../synthetic/README.md)
is **17993529382**. Exactly eight matching words attain it.
Use `2111e21`, thirteen alternating pairs starting with
22 then 11, `121`, any unit j, then four copies of any unit k.
Here e is either unit. For each control change just the
last digit to $-k$. The [delay theorem](../delay15/README.md)
at $r=13$ gives trigger k in both words, a first noncube
term at the endpoint for the match and none through it
for the control.

All 96 preceding exceptional paths recur at matching
depth one. The previous midpoint bound fails for the
new delayed signs. They reach offset 729. Four plus
tests also require a longer window after a quadratic
correction.

This is a research proof with finite checks. It excludes
interior zeros. Simultaneous invertible substitution
over the ternary field preserves visibility by the
chain rule. The checks use the original word parameter.

## Precision

Shift the [thirteenth proof](../cost26/README.md#precision-and-index-audit)
one pair higher. Strip baseline powers and write
$h(F)=\operatorname{ord}\partial F$, $\partial=t\,d/dt$.
Digits are signs and the digit h beside i differs from
the function h.

| Units | Pair | Responses | Baseline degrees |
|---:|---|---|---|
| 23 | | A,B | 354294,708588 |
| 25 | i,h | P,Q | 1062882,2125764 |
| 27 | p,q | u,v | 3188646,6377292 |
| 29 | g,j | $X_*,Y_*$ | 9565938,19131876 |
| 31 | e,f | $A_*,B_*$ | 28697814,57395628 |

Use the preceding ledger's names for later rows.
Both orders and the intermediate cutoff require
more than unsigned 32 bits. Use Python integers or
signed 64-bit arithmetic. The [last two maps](../compose/README.md)
require $17993529383-11622614670=6370914713<17\cdot387420489-1$.
Opposite digits vanish. For matches the shifts total
13947137604 with final baseline 3099363912, leaving
947027866. The ordinary first product ends by
$5997843130-3874204890-1549681956=573956284$,
before the other derivative at 645700814 or later.
The remaining comparisons use triple weights.
Endpoint bounds increase by at most three and lower
bounds of the form $k3^n-1$ by at least three.

* At $\rho=0$ compare $258280326+h(D_{35})+3l$
  with the other product's lower bound
  $\min(516560652+3l+h(D_{35}),1033121304)$.
  Here $D_{35}$ is the first row-35 response and l
  the row-36 delay. Since $h(D_{35})\le191318764$
  only $l\ge165809592$ needs testing. At $k=-1$
  use $86093442+63772924$. At $k=1$ use
  $3(21257644-14348907)<28697814$,
  $57395628+21257644<79716150$ and
  $9(7085884-4782969)<28697814$.
  The [reverse rule](../delay15/README.md#when-does-the-delay-propagate)
  sends alternating offsets below 55269864 below
  165809592. The two previous offsets 57395629
  become $24\cdot28697814+1=688747537$ in absolute
  degree, hence $l=h(D_{35})=172186885$ and
  $258280326+4\cdot172186885=947027866$.
* Otherwise orient $\rho=1$. For $q=-1$ use
  $516560652+h(D_{35})$. At $q=1$ the first
  division leaves 430467214. For $i=-1$ compare
  $9w-258280326+86093442+h(x)$ with
  $172186884+3w+h(x)$ for $w\le57395629$
  excluding 57395628. The earlier hit is by
  408146701. Use $516560652+408146701<177147\cdot5227$.
  The mixed derivative starts at least at
  $344373768+28697814+43046720$.
* At $i=1$ the same tests end at $h(D_{35})$
  or $172186884+h(x)$. Only $k=-1$ remains after
  the next division, with budget 258280330.

## Minus · Which cases recur

Apply the [preceding minus proof](../cost26/README.md#minus--depth-and-slot-counts).
For $a=-1$ compare $27w-373071582$, $3w-28697814$
and $9565938+w$. The first two add at 14348907 and
19131876 is excluded. At $a=f=1$ use $19131876+h(X_*)$.
For $a=1,f=-1$ the divisions cost 765275040 and the
comparison is valid through 15131853.

The [driver](minus.cpp) counts $2^{29}$ extensions
with 64-bit counters using [sparse recursion](../support/README.md).
At $e=1$ the least slot of $L=v-gu^2$ is slot four,
$1594323(1-3^{-4})=1574640$, giving
$w=\operatorname{ord}Y_*\ge4723920$.
The [81st-power comparison](../cost20/algebra.py)
through 11193066 uses $81w-382637520$,
$27w-124357194$, $3w-9565938$ against $3188646+w$.
At 4782969 the first three agree with sum divided by
the leading trit equal to $\lambda=u_0$. The tie at
6377292 is excluded.

At $e=-1$ orient $L_0=1$. At $j=-1$ use
$6377292+h(u)$. At $j=1$ after the scalar tests and
a further division of cost 6377292, use
$C\partial u+E\partial v$ with error starting at
6377292. Only $D_0=-1$ remains, with $C_0=0,E_0=1$.
Set $b=1062882$, $M=3b/2=1594323$, $W=Q-pP^2$.
At offsets $M(1-3^{-i})$ take
$C_i=g\lambda(-D_i-v_i-(g-1)\lambda u_i)$.
The [descent](descend.py) reads through slot eight,
since $D_i$ uses input slot $i+5$ and thirteen are
available. The [result](descend.txt) records the input
digest, residual words with orientation and g, then
the delay, depth and recurrence counts. The delay line
counts slots 0 through 5, silence through 5 and then
exceptional D constants.

| Case | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Remaining |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Matching depth | 52772 | 20702 | 1956 | 580 | 204 | 128 | 32 | 176 | 288 |
| Delayed slot | 101384 | 34512 | 13168 | 1792 | 2208 | 2160 | 0 | 0 | 32 |

At $g=1$ all 138386 opposite cases end immediately.
Deleting g,j and reversing orientation maps the 76838
matching cases into the preceding exceptional set.
The census checks inclusion. The raw word determines
the orientation through $q=-1$, and counts agree.
More explicitly, for each preceding exception
$(w,s,g)$ in the [96-row list](../cost26/descend.txt)
take raw word $w$ followed by $sg,s$ and new
orientation $-s$. All 64 preceding matching and
32 preceding delayed cases now end at depth one.

Apply the [recursive comparison](../cost24/README.md#when-to-move-back-one-pair).
The eight first derivative bounds are 787324, 262444,
87484, 29164, 9724, 3244, 1084, 364, strictly below
885734, 295244, 98414, 32804, 10934, 3644, 1214,
404 respectively. Each is below its input baseline.
Restoring divisions thus stays below three times
each baseline. At $g=-1$ use $W_0=0$ directly.
Then $h(u)=b+h(P)$ and $h(v)\ge3b+h(P)$.
Any nonzero slot of C below $2b$ suffices.

### The new 320 exceptions

Apply the [midpoint computation](../cost26/README.md#the-remaining-96-cases)
with M tripled and the same offsets 0 through 1229.
The previous precision inequalities improve under
this scaling. For $g=-1$ use C at M. At $g=1$ the
288 remaining cases have $p=1,q=-1,W_0=-1$
and $(B-iA^2)_0=0$, checked in descent. Use the
first multiplier after one division at midpoint
$b/2$, whose array up to a unit is
$-\bar C+\lambda\bar P-\bar Q$. The error after
division starts at $\min(b+h(P),2b)$ or later.
A nonzero coefficient before $2b/3$ makes the
delayed comparison on the preceding pair strict.

The [midpoint check](middle.inc) allows loss of
direct dependence at any pair entering 19, 21, 23
or 25. This controls both rows 25 and 27, by the
[shared windows](../cost26/README.md#shared-input-windows).
The [results](middle.txt) label matching offsets
with 1500 added. Across 403 initial-zero representatives
all 32 delayed cases first hit at **729**, disproving
the old 486 bound. Matching cases hit by 405. These
are hits inside the tested arrays. Untested earlier
terms can only improve the comparison.
For delayed cases $M+729+b+787324=3445258$ suffices.
For matching cases restore the first division to get
an upper bound $2b+b/2+405+b/3+262444=3274348$.
Both are below 6377292 and fit the original budget.

## Plus · A quadratic boundary term

Use the [thirteenth plus reduction](../cost26/README.md#plus--independent-comparison)
with $r=t^{3188646}$, $m=r^3$, $U=Y_*-eX_*^2$,
$H=B_*-aA_*^2$. For $w=3\operatorname{ord}H$
compare $3w-86093442$, $9w-344373768$ and
$28697814+w$. The preceding delay excludes 57395628.
Without cancellation use $57395628+57395871+21257644
=136049143$. Only $w=43046721$ with $\lambda=1$
can cancel. A positive gap of $Z=H/t^{14348907}$
below 3188646 suffices.

* For $f=a$ use $h(A_*)=9565938+h(X_*)\le16651822$,
  giving gap at most 2302915.
* Otherwise orient $U_0=-1,f=1$ with either first
  sign. Now $\operatorname{ord}(H/(mr))=1594323$.
  At $e=1$ use $3(2361964-1594323)<3188646$.
* At $e=-1$ use the [corrected comparison](../cost20/README.md#recovering-the-gap)
  through 4782968 with $E_1=(Y_*-X_*^2)/r+\lambda L+\lambda$.
  At $j=-1$ the hit $3h(u)-3188646\le3897246$
  differs from 1594323 and 3188646. The correction
  has no next term below 4251528. For $j=1$ we need
  $\operatorname{ord}E_1=1594323$.
* For $g=-1$ put $J=W/t^{531441}$. The [same cancellation](../cost23/README.md#zero-constant-of-v)
  gives $Z=J^{27}+J^9\bmod r$, with gap at most
  $9(787324-531441)=2302947$.

For $g=1$ keep the digits through p raw and q
normalized. Set $\sigma=p-Q_0\ne0$, $\ell=P_0$,
$\lambda=\sigma\ell$, $W=\sigma(Q-pP^2)$.
Through 542376 the [nonzero-sign formula](../cost23/README.md#nonzero-constant-of-v)
for $E_1/t^{1062882}$ has support only at $3k$
with coefficient
$$
 \lambda W_{354294+k}+[3\mid k](W+P^2)_{354294+k/3}
 +[k=0]\lambda(q-\sigma p).
$$
The target is first nonzero $k=177147$. For
$0<k\le180792$ the second summand vanishes by
the next slot at 472392. The filter build of
[the driver](minus.cpp) visits every 25-unit word
and both p, solves the constant for q and checks
all remaining sparse slots below 531441. This
gives 5718 paths. At $k=177147+d$ test
$\bar Q_d+p\ell\bar P_d$, where the bars take
coefficients from midpoint 531441. Products of
two positive terms of P start at 708588.

### Beyond the two losses

For a generic row with baseline n write $X,Y$ for the
responses and $x,y$ for their arrays from midpoint $n/2$.
Let $\Phi$ insert two zeros between coefficients.
With digits $a,b$ local to this pair and $z=Y_0-a$,
use the [linear formula](../cost25/README.md#two-vanishing-multipliers)
$$
 \binom{x'}{y'}=
 \begin{pmatrix} a\ell(1+bz)+\Phi & bz\\
 a\ell\Phi & \Phi\end{pmatrix}\binom{x}{y}.
$$
It applies to the first array below $n/6$ and the
second below $n/2$. The [test](plus.inc) composes
the five matrices from row 15 to row 25 backwards
against $(p\ell,1)$, obtaining polynomials in $\Phi$
with coefficients $c^x_j,c^y_j$.

At row 15 the [degree-814 construction](../cost25/README.md#coverage-and-results)
gives both arrays through 409 and the second through
728. For the first array through 728 we can also use
the vanishing multiplier entering 15. The earlier
two-loss tests alone left 54126 paths past the
certified window. The following criterion suffices.

* Past 409 the test verifies $1+bz=0$ at some
  pair entering 19, 21, 23 or 25. This removes
  direct propagation from row 17. Any contribution
  from its first array therefore passes at least
  one cube, so its first nonlinear error at 729
  cannot appear before 2187.
* Past 1229 and through 2186 only $c^x_1$ can
  require the unknown first tail, since the direct
  terms vanish and higher powers read through 242.
  We check either $c^x_1=0$ or loss entering 15.
* At 2187 both $c^x_1,c^y_1$ vanish on all survivors.
  This disposes of the two unknown input entries at
  729. The nonlinear corrections must still be included.

### The correction at 2187

For a pair with first positive slots $u=X_{n/3}$,
$v=Y_{n/3}$ write $t=v+a\ell u$. The omitted term of
$x'$ at $n/6$ is
$$
 f=-b(t^2+za u^2).
$$
Indeed the quadratic correction to $Y-aX^2$ is
$-au^2$ at $2n/3$. Squaring contributes $t^2+za u^2$
there. The fourth power of X is linear in the positive
part through this degree. At $n/2$ the omitted term
of $y'$ is $h=-au^2+bz^4$ from the cube and the
shifted fourth power.

For the pair entering 17 these errors occur at 729
and 2187 respectively. The first positive slots of
row 17 are $u+a-bz^2,t$. Use them to calculate the
next quadratic correction $f_1$ at 2187 for the pair
entering 19. Starting from errors $(f,0)$ at 729 and
$(0,h)$ at 2187, propagate by the displayed matrices,
adding $f_1$ in the first coordinate entering 19
at 2187. The unknown direct first error at 2187 is
killed by the loss after 17. All first errors strictly
between 729 and 2187 are likewise killed or cubed
beyond the cutoff. Later pairs have $n/6>2187$.
This gives the correction in the scan, using $z^4=z^2$
for trits. It resolves 35506 tests at 2187.

### Four longer paths

For the four survivors recompute using ordinary
coefficient arrays instead of continuing that formula.
Let $s,t$ denote exclusive precisions for the two
responses. At row 15 start with $s=2597$ or 2916
if the incoming multiplier vanishes, and $t=2916$.
For the pair above write $\epsilon=n/3$ when
$1+bz=0$, zero otherwise. Propagate
$$
 s'=\min(3s,n+t,n+s+\epsilon,3n),\qquad
 t'=\min(3s,3t,2n+\min(s,t),3n).
$$
These follow by expanding the [unit formulas](../delay15/README.md).
The first linear multiplier loses at least $n/3$
when its constant vanishes by sparse support.
Quadratic error terms also gain that much since
both precisions exceed $n/3$. The fifth power at
shift $2n$ enters later. The cube triples precision.

Complete the unknown coefficients arbitrarily.
Compute through 13121 at row 17 including the shifted
fifth and fourth powers, then through 26243 at row
19 and cap both precisions at 26244. Keep midpoint
offsets 0 through 6560. The last three pairs use the
linear matrices since $n/6\ge6561$. The scan verifies
that the first positive hit is strictly before both
propagated cutoffs. It occurs at **3645** in all four
paths. The [output](expected.txt) records their
unprefixed binary index for eleven digits, the next
fourteen raw digits and p. Histograms record $9d$
for zero initial zeros and then for all 403 states.
The maximum over 1109459 tests is 32805, before
the correction at 1594323.

## Scope and replay

These finite bounds do not establish induction in
the unit count. The [driver](scan.py) uses local arrays
of at most 26244 trits, with convolution sums bounded
by $4\cdot13122$ and 4000 histogram bins counting at
most $5718\cdot403$ paths. The absolute indices above
require signed 64-bit or Python integers. The 403 rows
include the complete fixed point at 402 initial zeros.

Run here with Python 3 and C++17. Reuse degree-814
rows or regenerate them as shown.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B ../cost20/algebra.py
c++ -O3 -std=c++17 minus.cpp -o "$work/minus"
"$work/minus" > "$work/m"
python3 -B descend.py "$work/m" | diff -u descend.txt -
python3 -B ../scale13/rows.py "$work/rows"
python3 -B middle.py "$work/rows" 403 | diff -u middle.txt -
c++ -O3 -std=c++17 -DFILTER minus.cpp -o "$work/filter"
"$work/filter" > "$work/jobs"
python3 -B scan.py "$work/rows" "$work/jobs" 403 | diff -u expected.txt -
~~~
