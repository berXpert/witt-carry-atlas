# Level fourteen · Eighth sharp endpoint

Base `90c02510226e82f3e2336eeb8e73f259d77e4e64` · [Forecast](prediction.md) · [Gap checks](expected.txt) · [Witnesses](direct.txt)

For arbitrary initial zeros followed by twenty-nine units
attaining orders $(9565938,19131876)$, let s be the second
leading sign and d the final digit. Then
$$
 d=s\quad\Longleftrightarrow\quad
 [sB_{29}-A_{29}^2]\ne0\text{ in }H^1(C_{24682487}).
$$
The inclusive endpoint **24682486** is sharp for the trigger
and the [filtered discrepancy class](../synthetic/README.md).
Exactly eight matching words attain it. Take `2111e21`, append
seven pairs alternating 22 and 11 starting with 22, then
`121`, an arbitrary unit and four copies of a freely chosen
unit. Here e is either unit. The [delay theorem](../delay15/README.md)
supplies the lower bound and the opposite-digit controls.

The forecast of another plus tie failed. Every possible tie
is broken by an earlier coefficient. The new gap tests need
only degrees through 621 of the earlier degree-814 rows,
in addition to the inherited results. This is a research
proof for the stated family. It does not cover interior
zeros or establish an all-level bound.

## Precision ledger

Shift [the seventh comparison](../cost20/README.md) up
two rows. Write $d_0=t^{1458}$, $r=d_0^3$, $m=r^3$,
$n=m^3$, $N=n^3$, $M=N^3$. Letters strip the baseline
monomials. Use $\partial=t\,d/dt$ and
$h(P)=\operatorname{ord}\partial P$.

| Units | Digits | Responses | Baseline degrees |
|---:|---|---|---|
| 13 | | C,D | 1458,2916 |
| 14 | i | W | 2916 |
| 15 | i,j | u,v | 4374,8748 |
| 16 | g | L | 8748 |
| 17 | g,b | X,Y | 13122,26244 |
| 18 | e | U | 26244 |
| 19 | e,f | A,B | 39366,78732 |
| 20 | a | H | 78732 |
| 21 | a,c | x,y | 118098,236196 |

Here i,j,b,c are local names only in the new plus test.
Elsewhere use the seventh proof's digits, D and R for
the responses at 23, and $X_*,W_*$ for row 25.

The [two maps](../compose/README.md) use intermediate
precision $24682487-15943230=8739257<17\cdot531441-1$.
Opposite digits vanish. For matches the shifts total
19131876 and Q has baseline 4251528. Thus the target
is $h(Q)\le1299082$. The ordinary first product wins by
$8227498-5314410-2125764=787324$ since
$h(W_*)\ge885734$.

The following are the [inherited comparisons](../cost20/README.md#inherited-reductions)
with the new cutoffs. The earlier upper bounds on first
responses scale by at most three, and the differential
lower bounds by at least three. The latter have the form
$k\cdot3^j-1$. Consequently the strict derivative and
scalar windows used in those arguments remain valid at
triple weights.

* At $\rho=0$ the first product begins at
  $354294+h(D)+3l$ for the normalized delayed order l
  at 24. The second begins no earlier than
  $\min(708588+3l+h(D),1417176)$. As $h(D)\le262444$
  only $l\ge227448$ needs attention. The $k=-1$
  bound is $118098+87484$. For $k=1$, the seventh
  proof's three exclusions use
  $3(29164-19683)<39366$, $78732+29164<109350$
  and $9(9724-6561)<39366$ respectively.
  In the alternating image the [reverse rule](../delay15/README.md#when-does-the-delay-propagate)
  sends offsets below 75816 below 227448. The two
  previous offsets 78733 map to $24\cdot39366+1=944785$
  in absolute degree. Hence $l=h(D)=236197$, and
  $354294+4\cdot236197=1299082$.
* Otherwise orient $\rho=1$. For $q=-1$ the answer
  is $708588+h(D)$. For $q=1$ dividing by $M^2$
  leaves 590494. For the seventh proof's $i=-1$
  compare $9w-354294+118098+h(x)$ and
  $236196+3w+h(x)$. The preceding normalized delay
  $w\le78733$ excludes 78732. The earlier hit is
  by 559879, with $708588+559879<243\cdot5227$ and
  the mixed derivative starting at least at
  $472392+39366+59048$.
* At $i=1$ the same leading tests end at $h(D)$
  or $236196+h(x)$. The remaining cases have $k=-1$.
  Division by $N^2$ leaves 354298.

## Plus · Why the seventh tie does not repeat

In [the seventh plus argument](../cost20/README.md#plus-comparison-p--1)
compare $3w-118098$, $9w-472392$ and $39366+w$
with $w=3\operatorname{ord}H$, excluding 78732.
Without cancellation the comparison ends by
$78732+78735+29164=186631$. The critical case has
$w=59049$ and first sign 1. Let $Z=H/t^{19683}$.
A positive offset of Z below 4374 suffices. The
ninth-power term then wins before the two derivative
products could meet. Had the gap reached 4374 the
next comparison would be through 35976 after stripping
$t^{137781}$, as forecast at the previous step.

Here $U_0=a$. For $f=a$, $h(A)=13122+h(X)\le22846$,
and $h(H)=h(A)$ because $h(B)\ge32804$. Hence
the gap is at most 3163. Otherwise orient $U_0=-1$,
$f=1$ by simultaneous sign reversal. This preserves
the gap, allowing either first sign $\lambda=C_0$.
Now $S=H/m=(B+A^2)/m$ has target order 6561.
For $e=1$ the seventh proof gives a gap bounded by
$3(3244-2187)<4374$.

For $e=-1$ we have $Y_0=L_0=1$. Write
$$
 L=v-gu^2,\quad F=gu^4-bL^2,\quad
 z=(Y-X^2)/r,\quad E=z+\lambda L+\lambda,\quad
 P=(L^3-1)/r .
$$
The [corrected gap formula](../cost20/README.md#recovering-the-gap)
through degree 6560 is
$$
 S/r=E^3/r+\lambda r(bL-P^2-z^2),\qquad
 z=(L-u^2)^3/r+\lambda F\pmod r .
$$
The target for $S/r$ is 2187. For $b=-1$ the
derivative of E starts at $h(u)$, so the cube contributes
at $3h(u)-4374\le5358$. This degree is neither 2187 nor
4374 since $3\nmid h(u)$. The correction starts no
earlier than 4374 with the next possible slot at 5832.
Thus at target order the gap is strictly below 4374.

For $b=1$ the target requires E of order 2187. A
second E term below 2916 supplies a second term of
$S/r$ below 4374, before the correction. This shorter
window handles every remaining word.

### The zero branch, g = −1

Set $W=D-iC^2$, so $W_0=v_0=0$. The
[unit estimates](../delay15/README.md) give
$$
 u=C^3+d_0(iC^4-jW^2)+O(d_0^2),\qquad
 v=W^3+jd_0^2W^4+O(d_0^3).
$$
Since $L=v+u^2$,
$$
 E=v^3/r+\lambda\big((u^2-1)^2+(u^2+1)v-v^2\big)
 \pmod r .
$$
Compare $3\operatorname{ord}v-4374$ and
$\operatorname{ord}v$, with the square starting at
2916 or later. Thus $\operatorname{ord}W=729$ is
necessary. With $J=W/t^{729}$ one has
$$
 E/t^{2187}=J^9-\lambda J^3\pmod{t^{729}} .
$$
Only $\lambda=-1$ attains the target in this orientation.
The first positive offset of J is at most 216 by
the finite check, so the second E term is at offset
at most 648. The gap of Z is at most 1944. The test
includes both first signs since reversing all responses
and digits preserves the support of W.

### The one branch, g = 1

Orient $W_0=v_0=-1$. Put $Q_0=(v+u^2)/d_0$,
$V_0=(v+1)/d_0$. Here the subscripts distinguish
new series, not constant terms. Expanding $F+L+1$
gives $(v+1)(1-v-u^2)$. Consequently
$$
 E/d_0=Q_0^3+\lambda V_0(1-d_0Q_0)\pmod{d_0^2},
$$
with the congruence needed only below degree 1458.
Through 864 this uses
$$
 Q_0=(W+C^2)^3/d_0-\lambda(iC^4-jW^2),
 \qquad V_0=(W^3+1)/d_0 .
$$
Since C and W have first positive offsets at least
486, through 288 the unshifted product in $Q_0$
contributes only its constant. Through 864 the
series $E/d_0$ is therefore a cube with coefficients
at $3k$ given for $0\le k\le288$ by
$$
 \lambda W_{486+k}
 +[3\mid k] (W+C^2)_{486+k/3}
 +[k=0]\lambda(j-i).
$$
The finite test finds the next nonzero k by 288
whenever the first is 243. Hence the E gap is at most
135 and the Z gap at most 405. Both branches preclude
the tie before any comparison of leading coefficients.

## Minus · The sparse constant still works

Apply the [seventh minus proof](../cost20/README.md#minus-comparison-p--1)
at triple weights. For $a=-1$ compare
$27w-511758$, $3w-39366$ and $13122+w$
for $w=\operatorname{ord}B$. The first two add at
19683 and 26244 is excluded. For $a=1$ the $f=1$
bound is $26244+h(X)$. At $f=-1$ the total precision
cost of the divisions is 1049760 and the coefficient
window through 20757 remains valid.

The [six-slot check](../cost20/sparse.py) already
includes the required index 7. It enumerates all
32768 fifteen-unit inputs and their next two digits
on slots independent of the initial zeros. The
[second line](../cost20/sparse.txt) labels slots
by the previous scale, so 720 means 2160 here
and 729 means no hit in the first six slots.
For $e=1$ this implies $w=\operatorname{ord}Y\ge6480$.
The [81st-power identity](../cost20/algebra.py)
through 15354 at these weights compares
$81w-524880$, $27w-170586$ and $3w-13122$.
At $w=6561$ all three orders equal 6561. Dividing the sum
of their leading coefficients by the leading trit of Y gives $\lambda$.
The remaining comparison adds $4374+w$ and
8748 is excluded. For $e=-1$ and the seventh
proof's final constant test, 4602 cases have
$D_0=1$, four have $D_0=0$ and none has $D_0=2$.
Thus the multiplier $g\lambda(2D_0-1)$ never
vanishes there. The additional precision cost
$8748+3244$ is below 20757.

## Word witnesses beyond the sparse slots

The [direct integer checks](direct.txt) give the
following comparisons in the original parameter.
All offsets use the row-13 baselines.

* `1111121212212` and `1112121211212` agree in both
  responses through 728. After digit 1 the first
  normalized responses start at 729 and 783. Thus
  the sparse slots do not decide entry to the zero
  test. Offset 729 suffices for this particular pair.
* `1111121221122` and `1221111212212` even agree
  through 737. Both enter at 729 after digit 1, but
  the next terms occur at 747 and 891, giving gaps
  162 and 1458 for the zero-branch formula.
* `1222111112211` and `1221122211111` agree through
  728. With $i=2,j=1$ the one-branch k values
  begin at 243 and 261, so entry differs here too.
* `1111211221121` followed by digit 2 has first
  normalized response offsets 729 and 945. Thus
  the longest observed second slot actually occurs.

These distinguish arithmetic prefixes for this gap
calculation. They do not prove a minimum input window
for every possible proof of the decoder.

## Precision and replay

The [scanner](next.inc) reads the first two responses
at row 9 through **relative offset 297**, absolute
degrees 459 and 621. It uses the unit formulas above
at $t^{162}$ through offset 459 to get row 11,
including the fifth and fourth powers at shift 324.
The auxiliary corrections start at shift 486. At
$t^{486}$ the row-13 request through 945 needs only
the first shift, since the next starts at 972.
The one branch separately needs only through 774.
These bounds concern the new tests. Earlier results
retain their original proof windows.

The [driver](scan.py) uses the complete row files
at degree 814 and all 403 zero-count representatives,
with the fixed point after 402 zeros. It reads no
higher response coefficients into the calculation.
Each representative gives 512 nine-unit words and
all four-unit extensions. The [histogram](expected.txt)
reports upper tests of Z gaps, including orientations
excluded by later sign conditions. The first block is
the unprefixed control. The second has 82212 zero
and 30225 one tests. No endpoint at 31 units follows.
In particular the [eight failures](../cost20/sparse.txt)
of the next minus constant test remain unresolved.

Run here with Python 3, C++17, threads and GMP.
Reuse the earlier complete rows or regenerate them
in about 284 MB of temporary space.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B ../cost20/algebra.py
python3 -B ../cost20/sparse.py | diff -u ../cost20/sparse.txt -
python3 -B ../scale13/rows.py "$work/rows"
python3 -B scan.py "$work/rows" | diff -u expected.txt -
c++ -std=c++17 -O3 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$work/ghost"
python3 -B direct.py "$work/ghost" | diff -u direct.txt -
~~~
