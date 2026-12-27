# Four improvements at level eight

Base `8ae92ce7a663253a1773e3c2b5474eb3b5cee05e` · [Forecast](prediction.md) `a7f3d5e` · [Census](expected.txt) · [Leaders](leaders.txt) · [Precursor](direct.txt)

**New lower bound on the ray $8/7$ for both matching signs.**
Take the seed `11121112112121222`, append `0122011` and then
`0011` or `0022`. With final digit $c=1$ or $-1$ respectively,
$$
(d,e,\alpha,\beta)=(2480058,2834352,1,-c),\qquad
B^7+cA^8=c\,t^{19899972}+\cdots .
$$
The matching excess is $J=59508$, giving
$$
\frac{J}{d}=\frac{1102}{45927}
=\frac{122}{5103}+\frac4{45927}.
$$
The [earlier record](../support/README.md) would require 59292.
The prediction of a maximum offset of 153 failed.

## What distinguishes a record?

Put $D=2187$, $m=3D$, $s=\operatorname{lc}B$ at the seed,
$g=s(A+B)$, $E=sB-A^2$, $H=g^7+g^5E+E^3$.
On these silent ties $U=E/g^2$ has order at least $2D$. The exact
identity
$$
H=g^6(1+U)\left(g+\frac{U^3}{1+U}\right)
$$
turns the remaining comparison into contact with one fixed graph.
Since $g$ has order $6D$, an H offset $r$ above $45D$ means the
difference from this graph has order $9D+r$. This order is invariant
under every invertible parameter substitution. The [cycle eleven
transfer](../contact11/README.md) applies for $r<3D$ and gives
$J=27D+r$. Thus agreement below $9D+243$ matches or beats the old
record, and vanishing at that extra degree distinguishes an improvement
within the measured window.

Among all $2^{17}$ unit words [sparse recursion](../support/README.md)
gives 87,552 ties, of which 268 have all comparison slots silent.
Here are the first surviving offsets for those 268.

| r | 0 | 9 | 27 | 45 | 81 | 153 | 162 | 243 | 459 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Seeds | 16 | 24 | 88 | 64 | 28 | 12 | 18 | 14 | 4 |

All four improvements have normalized difference trit 2. The seeds
are `11121112112121222`, `11221112112121222`, `22112221221212111`
and `22212221221212111`. Append `0122011` for the first two and
`0211022` for the others before the double-zero ending. The [list
of all eighteen](leaders.txt) separates matches and improvements.
This is a finite result on the indicated unit family. No extremality
over other histories or levels follows.

## Three calculations

1. [check.py](check.py) reads exact integer ghosts for the 140 distinct
   length-13 prefixes through degree 4131. Apply the [pair windows](../realize/README.md#two-unit-steps)
   at scales $k=729,2187$. Strip the orders $2k,4k$ from the inputs
   and keep $k+487$ terms. For appended digits a,b the stripped outputs are
   $X=A^3+t^{2k}(aA^4-bY^2)$ and $W=Y^3$ with $Y=B-aA^2$,
   through relative degree $3k+486$. The next powers start at
   $4k$ and $487\le k$. At the last scale use $G=g/t^{2m}$,
   $F=E/t^{4m}$. The B contribution to G starts at offset $2m$,
   outside the window. Thus $H/t^{14m}=G^5(sB/t^{4m})+t^{-2m}F^3$
   through $m+486$. The script checks the E gap and the silence below m.
2. [leaders.py](leaders.py) recomputes all 18 qualifying seeds by
   integer ghosts through 33291 without either pair update, expanding
   the three H terms separately. The last columns give J, normalized
   trit, ratio and disposition. These checks share the ghost engine.
3. [direct.py](direct.py) uses [the precursor measurement](../contact11/measure.cpp)
   on the first maximum. It reads both responses through 531927
   inclusive, then compares the stripped powers 26 and 24 through
   relative degree 59535. The first difference is at 59508 with
   coefficient $-1$. The [entrance calculation](../entrance/README.md#1-reviewing-the-entrance-and-predicting-the-collision)
   multiplies it by $-c$ to give the displayed residual. This tests
   the precursor directly and uses the proven entrance windows for
   the final four digits.

## Replay

From here with Python 3.9+, C++17, GMP and assertions enabled,
allow several minutes for the final command.

~~~sh
set -eo pipefail
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/c12ghost
python3 -B check.py /tmp/c12ghost | diff -u expected.txt -
python3 -B leaders.py /tmp/c12ghost | diff -u leaders.txt -
c++ -O3 -std=c++17 ../contact11/measure.cpp $(pkg-config --cflags --libs gmp) -o /tmp/c12measure
python3 -B direct.py /tmp/c12measure | diff -u direct.txt -
~~~
