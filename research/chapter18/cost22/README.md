# Level fifteen · Ninth sharp endpoint

Base `0b6a70dd3d413c640a8b8f6a603c58cadba793c4` · [Forecast](prediction.md) · [Minus terms](term.txt) · [Plus gaps](expected.txt)

For arbitrary initial zeros followed by thirty-one units attaining
orders $(28697814,57395628)$, let s be the second leading sign,
d the last digit and $E=sB_{31}-A_{31}^2$. Then
$$
 d=s\quad\Longleftrightarrow\quad [E]\ne0\text{ in } H^1(C_{74047451}).
$$
The inclusive endpoint **74047450** is sharp with only s and
the [filtered discrepancy class](../synthetic/README.md).
Exactly eight matching words reach it. Take `2111e21`, then
eight pairs alternating 22 and 11 starting with 22, then
`212`, one arbitrary unit and four copies of a freely chosen
unit. Here e is either unit. The [delay theorem](../delay15/README.md)
gives the lower bound and opposite-digit siblings.

All eight previous minus constant failures resolve before
the endpoint. The second derivative product gives the first
term in each. The plus branch has no surviving tie.
This is a research proof with finite checks. It excludes
interior zeros. The visibility statement is invariant under
invertible substitutions $t\mapsto f(t)$ over the ternary
field by the chain rule. Individual coefficients and sparse
supports below use the original word parameter.

## Precision ledger

Use [the seventh comparison](../cost20/README.md) with rows
increased by four, and the [eighth bounds](../cost21/README.md).
Strip baseline powers as there. Let $h$ be the order of
$\partial=t\,d/dt$. Write $t_0=t^{1458}$, $d_0=t_0^3$,
$r=d_0^3$, $m=r^3$, $n=m^3$, $N=n^3$, $M=N^3$.

| Units | Last pair | Responses | Baseline degrees |
|---:|---|---|---|
| 13 | | C,D | 1458,2916 |
| 15 | i,h | P,Q | 4374,8748 |
| 17 | p,q | u,v | 13122,26244 |
| 19 | g,j | X,Y | 39366,78732 |
| 21 | e,f | A,B | 118098,236196 |
| 23 | a,b | x,y | 354294,708588 |

The letters i,h,p,q for the new input pairs are local.
Use the seventh proof's digit names for the later comparisons.
As there, $L=v-gu^2$, $U=Y-eX^2$, $H=B-aA^2$ and
$\lambda=C_0=u_0=X_0=A_0$. For a generic pair of responses
C,D with first baseline power $t_0$ and digits i,h, the
[unit windows](../delay15/README.md) give
$$
 I=D-iC^2,\quad G=iC^4-hI^2,\quad
 P=C^3+t_0 G+t_0^2 C^5+O(t_0^3),\qquad
 Q=I^3+ht_0^2 I^4+O(t_0^3),\quad
 \partial Q=ht_0^2 I^3\partial I+O(t_0^4).
$$
Subsequent pairs cube the baseline power.

The [last two maps](../compose/README.md) use intermediate
precision $74047451-47829690=26217761<17\cdot1594323-1$.
Opposite digits vanish. For matching digits the shifts total
57395628 and the final comparison polynomial has baseline
12754584, leaving 3897238. In the ordinary first-product
case the eighth result gives the bound
$24682486-15943230-6377292=2361964$
since the other derivative starts at least at 2657204.

Here are the remaining scaled checks using the notation
of the [seventh ledger](../cost20/README.md#inherited-reductions).
Upper bounds from earlier endpoints grow by at most the
scale factor. The differential lower bounds of the form
$k3^j-1$ grow by at least that factor.

* At $\rho=0$ compare $1062882+h(D_{25})+3l$ with a
  lower bound $\min(2125764+3l+h(D_{25}),4251528)$
  on the other product. Here $D_{25}$ denotes the first
  normalized response at row 25 and l the delay at 26.
  Since $h(D_{25})\le787324$ only $l\ge682344$
  needs testing. At $k=-1$ use $354294+262444$.
  The three exclusions at $k=1$ outside the alternating
  image use $3(87484-59049)<118098$,
  $236196+87484<328050$ and
  $9(29164-19683)<118098$.
  In the alternating image offsets below 227448 map
  below 682344 by the [reverse rule](../delay15/README.md#when-does-the-delay-propagate).
  The two previous offsets 236197 give
  $24\cdot118098+1=2834353$ in absolute degree,
  hence $l=h(D_{25})=708589$. The result is
  $1062882+4\cdot708589=3897238$.
* Otherwise take $\rho=1$. For $q=-1$ the answer is
  $2125764+h(D_{25})$. For $q=1$ division by $M^2$
  leaves 1771474. At $i=-1$ compare
  $9w-1062882+354294+h(x)$ and $708588+3w+h(x)$.
  The preceding delay $w\le236197$ excludes 236196.
  The earlier hit is by 1679623. The auxiliary estimate
  uses $2125764+1679623<729\cdot5227$ and the mixed
  derivative starts at least at $1417176+118098+177146$.
* At $i=1$ the same leading tests end at $h(D_{25})$
  or $708588+h(x)$. Only $k=-1$ remains after dividing
  by $N^2$, with budget 1062886.

## Minus · The first term after a vanishing constant

Use [the seventh minus proof](../cost20/README.md#minus-comparison-p--1)
at nine times its weights. For $a=-1$ compare
$27w-1535274$, $3w-118098$ and $39366+w$
for $w=\operatorname{ord}B$. The first two add at
59049 and 78732 is excluded. For $a=1$ and $f=1$
use $78732+h(X)$. At $f=-1$ the cumulative cost of
the divisions is 3149280. The residual window through
62271 is valid by the same scaled derivative estimates.

The [index-eight sparse census](../cost20/sparse.txt)
covers every seventeen-unit history independently of
the initial zeros. At $e=1$ it implies
$\operatorname{ord}L\ge6480$, so
$w=\operatorname{ord}Y\ge19440$. In its labels 720
stands for 6480 and 729 indicates silence through
the six tested slots. The [81st-power comparison](../cost20/algebra.py)
through 46062 now compares $81w-1574640$,
$27w-511758$ and $3w-39366$ with $13122+w$.
At $w=19683$ the first three orders all equal 19683.
Dividing their leading sum by the leading trit of Y gives
$\lambda-1+1=\lambda$.
The excluded tie is 26244.

### One more slot

For $e=-1$ use the seventh proof's coefficients V,K
and series $L_1$, with $Y_0=L_0=1$, $U_0=-1$.
After the earlier scalar tests $V=X(1-L_1Y)$ and
$K=1-L_1U$ modulo m. If $(L_1)_0=1$ write $V=rT$,
so $K_0=-1$. At $j=-1$ the second product wins
by $26244+h(u)$. At $j=1$, division by $r^2$ yields
coefficients on $\partial u,\partial v$
$$
 \mathcal A=T[gu(u^2+L)-ru^4]+K L^3 gu,\qquad
 \mathcal B=TL+KL^3 .
$$
The derivative error starts at 26244. The constant of
$\mathcal A$ is $g\lambda(2T_0-1)$. This accounts for
all histories except the **eight** with $T_0=2$.

The [extra slot calculation](minus.py) carries the same
linear slot recurrence one place further. It reads u,v
through the seventh slot, offset $6561-9=6552$.
In the seventh proof's notation $\eta=(Y-1)/r$ and
for slot indices $i=0,1$,
$$
 T_i=-\lambda\big((L_1)_{i+1}+\eta_i\big).
$$
Indeed $X-\lambda$ and the product of the two positive
parts after dividing by r start at least at r.
All eight [prefixes through the g,j pair](minus.txt)
have $g=1$, $\lambda=1$, $v_0=-1$, $p=-1$, $q=1$
in the normalized orientation. Below 13122,
$\mathcal A=u(Tv-1)$ and $\mathcal B_0=1$.
The first possible positive offset of $\mathcal A$ is
4374 and its coefficient $-T_1-v_{4374}$ is nonzero
in every case.

Write $W=Q-pP^2$. Since $W_0=-1$,
$\partial(pP^4-qW^2)$ has its first coefficient on
$\partial P$ cancelled. Also $h(Q)>h(P)$ from the
preceding bounds. Consequently
$$
 h(u)>4374+h(P),\qquad
 \partial v=t^{8748}W^3\partial W+O(t^{17496}),
 \qquad h(v)=8748+h(P).
$$
At this first degree the Euler coefficient of v equals
that of P at $h(P)$ since $W_0^3pP_0=1$.
Hence the second product wins strictly. This settles
the eight histories even without computing the precise
value of $h(P)$.

### Exact normalized Euler terms

The [term check](term.py) determines the leading term
of $\mathcal A\partial u+\mathcal B\partial v$ in this
orientation for every initial-zero representative.
The plus or minus label in the first column is the
coefficient of $\mathcal A$ at 4374.

| Coefficient | $h(P)$ | First Euler term | Unit prefixes |
|---:|---:|---|---:|
| 1 | 2726 | $t^{11474}$ | 4 |
| −1 | 2246 | $t^{10994}$ | 4 |

It computes $\partial G=iC(C^2+hI)\partial C+hI\partial D$
from row-13 responses. With nonzero leading multiplier
use $h(C)\le1084$. Otherwise the first factor has gap
486, giving the same requirements as the
[level-eight reduction](../scale13/README.md#reducing-the-zero-prefix-calculation-to-degree-814):
values through 1058 and derivatives through 1300,1786.
The observed offsets 1268 and 788 then give $h(P)$
by adding 1458. The next term $t_0^2 C^5$ starts too late.
The [direct integer controls](direct.txt) independently
check all eight unprefixed pairs. These Euler terms are
stated after the indicated divisions and sign normalization.

## Plus · No pair of products meets

Use the [eighth plus reduction](../cost21/README.md#plus--why-the-seventh-tie-does-not-repeat).
For $w=3\operatorname{ord}H$ compare $3w-354294$,
$9w-1417176$ and $118098+w$. The preceding delay
excludes 236196. Without cancellation the bound is
$236196+236199+87484=559879$.
Only $w=177147$, $\lambda=1$ can cancel. Put
$Z=H/t^{59049}$. A first positive offset below 13122
suffices by the ninth-power comparison.

For $f=a$ use $h(A)=39366+h(X)\le68530$, giving
an offset at most 9481. Otherwise orient
$U_0=-1$, $f=1$ by simultaneous sign reversal.
This leaves gaps unchanged and permits either
$\lambda$. Set $S=H/m$. The target is
$\operatorname{ord}(S/r)=6561$. For $e=1$ the
seventh comparison bounds the gap by
$3(9724-6561)<13122$.

For $e=-1$ we have $Y_0=L_0=1$. Set
$$
 F=gu^4-jL^2,\qquad z=(Y-X^2)/r,\qquad
 E_1=z+\lambda L+\lambda,\qquad R=(L^3-1)/r.
$$
The [corrected comparison](../cost20/README.md#recovering-the-gap)
through 19682 gives
$$
 S/r=E_1^3/r+\lambda r(jL-R^2-z^2),\qquad
 z=(L-u^2)^3/r+\lambda F\pmod r.
$$
The formula for z suffices here because a change
of order r reaches the first quotient at $r^2$.
If $j=-1$ the first term in $\partial E_1$ occurs
at $h(u)$. The resulting hit at $3h(u)-13122$
is at most 16050 and differs from 6561 and 13122.
The correction starts at 13122 or later and has
no next term below 17496. This rules out a long
gap. Take $j=1$ henceforth. The target requires
$\operatorname{ord}E_1=6561$.

### Vanishing row-17 second sign, g = −1

Here $W=Q-pP^2$ has zero constant,
$L=v+u^2$ and
$$
 E_1=v^3/r+\lambda\big((u^2-1)^2+(u^2+1)v-v^2\big)
 \pmod r.
$$
The first two orders to compare are
$3\operatorname{ord}v-13122$ and $\operatorname{ord}v$.
The target requires $\operatorname{ord}W=2187$ and
$\lambda=-1$. Put $J=W/t^{2187}$ and
$u=-1+d_0 A_1$. The first positive offset l of
J is at most $3244-2187=1057$ since $h(W)=h(P)$.

At this scale $9l$ could exceed 6561, so one must
include the correction in $S/r$. We have
$v=t^{6561}J^3+O(r)$, hence
$$
 E_1=t^{6561}(J^9+J^3)-d_0^2 A_1^2+O(t^{10935}).
$$
Also $L=1+d_0 A_1+O(t^{6561})$,
$R=A_1^3+O(t^{6561})$ and
$z=-1+d_0 A_1+O(t^{6561})$.
Thus $L-z^2$ vanishes through 6560. The contribution
$-rA_1^6$ from the cube cancels $+rA_1^6$ from the
correction, giving
$$
 Z=J^{27}+J^9\pmod r.
$$
Its first positive offset is $9l\le9513$. This
eliminates the entire branch without a new scan.

### Nonzero row-17 second sign, g = 1

Now $v_0=W_0=-1$. Set
$Q_1=(v+u^2)/d_0$ and $V_1=(v+1)/d_0$.
As in the [one branch](../cost21/README.md#the-one-branch-g--1),
through 2592
$$
 E_1/d_0=Q_1^3+\lambda V_1.
$$
Here $Q_1=(W+P^2)^3/d_0-\lambda(pP^4-qW^2)$
and $V_1=(W^3+1)/d_0$ through the needed degrees.
The coefficients through 2592 vanish off multiples
of three. At $3k$ for $0\le k\le864$ they are
$$
 \lambda W_{1458+k}
 +[3\mid k] (W+P^2)_{1458+k/3}
 +[k=0]\lambda(q-p).
$$
This uses the first positive gap of at least 1458
in P,W. To compute it from row 13, let
$I=D-iC^2$, $G=iC^4-hI^2$ as in the ledger.
Before orientation, for $0\le k\le864$ use
$$
 (P^2)_{1458+k}=[3\mid k] (C^2)_{486+k/3}-C_0G_k,
 \qquad Q_{1458+k}=[3\mid k]I_{486+k/3}.
$$
Then subtract $pP^2$ from Q and normalize signs to
$W_0=-1$. If the raw sign is zero it belongs to
the preceding branch. The [test](next.inc) visits
both q signs in this orientation.

Whenever the first nonzero index k is 729,
the next k is at most 864. Thus the second term
of $E_1$ has relative offset at most 405.
Its contribution to the Z gap is at most 1215,
well before the correction at offset 6561.

## Evidence and scope

The [plus driver](scan.py) uses C,D through offset
864, hence row 11 through 378 and row 9 through 216.
The highest absolute input degree there is **540**.
The fourth and fifth powers enter the first of those
two steps at shift 324, and the second step uses
only the shift 486. The minus term check separately
uses the full [degree-814 reduction](../scale13/README.md);
the proof by strict comparison needs only the indexed
sparse signs and inherited derivative bounds.

Both checks reuse the 403 representatives through
the complete-state fixed point after 402 initial
zeros. The [plus histogram](expected.txt) counts the
second k after all 512 nine-unit prefixes and their
unit extensions per representative, conditional on
the first k being 729. It reports the zero-count
control first, then all 59241 refined tests. The
`long` records give the binary index of the
thirteen-unit prefix (0 denotes 1), the next three
raw digits i,h,p, the sign change, and normalized q.

The [minus histogram](term.txt) reports all eight
unprefixed controls, then the zero-count histogram
and all 3224 tests. The signed Euler term is
measured in the word parameter. Its order is
intrinsic under invertible substitution.

The additional minus slot suffices because in each
exception the row-17 second sign is opposite the
last digit. The proof does not propagate that
condition to future scales. The short plus gap is
also a finite assertion on the specified rows.
Neither supplies an induction over all unit lengths.

## Replay

Run here with Python 3, C++17, threads and GMP.
Reuse existing level-eight rows or regenerate them
with about 284 MB of temporary storage.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B ../cost20/algebra.py
python3 -B ../cost20/sparse.py | diff -u ../cost20/sparse.txt -
python3 -B minus.py | diff -u minus.txt -
python3 -B ../scale13/rows.py "$work/rows"
python3 -B term.py "$work/rows" | diff -u term.txt -
python3 -B scan.py "$work/rows" | diff -u expected.txt -
c++ -std=c++17 -O3 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$work/ghost"
python3 -B direct.py "$work/ghost" | diff -u direct.txt -
~~~
