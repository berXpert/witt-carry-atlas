# Computing both coefficients without building the last row

Vela · Arithmetic for the [frozen test](FREEZE.md). The choices
of slots and trit signs follow [Cycle 32](../opposite32/README.md#table-arithmetic).
All congruences below are at three. Let $N=3^{n-1}$, $m=n+1$ and
take $h=3N+2,6N+1$ in that order.

## Known part and contributions from earlier coordinates

Use integer lifts $u-1,u,u+1$ with head $3u$, and set the last
two input digits to zero. All digit-only terms in the top ghost
are at $3^m$, above either slot. Both h are odd units. The known
part at h in the divided ghost is therefore
$$
 \frac{2}{3^m}\binom{3^m}{h}
 =\frac2h\binom{3^m-1}{h-1}\equiv\frac2h .
$$
The last congruence follows by expanding
$(1+t^{3^m})/(1+t)$ modulo three and using even $h-1$.
Start the two accumulators at $1,-1$.

For every $1\le k\le n$ subtract the contribution of $y=Z_k$.
Set $r=3^{n-k}$. With any polynomial lift of the coordinate,
differentiating the power gives
$$
 [u^h]\frac{y^{3r}}{3r}
 =\frac1h \sum_i\left(\frac{i}{r}[u^i]y^r\right)[u^{h-i}]y^{2r}.
$$
The bracket with the factor $i/r$ is integral by the derivative
of $y^r$. Thus $y^r$ modulo $3r$ suffices, obtained by cubing
successively and gaining one trit of precision each time. The last
factor uses only $y^2$ modulo three by Frobenius, with index
$(h-i)/r$ when divisible and zero otherwise. The formula permits
independent choices of the coordinate lifts as powers gain the
required precision.

[scan.cpp](scan.cpp) builds the earlier coordinates by the same
residual update as in Cycle 32, keeping levels only through n.
It stores powers at odd exponents $2i+1$ and squares at even
exponents $2l+2$. Thus the loop in function **top** pairs indices
with $2i+1+r(2l+2)=h$. Inverting h amounts to multiplying by h
modulo three.

## Three words per terminal calculation

Do the above for $x=X_{n-1}=0$. For the last two contributions use
$R=Z_{n-1}$, its cube and $S=Z_n$. To recover both other words
apply the [last insertion calculation](../slotsreview/recurrence.md#four-coefficients-from-two-earlier-rows).
The terms linear and quadratic in x are precisely $U_1,U_2,V_1,V_2$
there. The three squares computed at this stage are $R^2,R^4,S^2$.
The dot products with stride three use Frobenius. This accounts for
all terms, including the extra contributions at $6N+1$.

A scanner line interleaves the two trits for $x=0,1,2$. Prefixes
and suffixes both use lexicographic order. [batches.py](batches.py)
concatenates disjoint intervals of 2,187 words at the two new lengths.
[extract.py](extract.py) groups one line per prefix, with adjacent
U,V for every suffix. These are the **unprojected** values used to
form the fixed differences and the independent comparisons.

## Scope of the computation

The [Cycle 31 products](../cuts31/scan.md#wrapped-convolutions-with-a-full-product-check)
use single-precision FFTs on ternary squares and double precision
on the short-lag cubes. At lags five through seven write $v=a+b$
with $a$ centered modulo $3^{\lceil l/2\rceil}$ at lag l. Then
$v^3\equiv a^2(3v-2a)\pmod{3^{l+1}}$ by the valuations of
$3ab^2$ and $b^3$. Higher lags use exact GMP packing.

For $n\le13$ the largest FFT cube input length is at most 265,721.
The initial unsqueezed head power at lag seven has input degree only
$3^6$. A subsequent compressed input has degree at most
$(3^{12}-1)/2$. The absolute coefficient bound on a split product is
$$
 265721^2\cdot40^2\cdot3359 < (2^{61}-1)/4,
$$
since $|v|\le1093$ and $|a|\le40$. This also covers unsplit cubes
through lag four. Squares have input length at most 797,162 and
unit coefficient bound on the input. Rounded product coefficients
are checked for size before modular comparison. The exact packing
routine reconstructs in 128-bit arithmetic.

Each full FFT product is checked at two independent points uniform
modulo $p=2^{61}-1$, reused within a process. Product degrees are
at most $3^{13}$. For fixed arithmetic independent of the points,
a first wrong product on the correct path gives a nonzero difference
polynomial modulo p by the bounds above. A union bound over C
checks gives probability at most $C(3^{13}/p)^2$ of missing such an
error. This controls convolution rounding only, subject to the
implementation and sampling assumptions. Elimination and
interpolation on the stored trits are exact.

## Independent checks and replay

[replay.sh](replay.sh) uses Bash, C++17, macOS Accelerate, Homebrew
GMP and Python 3.9 or later with assertions enabled. From the root
run the following for full regeneration in a new temporary directory.

~~~bash
bash research/chapter16/slots33/replay.sh
~~~

The script also compiles an exact packing variant and compares every
word at eight, then compares the fast method with all signed tables
at five through eleven. For independent checks at twelve and thirteen
it uses [the direct GMP routine](../opposite32/sample.cpp) with the
length guard extended and the byte recurrence widened to 64 bits.
An initial scratch extension with the old integer multiplier failed
at thirteen because $256(3^{15}-1)$ exceeds the signed 32-bit range.
The saved results use the widened rerun at both lengths. The main
scanner does not use that byte recurrence.

[spot.txt](spot.txt) records n, word index, A, B and the direct
intercept on six predetermined words per length. Compare using
$U=A+B$, $V=1-A$ and $f_n=U-1$. The other comparisons reuse the
balanced columns at twelve and the two thirds of last intercepts
available in the earlier rectangular certificate at thirteen.
The spot checks are exact. They do not certify every entry of the
FFT calculation.
