# Level nineteen · Thirteenth sharp endpoint

Base `845d5a44c4693904056ab528fea970b91a3f38d5` · [Forecast](prediction.md) · [Descent](descend.txt) · [Midpoints](middle.txt) · [Plus](expected.txt)

For arbitrary initial zeros followed by 39 units attaining
orders $(2324522934,4649045868)$, let s be the second leading
sign and d the last digit. Then
$$
 d=s\quad\Longleftrightarrow\quad
 [sB_{39}-A_{39}^2]\ne0\text{ in }H^1(C_{5997843131}).
$$
The sharp inclusive endpoint given s and the
[filtered discrepancy class](../synthetic/README.md)
is **5997843130**. Exactly eight matching words attain it.
Use `2111e21`, twelve alternating pairs starting with
22 then 11, `212`, an arbitrary unit and four copies of
a freely chosen unit. The digit e is either unit.
The [delay theorem](../delay15/README.md) supplies
the examples and opposite-digit siblings.

The forecast underestimated the minus descent. The
seven-slot comparison leaves 32 delayed and 64 matching
histories. A coefficient at or just after the sparse
cutoff resolves each. The two vanishing multipliers
suffice in the plus calculation, with largest gap 15309.

This is a research proof with finite checks, excluding
interior zeros. Simultaneous invertible substitution
over the ternary field preserves visibility by the chain
rule. All coefficient tests use the original parameter.

## Precision and index audit

Apply the [twelfth ledger](../cost25/README.md#inherited-comparisons)
one pair higher. Use normalized responses with baseline
powers removed, $h(F)=\operatorname{ord}\partial F$,
$\partial=t\,d/dt$. Write digits as signs. The digit h
beside i is distinct from the function h.

| Units | Pair | Responses | Baseline degrees |
|---:|---|---|---|
| 21 | | A,B | 118098,236196 |
| 23 | i,h | P,Q | 354294,708588 |
| 25 | p,q | u,v | 1062882,2125764 |
| 27 | g,j | $X_*,Y_*$ | 3188646,6377292 |
| 29 | e,f | $A_*,B_*$ | 9565938,19131876 |

For later rows use the preceding proof's names.
The first order exceeds signed 32-bit range, and the
second order and final cutoff exceed unsigned 32-bit
range. Use signed 64-bit or Python integers for these
indices and differences. The [last two maps](../compose/README.md)
require $5997843131-3874204890=2123638241<17\cdot129140163-1$.
Opposite digits vanish. For matches the shifts total
4649045868 with final polynomial baseline 1033121304,
leaving 315675958. The ordinary first product ends by
$1999281046-1291401630-516560652=191318764$,
before the other derivative at 215233604 or later.

The programs never allocate these absolute degrees.
The minus driver uses 64-bit counts over $2^{27}$
extensions. The local scans use 2916-entry coefficient
arrays, with convolution sums at most $4\cdot2916$
for products of reduced trits. Even counting every
job before filtering gives $3134\cdot403<2^{31}$.
All midpoint indices are below 2916, including
the 1500 label shift. Global degree arithmetic is
separate from these local labels.

The inherited comparisons apply at triple weights.
Earlier endpoint bounds grow by at most three and
lower bounds of the form $k3^n-1$ by at least three.

* At $\rho=0$ compare $86093442+h(D_{33})+3l$
  with $\min(172186884+3l+h(D_{33}),344373768)$
  as lower bound on the other product. Here $D_{33}$
  is the first row-33 response and l the row-34 delay.
  Since $h(D_{33})\le63772924$, only $l\ge55269864$
  needs testing. At $k=-1$ use $28697814+21257644$.
  At $k=1$ use $3(7085884-4782969)<9565938$,
  $19131876+7085884<26572050$ and
  $9(2361964-1594323)<9565938$.
  The [reverse rule](../delay15/README.md#when-does-the-delay-propagate)
  sends alternating offsets below 18423288 below
  55269864. The two previous offsets 19131877 map
  to absolute degree $24\cdot9565938+1=229582513$.
  Hence $l=h(D_{33})=57395629$ and
  $86093442+4\cdot57395629=315675958$.
* Otherwise orient $\rho=1$. For $q=-1$ use
  $172186884+h(D_{33})$. At $q=1$ the first
  division leaves 143489074. At $i=-1$ compare
  $9w-86093442+28697814+h(x)$ and
  $57395628+3w+h(x)$ with $w\le19131877$
  excluding 19131876. The earlier hit is by
  136048909. The auxiliary estimate uses
  $172186884+136048909<59049\cdot5227$.
  The mixed derivative starts at least at
  $114791256+9565938+14348906$.
* At $i=1$ the same tests end at $h(D_{33})$
  or $57395628+h(x)$. Only $k=-1$ remains after
  the next division, with budget 86093446.

## Minus · Depth and slot counts

Use the [twelfth minus calculation](../cost25/README.md#minus--separating-the-delayed-signs).
For $a=-1$ compare $27w-124357194$, $3w-9565938$
and $3188646+w$. The first two add at 4782969 and
6377292 is excluded. For $a=f=1$ use $6377292+h(X_*)$.
For $a=1,f=-1$ the divisions cost 255091680 and
the comparison is valid through 5043951.

The [driver](minus.cpp) applies the [sparse recursion](../support/README.md)
to every 25-unit word and all four g,j extensions.
For $e=1$ the first possible positive slot of
$L=v-gu^2$ among survivors is slot four,
$531441(1-3^{-4})=524880$. Thus
$w=\operatorname{ord}Y_*\ge1574640$.
The [81st-power comparison](../cost20/algebra.py)
through 3731022 uses $81w-127545840$, $27w-41452398$
and $3w-3188646$ against $1062882+w$. At 1594323
the first three agree with sum divided by the leading
trit equal to $\lambda=u_0$. The tie at 2125764 is excluded.

For $e=-1$ normalize $L_0=1$. At $j=-1$ the bound
is $2125764+h(u)$. For $j=1$ after the constant tests
and a further division of cost 2125764, use
$C\partial u+E\partial v$ with error starting at 2125764.
Only $D_0=-1$ remains, giving $C_0=0,E_0=1$.
Put $b=354294$, $M=3b/2=531441$, $W=Q-pP^2$.
At slots $M(1-3^{-i})$ use
$$
 C_i=g\lambda(-D_i-v_i-(g-1)\lambda u_i).
$$
The [check](descend.py) uses $i\le7$, since $D_i$
reads through input slot $i+5$ and we have twelve.
The [output](descend.txt) gives the digest of the
driver output and the 96 cases left after seven slots,
with raw word, orientation and normalized g.
The delay line counts first slots 0 through 5, silence
through 5, then the number of exceptional D constants.

| Case | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Remaining |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Matching depth | 10916 | 3322 | 176 | 72 | 16 | 0 | 32 | 64 |
| Delayed slot | 22784 | 6000 | 2528 | 384 | 176 | 144 | 0 | 32 |

For $g=1$ the 30192 opposite cases end immediately.
The 14598 matching cases recover the
[preceding exceptional set](../cost25/descend.txt)
by deleting g,j and reversing orientation. The
check verifies inclusion, the raw word fixes the
orientation since $q=-1$, and the counts agree.
Apply the [recursive comparison](../cost24/README.md#when-to-move-back-one-pair).
The seven first derivative bounds are 262444, 87484,
29164, 9724, 3244, 1084, 364, below the respective
second bounds 295244, 98414, 32804, 10934, 3644,
1214, 404. Each is below the corresponding baseline
$b/3^{i-1}$. Thus restoring the divisions adds twice
each baseline and keeps the result below three times
the current baseline at every step.

For $g=-1$, $W_0=0$ gives $h(u)=b+h(P)$ and
$h(v)\ge3b+h(P)$ by the [delayed comparison](../cost25/README.md#zero-second-sign).
Any nonzero C coefficient below $2b$ suffices.
In particular all indicated sparse hits work.

## The remaining 96 cases

For a jet with midpoint m, use a bar for the array
of coefficients at $m+k$, $0\le k\le1229$.
Let $\Phi$ insert two zeros between coefficients,
so $(\Phi x)_k=[3\mid k]x_{k/3}$.
We need only one nonzero coefficient in each array.
Earlier unknown terms can only improve the bound.

### Computing the boundary coefficient

Use the [jet equations](../cost20/README.md#e--1)
with $r=t^{2M}$, $m=r^3$, $n=m^3$ and $e=-1,j=1$.
The midpoint is M for $u,v,\xi,\eta,D,C$,
$3M$ for $d,R,L_1$, and $9M$ for $d_1,z,T$.
The [calculation](middle.inc) implements
$$
 \bar\xi=\Phi\bar u+2g\lambda\bar u+\bar v,\qquad
 \bar\eta=\Phi(\bar v+g\lambda\bar u),
$$
$$
 \bar d=\Phi\bar\xi+\bar\eta+\lambda\bar\xi,\quad
 \bar R=\Phi(\bar\eta-\lambda\bar\xi),\quad
 \bar d_1=\Phi\bar d+\bar R-\lambda\bar d,\quad
 \bar z=\Phi(\bar R+\lambda\bar d)+\lambda\bar d_1,
$$
$$
 \bar T=\lambda(\Phi^2\bar z-\Phi\bar d_1-\lambda\Phi\bar z)-\bar d_1,
 \quad \bar L_1=-\lambda(\bar T+\bar R),\quad
 \bar D=-\lambda(\bar L_1+\bar\eta),
$$
$$
 \bar C=g\lambda(-\bar D-\bar v-(g-1)\lambda\bar u).
$$

Here is why these formulas extend past the sparse
cutoffs. In $\xi,\eta$ the first omitted pair terms
start at r, and two positive input terms together
start at $2b>M+1229$. The linear terms of
$gu^4-L^2$ give $2g\lambda\bar u+\bar v$.
For d and R, expand $X_*=\lambda+r\xi$,
$Y_*=1+r\eta$. Terms omitted from d start at
$r^2$, above $3M+1229$. For R the cubed input
after division by m is $(\eta-\lambda\xi-r\xi^2)^3$,
with corrections starting at m. For $d_1,z,T,L_1$
use the [larger precision calculation](../cost19/README.md#minus-branch)
at scale $M/243=2187$. The window through
$2516\cdot2187$ exceeds $9M+1229$, and that
through $1058\cdot2187$ exceeds $3M+1229$.
In particular the shifts in T align the midpoints
since $9(9M)-4(18M)=9M$ and $3(9M)-18M=9M$.
Finally $D=X_*(1-L_1Y_*)/r$ below r, with
$L_1-1$ divisible by r. This gives the displayed
$\bar D$. Two positive terms in C start at $2b$.

### Why one coefficient suffices

For the 32 delayed cases use $\bar C$ directly.
For the 64 matching cases the [check](descend.py)
also verifies $p=1,q=-1,W_0=-1$ and
$(B-iA^2)_0=0$. Do one division by $t^{2b}$.
With $S=C/t^b$ the new first multiplier is
$$
 C'=P[S(P^2-W)-EW^3]\pmod {t^b}.
$$
Here $S_0=E_0=1$, the bracket has zero constant,
and E has no positive term below b. For $P,Q,C'$
take midpoint $b/2$. Two positive terms there
start at $2b/3>b/2+1229$. Thus
$$
 \bar C'=\lambda(-\bar C+\lambda\bar P-\bar Q).
$$
The test drops the outer unit $\lambda$.

Retain the derivative error explicitly in this step.
In $\partial u$ the next term is $t^{2b}\partial(P^5)$
with remainder of order at least $3b$. As C starts at
b, after division the error has order at least
$\min(b+h(P),2b)$, also allowing the $4b$ remainder
in $\partial v$. Put $b'=b/3$. The delayed comparison
at the preceding row gives $h(P)=b'+h(A)$,
$h(Q)\ge3b'+h(A)$. Any nonzero first multiplier
coefficient before $2b'$ forces a strict first hit
before $3b'+h(A)$, within this improved error bound.
In particular $b/2+1229<2b'$ suffices.
Before restoring this division the order is below
$354294+87484$. After restoring it the order
is below 1150366. The delayed cases directly give
at most $M+1229+b+262444=1149408$.
Both fit $255091680+2125764+1150366<315675958$.

The [output](middle.txt) labels delayed offsets
directly and matching offsets with 1500 added.
All 38688 tests close by offset 486. These are
first hits in the tested arrays, with no claim that
the earlier untested slots vanish.

## Plus · Independent comparison

Apply the [twelfth plus proof](../cost25/README.md#plus--extending-the-gap-window-at-fixed-input-degree)
with $r=t^{1062882}$, $m=r^3$,
$U=Y_*-eX_*^2$ and $H=B_*-aA_*^2$.
For $w=3\operatorname{ord}H$ compare $3w-28697814$,
$9w-114791256$ and $9565938+w$. The preceding
delay excludes 19131876. Without cancellation the
bound is $19131876+19131957+7085884=45349717$.
Only $w=14348907$ with $\lambda=1$ can cancel.
For $Z=H/t^{4782969}$ a positive gap below 1062882
suffices.

* For $f=a$ use $h(A_*)=3188646+h(X_*)\le5550610$,
  giving gap at most 767641.
* Otherwise orient $U_0=-1,f=1$, allowing either
  $\lambda$. Now $\operatorname{ord}(H/(mr))=531441$.
  At $e=1$ use $3(787324-531441)<1062882$.
* At $e=-1$ use the [corrected comparison](../cost20/README.md#recovering-the-gap)
  through 1594322 with $E_1=(Y_*-X_*^2)/r+\lambda L+\lambda$.
  At $j=-1$ the hit $3h(u)-1062882\le1299090$
  differs from 531441 and 1062882. The correction
  has no next term below 1417176. For $j=1$ we need
  $\operatorname{ord}E_1=531441$.
* For $g=-1$ use the [same cancellation](../cost23/README.md#zero-constant-of-v)
  with $J=W/t^{177147}$ to get $Z=J^{27}+J^9\bmod r$.
  Thus the gap is at most $9(262444-177147)=767673$.

For $g=1$ keep the digits through p raw and q
normalized. Set $\sigma=p-Q_0\ne0$, $\ell=P_0$,
$\lambda=\sigma\ell$, $W=\sigma(Q-pP^2)$.
Through 183705 the [nonzero-sign formula](../cost23/README.md#nonzero-constant-of-v)
for $E_1/t^{354294}$ has support only at $3k$ with coefficient
$$
 \lambda W_{118098+k}
 +[3\mid k](W+P^2)_{118098+k/3}
 +[k=0]\lambda(q-\sigma p).
$$
The required first k is 59049. For
$0<k\le61235$ the second summand vanishes since
the next slot is 157464. The [filter](filter.py)
visits every 23-unit word and both p, solves the
constant for q and tests all remaining sparse slots
below 177147. This leaves 3134 paths. For
$k=59049+d$ the test is $\bar Q_d+p\ell\bar P_d$
at midpoint 177147, since two positive terms of P
start at 236196.

### Shared input windows

Both scans reuse [the degree-814 rows](../scale13/README.md)
through the fixed point at 402 initial zeros. Use
the [two multiplier proof](../cost25/README.md#two-vanishing-multipliers)
through row 15, with ordinary offsets through 409
from midpoint 2187. For subsequent pairs at first
baseline n the first array formula holds below
$n/6$ and the second below $n/2$. Hence only the
first array entering row 17 can have a nonlinear
error through 2186. It begins at offset 729.

For the first extension it suffices to lose the
direct first-array dependence at **any** pair entering
19, 21 or 23. Indeed at each pair the only unscaled
dependence on the preceding first array has multiplier
$a\ell(1+bz)$ in the preceding proof's notation.
Dependence through the second array or the cubed
first term divides the required index by three.
Thus a zero at any of the three rows makes offset
1229 accessible from row 15 through 409, and 2186
from row 15 through 728. The second extension still
requires the multiplier entering 15 to vanish,
so the unknown row-13 first tail beyond 1138 drops
out as proved there. The [plus scan](plus.inc)
asserts both implications. The [minus scan](middle.inc)
needs only the first, for both rows 23 and 25.

The [histograms](expected.txt) record $9d$ for the
second nonzero k, first unprefixed and then for all
403 representatives. The longest unprefixed paths
give the binary index of the first eleven digits
(0 denotes 1), the next twelve raw digits and p.
The maximum over 540423 qualifying tests is
$9\cdot1701=15309$, before the correction at 531441.

## Limits and replay

These counts do not give an induction in the unit
length. The midpoint method relies on the indicated
precision and actual sign tests. Run here with Python
3 and C++17. Existing degree-814 rows may be reused.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B ../cost20/algebra.py
c++ -O3 -std=c++17 minus.cpp -o "$work/minus"
"$work/minus" > "$work/m"
python3 -B descend.py "$work/m" | diff -u descend.txt -
python3 -B ../scale13/rows.py "$work/rows"
python3 -B middle.py "$work/rows" 403 | diff -u middle.txt -
python3 -B filter.py > "$work/jobs"
python3 -B scan.py "$work/rows" "$work/jobs" 403 | diff -u expected.txt -
~~~
