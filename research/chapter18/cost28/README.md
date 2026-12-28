# Level twenty-one · Fifteenth sharp endpoint

Base `86edb940fb5e74229dd3ed779cfa0a913e4c0494` · [Forecast and prior precision bound](prediction.md) · [Descent](descend.txt) · [Midpoints](middle.txt) · [Plus](expected.txt) · [Controls](controls.txt)

For arbitrary initial zeros followed by 43 units attaining orders
$(20920706406,41841412812)$, let s be the second leading sign
and d the last digit. Then
$$
 d=s\quad\Longleftrightarrow\quad
 [sB_{43}-A_{43}^2]\ne0\text{ in }H^1(C_{53980588139}).
$$
The sharp inclusive endpoint given s and the
[filtered discrepancy class](../synthetic/README.md) is **53980588138**.
Exactly eight matching words attain it. Start with `2111e21`,
append fourteen alternating pairs beginning 22 then 11, then
`212`, any unit j and four copies of any unit k. Here e is
either unit. Change just the last digit to $-k$ for each
opposite-digit control. By the [delay theorem](../delay15/README.md)
at $r=14$, both words have trigger k. Only the match has a
noncube term through the endpoint, exactly at that degree.

All 320 previous exceptional paths recur at depth one, contrary
to the predicted depth two. None of the four longest previous
plus prefixes survives the new sparse filter. The largest new
plus gap is 98415. The key precision improvement is to apply
the composed coefficient to each possible error before deciding
how many terms are needed.

This is a research proof with finite calculations. It excludes
interior zeros. Simultaneous invertible substitution over the
ternary field preserves visibility by the chain rule. The sparse
slots and array tests use the word parameter.

## Inherited comparisons

Shift the [fourteenth ledger](../cost27/README.md#precision)
one pair higher, retaining its names on later rows. Strip
the baseline powers and write $h(F)=\operatorname{ord}\partial F$
for $\partial=t\,d/dt$. In formulas digits are signs.
The digit h beside i is distinct from the function h.

| Units | Pair | Responses | Baseline degrees |
|---:|---|---|---|
| 25 | | A,B | 1062882,2125764 |
| 27 | i,h | P,Q | 3188646,6377292 |
| 29 | p,q | u,v | 9565938,19131876 |
| 31 | g,j | $X_*,Y_*$ | 28697814,57395628 |
| 33 | e,f | $A_*,B_*$ | 86093442,172186884 |

Use 64-bit signed integers or Python integers for absolute
degrees. The [last two maps](../compose/README.md) require
$53980588139-34867844010=19112744129<17\cdot1162261467-1$.
Opposite digits vanish. For matches the shifts total
41841412812 with baseline 9298091736, leaving 2841083590.
The ordinary first product ends by
$17993529382-11622614670-4649045868=1721868844$,
before the other derivative at 1937102444 or later.
The remaining comparisons scale by three. Earlier endpoint
bounds grow by at most three and lower bounds of the form
$k3^n-1$ by at least three.

* At $\rho=0$ compare $774840978+h(D_{37})+3l$
  with the other lower bound
  $\min(1549681956+3l+h(D_{37}),3099363912)$.
  Here $D_{37}$ is the first row-37 response and l the
  row-38 delay. Since $h(D_{37})\le573956284$ only
  $l\ge497428776$ needs testing. For $k=-1$ use
  $258280326+191318764$. For $k=1$ use
  $3(63772924-43046721)<86093442$,
  $172186884+63772924<239148450$ and
  $9(21257644-14348907)<86093442$.
  The [reverse rule](../delay15/README.md#when-does-the-delay-propagate)
  sends alternating offsets below 165809592 below
  497428776. The two preceding offsets 172186885
  give absolute degree $24\cdot86093442+1=2066242609$,
  so $l=h(D_{37})=516560653$ and
  $774840978+4\cdot516560653=2841083590$.
* Otherwise orient $\rho=1$. For $q=-1$ use
  $1549681956+h(D_{37})$. For $q=1$ the first
  division leaves 1291401634. At $i=-1$ compare
  $9w-774840978+258280326+h(x)$ with
  $516560652+3w+h(x)$ for $w\le172186885$
  excluding 172186884. The earlier hit is by
  1224440077. Use $1549681956+1224440077<531441\cdot5227$.
  The mixed derivative starts at least at
  $1033121304+86093442+129140162$.
* At $i=1$ the same tests end at $h(D_{37})$
  or $516560652+h(x)$. Only $k=-1$ remains after
  the next division, with budget 774840982.

## Precision after composition

Both branches use the following refinement of the
[frozen correction window](prediction.md). The unrefined
bound could stop at offset 6560 even if the first unavailable
coefficient has zero contribution to the final test.

Use midpoint arrays beginning at offset $n/2$ in a normalized
pair with first baseline degree n. Write $\Phi$ for dilation
of an array's series by $t\mapsto t^3$. For local digits a,b,
first sign $\ell$ and next second constant z, the
[linear formula](../cost25/README.md#two-vanishing-multipliers)
is
$$
 \binom{x'}{y'}=
 \begin{pmatrix}a\ell(1+bz)+\Phi&bz\\
 a\ell\Phi&\Phi\end{pmatrix}
 \binom{x}{y}+\binom{e_x}{e_y},
 \qquad \operatorname{ord}e_x\ge n/6,\quad
 \operatorname{ord}e_y\ge n/2 .
$$
The remainders absorb *all* omitted nonlinear contributions
evaluated on the actual inputs. Therefore expansion of the
linear part at successive pairs expresses any linear observation
as a sum of polynomials in $\Phi$ applied to the initial arrays
and to these actual remainders. No independence assumption is
needed. If the polynomial on an error of order at least u
starts at $\Phi^j$, its contribution has order at least
$3^j u$. A zero polynomial imposes no cutoff. The minimum of
these bounds over every intermediate error and both initial
tails is a valid exclusive cutoff. This keeps cancellations
between different routes from the *same* coefficient.

Start at row 15. By the [degree-814 construction](../cost25/README.md#coverage-and-results)
the unknown initial tails start at 410 and 729 respectively.
The first improves to 729 when the pair entering 15 satisfies
$1+bz=0$. The 403 representatives include the fixed point at
402 initial zeros. Thus these array cutoffs cover all leading
zero counts. A common sign change on the input arrays can
be dropped when testing nonvanishing after calculating the
multipliers in the oriented parameter.

## Minus · Three stopping depths

Apply the [preceding minus argument](../cost27/README.md#minus--which-cases-recur).
For $a=-1$ compare $27w-1119214746$, $3w-86093442$
and $28697814+w$. The first two add at 43046721
and 57395628 is excluded. At $a=f=1$ use
$57395628+h(X_*)$. For $a=1,f=-1$ the divisions
cost 2295825120 and the comparison is valid through
45395559.

The [driver](minus.cpp) counts $2^{31}$ extensions by
[sparse recursion](../support/README.md), using 64-bit counters.
For $e=1$ the least first slot of $L=v-gu^2$ is slot four,
$4782969(1-3^{-4})=4723920$. Hence
$w=\operatorname{ord}Y_*\ge14171760$.
The [81st-power comparison](../cost20/algebra.py)
through 33579198 uses $81w-1147912560$, $27w-373071582$
and $3w-28697814$ against $9565938+w$.
At 14348907 the first three agree, with leading sum
divided by the leading trit equal to $\lambda=u_0$.
The tie at 19131876 is excluded.

At $e=-1$ orient $L_0=1$. At $j=-1$ use
$19131876+h(u)$. For $j=1$ after the scalar tests and
a further division of cost 19131876, use
$C\partial u+E\partial v$ with error starting at 19131876.
Only $D_0=-1$ remains, with $C_0=0,E_0=1$.
Set $b=3188646$, $M=3b/2=4782969$, $W=Q-pP^2$.
At offsets $M(1-3^{-i})$ use
$C_i=g\lambda(-D_i-v_i-(g-1)\lambda u_i)$.
The [descent](descend.py) uses eight slots, since
$D_i$ reads through $i+5$ and fourteen are available.
The [output](descend.txt) gives the digest of the
driver output, residual words with orientation and g,
then delay, depth and recurrence counts. The delay line
counts slots 0 through 5, silence through 5 and then
exceptional D constants.

| Case | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Remaining |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Matching depth | 258748 | 92720 | 10512 | 2240 | 1340 | 912 | 416 | 800 | 2792 |
| Delayed slot | 504592 | 151728 | 57696 | 12048 | 11472 | 8000 | 256 | 64 | 800 |

The 590118 opposite cases end immediately.
Deleting g,j and reversing orientation takes every
matching case to a previous exception, checked by the
census. This is injective since $q=-1$ determines
the orientation, and both counts are 370480.
For each of the [previous 320](../cost27/descend.txt)
extend raw w by $sg,s$ in the recorded orientation s
and use new orientation $-s$. All 288 matching and
32 delayed extensions now stop at matching depth one.

Apply the [recursive comparison](../cost24/README.md#when-to-move-back-one-pair).
First derivative bounds 2361964, 787324, 262444,
87484, 29164, 9724, 3244, 1084 are strictly below
2657204, 885734, 295244, 98414, 32804, 10934,
3644, 1214. Each first bound is below its baseline,
so restoring each division stays below three times
that baseline. For $g=-1$ use $W_0=0$ directly.
Then $h(u)=b+h(P)$ and $h(v)\ge3b+h(P)$.
Any nonzero C coefficient before $2b$ suffices.

### The remaining 3592 paths

Apply the [boundary calculation](../cost26/README.md#computing-the-boundary-coefficient)
to C at M, now through offsets below 177147.
This longer window is valid. Two positive terms start
at $2b>M+177147$. The larger windows for $d_1,z,T$
and $L_1$ reach respectively $2516M/243$ and
$1058M/243$, beyond $9M+177147$ and $3M+177147$.
The other truncations reach $2M$ or $4M$ as before.

For one descending step let $p,q$ be local digits,
$w=W_0$ and $c=C_1$. The multiplier at the preceding
midpoint is
$$
 \bar C'=p\lambda\big[(1+qw)\bar C
     +c(-\lambda\bar P+q(\bar Q+p\lambda\bar P))\big].
$$
Indeed the bracket in the [full multiplier](../cost24/README.md#when-to-move-back-one-pair)
has zero constant on continuation. E has no positive
term before b, and cubing W also removes its positive
terms below b. Two positive slots cannot meet in
the requested window, even at the second descent:
the smallest new midpoint is $M/9=531441$ and
its third is 177147. At each step the E multiplier
retains the required gap by the same descent rule.

The [form calculation](forms.py) inserts unit vectors
at each input of the linear system, holding the earlier
rows fixed. It multiplies the error precisions by the
dilations as above. It also checks that the second
sign vanishes at the chosen stopping depth. This gives
the following [midpoint tests](middle.txt), with labels
$40000\cdot\text{depth}+\text{offset}$.

| Divisions before delayed comparison | Paths | Maximum tested first hit |
|---:|---:|---:|
| 0 | 800 | 32805 |
| 1 | 2712 | 3645 |
| 2 | 80 | 135 |

These are hits inside the arrays. An earlier untested
term only improves the estimate. At depth j put
$B=b/3^j$. The midpoint is $3B/2$ and the indicated
hit is before $2B$. Thus the first product wins
before $3B+h(P_{\rm local})$ by the delayed comparison.
To check the errors under two divisions, a step at
baseline n introduces error no earlier than
$\min(n+h(P),2n)$ after division, by the
[refined estimate](../cost26/README.md#why-one-coefficient-suffices).
At depth one this exceeds the delayed hit since
$h(P)=B+h(P_{\rm local})$. At depth two the latest
error satisfies the same inequality. The first error,
after dividing again, starts at least at
$\min(3B+h(P),12B)$, where P is the row-27 response
and $h(P)>h(P_{\rm local})$ by the successive
derivative bounds. Restoring the divisions therefore
gives a hit before $3b+2361964<19131876$.
The total fits $2295825120+19131876+19131876<2841083590$.

## Plus · Which corrections survive

Apply the [fourteenth reduction](../cost27/README.md#plus--a-quadratic-boundary-term)
with $r=t^{9565938}$, $m=r^3$, $U=Y_*-eX_*^2$,
$H=B_*-aA_*^2$. For $w=3\operatorname{ord}H$
compare $3w-258280326$, $9w-1033121304$ and
$86093442+w$. The preceding delay excludes 172186884.
Without cancellation use
$172186884+172187613+63772924=408147421$.
Only $w=129140163$ with $\lambda=1$ can cancel.
A positive gap of $Z=H/t^{43046721}$ below 9565938
suffices.

* For $f=a$ use $h(A_*)=28697814+h(X_*)\le49955458$,
  giving gap at most 6908737.
* Otherwise orient $U_0=-1,f=1$ with either first
  sign. Now $\operatorname{ord}(H/(mr))=4782969$.
  At $e=1$ use $3(7085884-4782969)<9565938$.
* At $e=-1$ use the [corrected comparison](../cost20/README.md#recovering-the-gap)
  through 14348906 with $E_1=(Y_*-X_*^2)/r+\lambda L+\lambda$.
  At $j=-1$ the hit $3h(u)-9565938\le11691714$
  differs from 4782969 and 9565938. The correction
  has no next term below 12754584. For $j=1$ we need
  $\operatorname{ord}E_1=4782969$.
* For $g=-1$ put $J=W/t^{1594323}$. The [same cancellation](../cost23/README.md#zero-constant-of-v)
  gives $Z=J^{27}+J^9\bmod r$, with gap at most
  $9(2361964-1594323)=6908769$.

For $g=1$ keep the digits through p raw and q normalized.
Set $\sigma=p-Q_0\ne0$, $\ell=P_0$, $\lambda=\sigma\ell$,
$W=\sigma(Q-pP^2)$. Through 1627128 the [nonzero-sign formula](../cost23/README.md#nonzero-constant-of-v)
for $E_1/t^{3188646}$ has support only at $3k$ with coefficient
$$
 \lambda W_{1062882+k}+[3\mid k](W+P^2)_{1062882+k/3}
 +[k=0]\lambda(q-\sigma p).
$$
The target is first nonzero $k=531441$. For
$0<k\le542376$ the second summand vanishes by the
next slot at 1417176. The filter build visits every
27-unit word and both p, solves the constant for q
and checks all remaining sparse slots below 1594323.
There are 9016 paths. The [four previous controls](controls.py)
allow both new digits and either p. For each old prefix
two choices give zero sign, three admit no q and
three already have a nonzero second or third slot.
None survives, even allowing every two-digit extension.

At $k=531441+d$ the test is $\bar Q_d+p\ell\bar P_d$
at midpoint 1594323, since two positive terms of P
start at 2125764. The [scan](plus.inc) composes the
six pair matrices from row 15 to row 27 backwards,
using the error rule above. It caps the exclusive
cutoff at 19683. Any powers beyond the computed
first hit are immaterial.

### The first boundary

If the cutoff is 729 and the undilated multiplier on
the row-15 first array is zero, only two corrections
can enter at offset 729. The row-15 second array
needs its next coefficient. In terms of row-13 inputs
$A,B$ and digits $i,j$, put $V=B-iA^2$. This entry is
$V_{972}+jV_0^4$ from the cube and shifted fourth
power at 2916. Both inputs are known through 972.
The other correction is the first-array nonlinear term
entering row 17. In the matrix notation above take
$u=X_{1458},v=Y_{1458}$ from row 15. By the
[quadratic calculation](../cost27/README.md#the-correction-at-2187)
the term is
$$
 -b\big((v+a\ell u)^2+za u^2\big).
$$
Multiply it by the constant multiplier on the first
array at row 17. All other shifted errors start later.
This test is checked directly at the cutoff. No later
correction is needed. The frozen ordinary-series fallback
alone could not reach the observed maximum. The composed
error bound certifies each longer calculation without
using any unknown coefficient.

The [output](expected.txt) records the unprefixed boundary
case by binary index of the eleven-unit prefix, remaining
sixteen digits and raw p. Histograms of $9d$ give the
unprefixed control then all 403 representatives. An
unresolved test would enter bin zero. No such test
occurred. The maximum over 1599910 qualifying cases
is $9\cdot10935=98415$, before the correction at 4782969.

## Scope and replay

These counts do not give an induction in the number of
units. The [driver](scan.py) uses local arrays of 2917
trits and counts at most $9016\cdot403$ paths. Its
six-pair precision products are at most
$531441\cdot729<2^{31}$. The longer multiplier
computations use Python integers. The C++ census uses
64-bit counters and does not allocate absolute degrees.

Run here with Python 3 and C++17. Existing degree-814
rows may be reused. Run the descent and compare it to
the checked list before computing the linear forms.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B ../cost20/algebra.py
c++ -O3 -std=c++17 minus.cpp -o "$work/minus"
"$work/minus" > "$work/m"
python3 -B descend.py "$work/m" | diff -u descend.txt -
python3 -B forms.py > "$work/forms"
python3 -B ../scale13/rows.py "$work/rows"
python3 -B middle.py "$work/rows" "$work/forms" 403 | diff -u middle.txt -
c++ -O3 -std=c++17 -DFILTER minus.cpp -o "$work/filter"
"$work/filter" > "$work/jobs"
python3 -B controls.py "$work/jobs" | diff -u controls.txt -
python3 -B scan.py "$work/rows" "$work/jobs" 403 | diff -u expected.txt -
~~~
