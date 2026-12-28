# D5 · Joint readings after negative silence

[Forecast](prediction.md) · [K4](../../contact-class/k4/README.md) · [D4 stabilizers](../orbit4/README.md) · [Zero rows](zeros.txt) · [Orbit results](expected.txt)

**All thirteen-unit ties with a silent negative graph have the same
depth for every number of initial zeros.** Their leading trits can
differ. At fifteen and seventeen units depth varies. On the finite
sample below, the joint projected measurements recover depth even
when the parameter may reverse sign.

Start `b760d5453bd9503b6c3511f47042190de7446653`, branch
`codex/vela-18-dual5`. K4 supplied the four thirteen-unit controls
and their 0–4 zero results. D5 used the integrated sparse recursion
and ghost equations independently. These results use the cited
research windows and external finite calculations. They are not Lean
theorems.

## 1. The sample and the exact cuts

Use the [K1](../../contact-class/README.md) entrance. There are z
initial zeros and $2j+1$ units with $M=3^j$. At a tie keep
$x=A_{2M}$ and $s=B_{4M}$ fixed. Let
$$
 E=sB-A^2,\quad g=s(A+B),\quad H=g^7+g^5E+E^3.
$$
Require negative silence, meaning $h=\operatorname{ord}H\ge15M$.
Write $r=h-15M$ and $C_r=xsH_h$. Below $16M$ the transfer gives
$J/d=(9M+r)/(378M)$. All upper cuts are **exclusive**.

The observations are the two jets modulo cubes, in one common
parameter, with cuts $4M+L$ for E and $14M+L$ for H. We call L the
relative cut. The maximum is $2M$. For z from 0 through 4, take
every silent tie found by exhausting the unit strings at each length.
In each row the two absolute cuts are necessary individually, even
with the other measurement at maximum precision, and sufficient
together. This holds for tangent changes and for the full parameter
group. The conclusion is for these samples only.

| Units | M | Histories | Target | Least L | E cut | H cut |
|---|---:|---:|---|---:|---:|---:|
| 13 | 729 | 20 | leading trit | 1413 | 4329 | 11619 |
| 15 | 2187 | 280 | depth | 3933 | 12681 | 34551 |
| 17 | 6561 | 1340 | depth | 12807 | 39051 | 104661 |

At thirteen units r is always 27. Thus the leading trit concerns
even absolute degree 10962 and is unchanged by either sign.
At fifteen units the offsets are 0, 3, 9, 27 and 51. At seventeen
units they are 0, 9, 27, 45, 81, 153, 162, 243 and 459.
In fixed word coordinates the full projected H with x,s alone
has no conflicting target in any row. This is a separate finite
control without any coordinate changes.

## 2. Removing the zero bound at thirteen units

The [sparse lists](../../support/README.md) and
[K3 negative test](../../contact-class/k3/README.md) are independent
of z. Exhausting all $2^{13}$ strings with [the sparse recursion](../../blocks/predict.py)
gives exactly these rows.

| Units after the zero run | x,s | $C_{27}$ |
|---|---|---:|
| 1211111121222 | 2,2 | 2 |
| 1211112121222 | 2,2 | 1 |
| 2122221212111 | 1,1 | 1 |
| 2122222212111 | 1,1 | 2 |

[rows.py](rows.py) follows [complete finite rows](../../../../exploration/finite-coverage.md#exact-finite-rows)
through degree 458 inclusive using the [compiled transition](../../decoder/transition.cpp).
After 224 zeros, appending zero gives an identical **entire state**.
Determinism therefore reduces all z to 0 through 224. For each
representative and suffix, read the first nine units at scale 81,
using $B(w)=A(w0)-A(w)$. Propagate two further pairs as below.
The result gives the same r and trit in each row for all 225
representatives. It also gives the projected E and H heads at
relative degree 782 with coefficients 2 and 1 throughout. Direct
integer ghosts verify both response prefixes for z through 4.
The fixed point concerns this precision. It does not extend the
full orbit census to arbitrary z.

### Precision audit

At scale m strip the responses to $a=A/t^{2m}$ and $b=B/t^{4m}$.
For the next pair p,q set $y=b-pa^2$. By the [two-unit windows](../../realize/README.md#two-unit-steps)
the stripped next responses are, below relative $n\le6m$,
$$
 a'=a^3+t^{2m}(pa^4-qy^2)+t^{4m}a^5,\qquad
 b'=y^3+qt^{4m}y^4 .
$$
The required input length is $\max(\lceil n/3\rceil,n-2m)$.
The cube triples error order and all remaining terms shift at
least $2m$. Thus input length 135 at scale 81 gives 297 at 243
and 783 at 729. The limiting nine-unit B degree is $324+134=458$.

For the full census [build.py](build.py) reads the prefix before
the last pair by [integer ghosts](../../../../exploration/fast_suffix.cpp)
below $8m$, where $m=M/3$. This supplies the $4m$ stripped input
terms needed for output length $6m=2M$. At the final scale put
$e=sb-a^2$, so $E=t^{4M}e$. The [D4 calculation](../orbit4/README.md)
gives
$$
 t^{-14M}H=a^5b+t^{-2M}e^3\bmod t^{2M}.
$$
The input e vanishes below $2M/3$. At relative cut $L\ge M$
the last term only needs e below $\lceil(2M+L)/3\rceil\le L$.
This includes 783 at scale 729. The code checks silence and reads
depth **before** discarding cubes. Integer packing uses 16-bit
digits with intermediate convolution coefficients at most
$4\cdot13122<65536$.

## 3. Where the shift test stops

[scan.py](scan.py) compares the two projected heads. When they
match, cancel the H head by a shifted multiple of E and iterate
as in [D3](../orbit3/README.md). For a shift k divisible by three
and a current head at relative degree l, shorten the cut to at most
$l+3^{v_3(k)}$. Indeed $f^k-t^k$ has order at least $k+3^{v_3(k)}$
for tangent f. For the negative sign first apply $t\mapsto-t$ to
one input and then compare by tangent changes. Counts below are
unordered pairs with **unequal target** and common x,s, per sign.
The two sign columns have identical counts until the stabilizer step.

| Units | Same heads at full cuts | Still equal after safe shifts | After checking slots fixed by the stabilizer (+ / −) |
|---|---:|---:|---:|
| 13 | 50 | 50 | direct canonical comparison |
| 15 | 1200 | 400 | 0 / 0 |
| 17 | 16016 | 14016 | 1200 / 1000 |

The forecast that some unequal-depth pairs would separate by
residuals at the initial surplus 729 failed. At that surplus
1,200 and 79,616 pairs respectively survive the head test and
**all** survive the residual test. Some jets are still zero there.
We widened to the full cuts and repeated the exclusion at the
smaller final cuts in §1. The data at each cut are obtained by
truncating the full measurements.

On the thirteen-unit controls, after the leading shift 7290,
the next shifts 7776, 7884, 7902 leave no distinction below the
shortened cut 1403. This recovers K4's test. With E normalized,
the first differing canonical H slot is 1412 for each of the
50 tangent pairs and 1403 for each of the 50 reversed pairs.
There are 20 tangent orbits including x,s at full precision,
but only four at 1413. Different initial zero counts can change
the orbit without changing the target.

## 4. An exact stabilizer calculation

For surviving pairs both projected heads have the same offset p
with $p\ge M$. Write $i=4M+p$ for the absolute E head and take
$R=[H]-c t^{10M}[E]$ with c the ratio of the leading trits.
This shift is natural throughout the cuts since $p+M\ge2M$.
We use the remaining R slots beyond any later unsafe shift.
With R starting at absolute j, the number of terms needed in
the unit of the normalizing parameter equals the retained length
of R. Every such normalization extends to all retained E slots
because i is prime to three.

### Normalization by residues

Let a be the leading E coefficient, discard its cube terms and
choose $f=tU$ with $U^i=E/(at^i)$ for that representative.
The normalized second observation is $R(f^{-1})$.
For $3\nmid k$, formal differentiation and [D1 residue invariance](../README.md)
give
$$
 [t^k]R(f^{-1})=k^{-1}\operatorname{Res}(f^{-k}R'(t)\,dt).
$$
With $W=U^{-1}$ and $P=t^{1-j}R'W^j$, the numerator at $k=j+d$
is $[t^d]PW^d$. [normalize.py](normalize.py) computes these terms
recursively. At $d=3l+r$ first take coefficients in residue class
r of $PW^r$, reindex them from zero, then apply the same calculation
at l since $W^{3l}=W(t^3)^l$. Only the coefficients below the
requested length enter. Integer exponents for principal-unit roots
are taken modulo a power of three at least that length. The three
sharp pairs are checked again against D4 triangular inversion.

### Stabilizer and sparse elimination

As in [D4](../orbit4/README.md), after normalizing E the tangent
stabilizer is generated by $t(1+t^d)^{1/i}$ with $3\mid i+d$,
$d>0$. Higher d beyond the R width act trivially. On a monomial
of degree $j+k$ its coefficient at $j+k+ld$ is
$\binom{(j+k)/i}{l}$, reduced modulo three and discarded if the
destination degree is a multiple of three. [prefix.py](prefix.py)
uses the ternary digits of the exponent, by Frobenius, and checks
the whole generator list for the first possible motion.
All earlier slots are invariant. This settles the 400 fifteen-unit
pairs per sign at relative degree 3932.

For the remaining seventeen-unit pairs, [exact.py](exact.py)
closes the support under all the displayed monomial transitions.
Edges always increase degree, so a single forward pass suffices.
Every generated matrix preserves this subspace. A generator that
acts identically there can be omitted. D4 elimination on the
restricted matrices is therefore exact. It zeros each movable
coordinate and restricts to the subgroup preserving that choice.
Starting from a shorter prefix is safe because the action is
triangular. For the two remaining E offsets 7046 and 8074 we use
respectively 1380 and 1170 terms of R, then 45 more if available
and needed. Reversal negates odd slots of the canonical result.
Indeed the E head in these groups is even and reversal conjugates
the tangent stabilizer to itself. It preserves the rule of choosing
zero whenever a coordinate moves.

The first pass leaves 200 pairs per sign. All separate at 12806.
[The transcript](expected.txt) gives counts by first differing
slot. No claim about longer words is used in this elimination.

## 5. Why the thresholds are sharp

Each pair below has matching leading E and H offsets. The two
canonical R jets agree up to but excluding the stated last degree
and differ there. The last two columns are values of the normalized
residual, not of the unprojected contact graph.

| First word | Second word | Targets | Last relative degree | First | Second |
|---|---|---|---:|---:|---:|
| 1211111121222 | 1211112121222 | trits 2,1 | 1412 | 1 | 0 |
| 121211212222111 | 121221212222111 | offsets 27,51 | 3932 | 1 | 0 |
| 11121112112121222 | 11121122112121222 | offsets 459,243 | 12806 | 0 | 2 |

Hence a common tangent alignment exists at one less relative
precision. To see necessity even with the other jet known fully,
extend the aligning parameter one trit at a time to align that
jet. At step d beyond the matched prefix, the coefficient of
$t^d$ in $f/t$ first affects the leading term of degree i at
$i+d$ with multiplier $ia$ (and analogously for H).
This is a unit at every retained step, and a cube slot imposes
no equation. The two leading offsets coincide, so the extension
cannot disturb either earlier match. This proves necessity on
both faces of the rectangle. Sufficiency follows from the tests
at the stated cuts. The result is conditional on the sampled
histories and does not supply a universal decoder.

## Reproduction

From the repository root with Python 3, NumPy, C++17 and GMP run

~~~sh
bash research/chapter18/duality/orbit5/replay.sh
~~~

The script prints its scratch directory. [Zero results](zeros.txt)
use the complete initial state. [verify.py](verify.py) compares
the three full samples, shortened cuts and lower witnesses. It
also checks the sparse elimination against D4 on fourteen short
models. Generated arrays stay outside the repository.
