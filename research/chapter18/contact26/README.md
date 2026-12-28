# Free tails after any number of initial zeros

Base `845d5a44c4693904056ab528fea970b91a3f38d5` · [Forecast](prediction.md) `fd4014b` · [Counts and words](expected.txt)

**Research theorem under the chapter's response windows.** Start
with z zeros, nine units and N further unit pairs, $N\ge6$. Among
ties use the [prescribed transfer](../contact11/README.md) at 8/7.
For each fixed z the maximum $J/d$ is $1102/45927$. Count unit
strings before the transfer, in the original parameter.

| Initial zeros | Even N | Odd N | Output set |
|---|---:|---:|---:|
| None | 12 | 14 | 0 |
| Any positive number | 8 | 12 | 1 |

The output lists the unit strings for 6, 7 and 8. From N at least
7 insert 2211 immediately before the last six pairs, exchanging
1 and 2 when those pairs have the opposite orientation, to get
exactly the winners at N+2. This covers neither interior zeros nor
other transfer entrances.

## Finite inputs to the free-tail argument

We use the [cycle 25 reduction](../contact25/README.md) with changed
initial data. Its reverse paths, negative tests and insertion use
only the [sparse lists](../support/README.md#initial-zeros-and-coverage),
which are independent of z. Two other inputs require verification.
They are the bounds at the first lost power of Frobenius and the
positive coefficients on the final paths.

The [complete state](../scale13/rows.py) through degree 814 is
fixed at 402 initial zeros. Use all 403 representatives separately.
For each, the [row reduction](../scale13/reduce.cpp) supplies the
stripped nine-unit A,B through 652,490 and eleven-unit rows with derivative cutoffs
652 and 814 respectively. The [driver](driver.py) retains that code up to its next-row
callback and substitutes [the following tests](test.inc).
All bounds on degrees here are inclusive unless a modulus is given.

### First loss

Use the notation of [the derivative test](../contact25/README.md#derivative-test-for-arbitrarily-long-tails).
At scale 81 every seed has $d(A)=81+\delta$, $-1\le\delta\le34$,
and $d(B)>d(A)$. Test each tied seed. At a zero second sign test
the immediate loss inequalities and both nonloss exits at scale
243. For ties at h = 81 or 243 compute K and W modulo $t^{5h/3}$.
After dividing the derivatives by $t^{h+\delta}$ write them as
a,b. Use the numerator $aK=AFa+(B+F)b$. To find the first
positive offset after h when both orders are at least h, remove
the degree-h multiple of $t^h a$ from $a(W-K)$ before taking
the order. The denominator a is a unit. The largest
index read is $243+34+405-1=681$. For the first derivative
at h = 243, terms past 652 cannot matter. In K its
numerator multiplier AF has order at least 162. In the
positive offset calculation W has order at least 243,
and the removed monomial also has order 243. Hence
the needed first-derivative degree is at most $681-162=519$.

The last-zero argument of cycle 25 applies unchanged at scales
$m\ge729$ and at $m=243$ with $w<m$. At 243 with $w\ge m$
we check **all** 164 cases per representative in both orientations.
A shortcut using only a small positive offset l would require
$m+3l<5m/3-\delta$, which fails on some inputs with $l<81$.

For clarity let P,Q be the oriented rows there, $H=P^2+Q$,
$r=t^{486}$ and $d=243+\delta$. The [entry formulas](../contact22/README.md#enter-from-zero)
give through degree 1023
$$
 X=P^3-r(P^4+H^2)+r^2P^5,\qquad Y=H^3+r^2H^4.
$$
Write $p=DP/t^d$, $q=DQ/t^d$, $b_H=q-Pp$, with $D=t\,d/dt$.
After removing $t^{486+d}$ from the derivatives we use
$$
 a=Hb_H-P^3p-rP^4p\pmod{t^{538}},\qquad
 b=rH^3 b_H\pmod{t^{1024}}.
$$
The [derivative errors](../cost19/README.md#the-inherited-comparisons) at $6m,8m$ remain beyond the respective
cutoffs after division. Only $b/a$ enters K, so $t^{486}\mid b$
makes 538 coefficients of a sufficient. For Q this needs at most degree
$243+34+537=814$. For P the value cutoff is 537 and
derivatives through 652 suffice. Indeed $Q=U^3+O(t^{324})$
up to sign with U the row-10 first response stripped of
its baseline. Since $w\ge243$, U has order at least 81.
In the [reduction](../scale13/README.md), its derivative
has order at least 80. Thus the derivative from $t^{324}U^4$
starts at least at $324+243+80=647$. In the auxiliary term
$t^{486}V^2\partial V$, V agrees with a cube below 162.
Other derivative corrections start at 648 or later.
Hence q has order at least $647-d$. In the displayed
quotient $b/a$ both numerator and denominator are linear
in p,q and a is a unit. Cross multiplying for a change
in p gives a multiple of $r q\,\Delta p$, of order
at least $486+(647-d)+(653-d)>1023$. At h = 729 the test requires an offset
below 295, stronger than the required 486. The output columns
early, middle, late and offsets count the W-first, K-first with
$v\ge h$, strict crossing and positive offset tests respectively.
Thus the same proof excludes a third loss for every length.

### Positive comparison

[Jobs](jobs.py) runs the reverse paths for N = 6,7,8 and keeps
224,640,640 paths after negative silence. Set $n=81\cdot3^{N-6}$.
The [six-pair projection](../blocks/predict.py) is a sum of a fixed
correction and two linear combinations of Frobenius powers acting
on the centered rows. Probe each row at t to recover the powers
below $54n$, then at 1 to recover their total coefficient. The
remaining powers contribute only at zero. The smallest dilation
is 81, so only stripped degrees n through $5n/3-1$ enter. For
n = 729 a direct calculation would request degree
$1214-486=728$ of the preceding rows. This exceeds
the guaranteed value precision of the degree-814 reduction.
The [test](test.inc) asserts that all 640 paths use only
dilations at least three on the first row after dividing
the powers by 81. Thus it needs first-row values only up to
$729+\lfloor485/3\rfloor=890$, requiring previous degree
at most $890-486=404$ for the shifted term and 296 for
the cube. The second row through 1214 needs previous
degree at most 404 for its cube and 242 at shift 972.
These requests all fit the original 572 value bound.

Compare the sparse correction off multiples of 81 separately
and add it on those multiples before testing. Every path hits by
$51n$, with trit one and the required oriented suffix at equality.
The [insertion proof](../contact25/README.md#the-remaining-paths-and-the-positive-comparison)
therefore gives all later lengths. With $D=243n$ the transfer gives
$J=27D+51n$ at equality and $d=1134D$. Repetition of the winning
lists alone would establish neither stabilization nor induction.

## Replay

Run here with Python 3.9+, C++17, GMP and assertions enabled.
The last check uses integer ghosts for the positive comparison
at z = 1, sharing the reverse paths and projection.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
python3 -B ../scale13/rows.py "$tmp/rows"
python3 -B driver.py "$tmp/rows" 403 | diff -u expected.txt -
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B direct.py "$tmp/ghost"
~~~
